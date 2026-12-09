---
schema_version: '2.1'
id: ARXIV-1706.07534
kind: solved_problem
title: 'Liquid droplets on a free-standing glassy membrane: deformation through the
  glass transition'
year: 2017
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 9dd714371b1e887468bdee3e31a810429d498be22a53a8014a2e166246d0edc6
one_sentence_insight: A liquid droplet on a free-standing glassy polymer film deforms
  it into a bulge whose contact angles obey a Neumann force-balance construction that
  quantitatively predicts the angles through the glass transition.
the_trick: By annealing the film above Tg to erase all pre-stress, then quenching
  below Tg, the mechanical tension is "locked in" via differential thermal expansion
  between the polymer and the steel washer, giving a tunable, calculable tension.
  This tension is then mapped onto contact-angle measurements through the Neumann
  force-balance equation, allowing continuous tracking from well below Tg into the
  melt state.
counterfactual: Without the free-standing membrane geometry, one would need soft substrates
  with Young's modulus in the kPa range to see elastocapillary deformation at the
  microscale; the membrane trick lets a GPa-modulus glassy film deform macroscopically
  because bending costs negligibly compared to stretching. Without the anneal-quench
  protocol, uncontrolled pre-stress would make the membrane tension unknown and unpredictable
  as a function of temperature.
enabling_conditions:
- Free-standing thin polymer film (45–110 nm) mounted on a rigid steel washer with
  a hole, creating a membrane whose tension is set by thermal-expansion mismatch
- Annealing above Tg to erase all pre-stress before quenching, establishing a known
  zero-stress reference state
- Known temperature-dependent surface tensions for glycerol and polystyrene, plus
  measured Young's contact angle as a function of temperature
- Small droplet relative to membrane area so the deformation is perturbative and does
  not alter the background tension
- Spherical-cap geometry of both droplet and bulge profiles, enabling extraction of
  contact angles from simple radius ratios
problem_structure:
  objects: A liquid droplet (glycerol), a thin free-standing glassy polymer membrane
    (polystyrene, 45–110 nm), a rigid steel washer frame, and the three-phase contact
    line where droplet, membrane top surface, and membrane bottom surface meet.
  unknown: The mechanical tension Γ_mech(T) in the membrane as a function of temperature
    through the glass transition, and equivalently the droplet contact angle θ_d and
    bulge contact angle θ_b at each temperature.
  constraints: Vertical force balance at the contact line (Neumann construction) links
    sin θ_d / sin θ_b to the ratio of total inward tension to droplet surface tension.
    Horizontal force balance links the outward membrane tension to the inward tension
    plus γ cos θ_y. The mechanical tension must satisfy Γ_mech = ε h E / (1 − ν),
    i.e., it scales linearly with film thickness and vanishes at Tg.
  objective: Predict both contact angles θ_d and θ_b across the full glass-to-melt
    temperature range from independently known interfacial tensions and a single extracted
    mechanical tension, verified by thickness collapse of Γ_mech / h.
  regime: 'Nanoscale thin-film elastocapillarity: film thickness 45–110 nm, droplet
    radii of order micrometers, temperature range spanning ~30 °C below to ~5 °C above
    Tg = 97 °C. The membrane is in the linear-elastic regime below Tg and the viscous/melt
    regime above Tg.'
  invariants: The Neumann triangle closure (vector sum of three tensions at the contact
    line equals zero) holds at every temperature. The ratio Γ_mech / h is thickness-independent
    and linear in temperature with zero intercept at Tg. The horizontal force balance
    Γ_out = Γ_in + γ cos θ_y is maintained throughout.
failed_attempts:
- approach: Direct elastocapillary deformation measurements on bulk stiff substrates
    (glassy polymers with E ~ GPa)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Stiff materials like glassy polymers have sub-nanometer elastocapillary
    lengths, making direct substrate deformation invisible to microscopy; only soft
    materials with E in the kPa range produce elastocapillary lengths on the order
    of a few micrometers that are resolvable.
  span: s:005
- approach: Prior thin free-standing film experiments without controlled and independently
    verifiable membrane tension as a function of temperature
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without a way to independently set and verify the membrane tension
    as a function of temperature—especially through the glass transition where mechanical
    tension vanishes—one could not test whether a Neumann construction accurately
    predicts the observed contact angles across the full glass-to-melt transition.
  span: s:006
operator_interface:
  requires:
  - A thin free-standing membrane whose bending rigidity is negligible compared to
    stretching energy
  - A controllable external parameter (e.g. temperature) that tunes mechanical tension
    to zero and back
  - A probe droplet or inclusion whose interfacial tension is known and constant
  - A three-phase contact line that remains unpinned and in mechanical equilibrium
  produces:
  - Quantitative contact-angle predictions from a closed-form force-balance construction
  - Mechanical tension per unit thickness as a linear function of the control parameter,
    with a sharp transition at a material critical point
  - A thickness-collapse invariant confirming the elastic membrane constitutive law
  conflicts_with:
  - Probe size large enough to perturb the membrane tension non-perturbatively
  - Contact-line pinning or hysteresis that violates the force-balance assumption
  - Membrane thickness non-uniformity that breaks the spherical-cap fit
  - Film rupture or hole nucleation during the stress-free equilibration step
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A three-force balance at a line junction reduces a coupled elastic-membrane
    + capillary problem to a closed-form geometric construction (triangle of tensions)
    whose angles are determined entirely by three scalar tension magnitudes, enabling
    extraction of the unknown membrane tension from two measurable angles.

    '
  before_state: 'A stiff thin sheet held in a compliant boundary geometry carries
    an unknown uniform mechanical tension that varies with a control parameter; a
    probe with known interfacial tension sits on one side, deforming the sheet into
    a bulge on the other, creating a three-phase contact line where three tension
    vectors meet.

    '
  obstacle: 'The material''s intrinsic stiffness is so high that direct substrate
    deformation is sub-resolution, and the membrane tension cannot be independently
    set or measured—it is an unknown internal state variable coupled to the control
    parameter through a material phase transition.

    '
  transformation: '(1) Anneal above the critical temperature to erase all pre-stress,
    then quench to lock in a calculable tension from differential thermal expansion.
    (2) At each control-parameter value, image the probe and bulge profiles, fit to
    spherical caps, and extract two contact angles. (3) Apply the Neumann force-balance
    (vector triangle closure at the contact line) to map the two measured angles onto
    the three tension magnitudes, solving for the unknown mechanical tension. (4)
    Normalize by thickness to collapse all samples onto a single constitutive line.

    '
  invariant_exploited: 'Vertical and horizontal force balance at a line junction (vector
    closure of three tensions) is exact and independent of the deformation amplitude
    in the small-perturbation limit; additionally, the elastic membrane constitutive
    law predicts that mechanical tension scales linearly with thickness, so dividing
    by thickness yields a thickness-independent invariant.

    '
  cost_paid: 'Requires the probe to be a small perturbation (deformation area << membrane
    area) so that the background tension is unchanged; requires the contact line to
    remain circular and unpinned; requires the membrane to remain flat and intact
    during stress-free equilibration; requires independent knowledge of all interfacial
    tensions as functions of the control parameter.

    '
  preconditions:
  - Membrane is thin enough that bending energy is negligible compared to stretching
    energy
  - A control parameter exists that drives the membrane through a transition where
    mechanical tension vanishes continuously
  - All interfacial tensions (probe-medium, membrane-surroundings) are independently
    measurable or tabulated as functions of the control parameter
  - The contact line remains in mechanical equilibrium (no pinning, no viscous dissipation
    at measurement time)
  failure_modes:
  - Probe too large relative to membrane area, making the small-perturbation (fixed-tension)
    assumption invalid
  - Contact-line pinning or hysteresis that breaks the force-balance closure
  - Membrane rupture or non-uniform thickness during preparation, invalidating the
    spherical-cap fit
  - Control parameter cannot drive tension to zero (no accessible transition), leaving
    the mechanical tension unresolvable from interfacial contributions
sources:
- id: ARXIV-1706.07534
  title: 'Liquid droplets on a free-standing glassy membrane: deformation through
    the glass transition'
  url: https://arxiv.org/abs/1706.07534
solves:
- P-liquid-droplets-on-a-free-standing-glassy-membrane-defor
uses:
- thermal-quench-stress-locking
- neumann-force-balance-at-triple-junction
- spherical-cap-profile-fitting
- thickness-normalized-data-collapse
breaks_obstacle:
- stiff-material-elastocapillary-length-too-small-to-resolve
- membrane-tension-uncontrollable-through-glass-transition
depends_on: []
combines_with:
- ARXIV-1208.6110
- ARXIV-2305.10981
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 63.34
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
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
- **One-Sentence Insight:** A liquid droplet placed on a thin, free-standing glassy polymer film deforms it into a bulge, and the contact angles of both the droplet and the bulge at the three-phase contact line obey a Neumann force-balance construction that quantitatively predicts the angles as the film is heated through its glass transition [s:003][s:006].
- **The Trick:** By annealing the film above $T_g$ to erase all pre-stress, then quenching below $T_g$, the mechanical tension is "locked in" via differential thermal expansion between the polymer and the steel washer, giving a tunable, calculable tension that can be mapped onto contact-angle measurements through Eq. (1) [s:008][s:012].
- **Counterfactual:** Without the free-standing membrane geometry, one would need soft substrates with $E$ in the kPa range to see elastocapillary deformation at the microscale; the membrane trick lets a GPa-modulus glassy film deform macroscopically because bending costs negligibly compared to stretching [s:005].

## 1. What Was the Problem?
The contact angle a liquid drop makes with a soft solid is a central problem in elastocapillarity, relevant to microfluidics, self-assembly, substrate patterning, wetting of fibers, and biological systems [s:004]. For a droplet on a rigid solid or liquid-on-liquid, the contact angle is well understood via Young's equation and horizontal surface tension balance [s:004]. However, for a droplet on a *thin, free-standing glassy membrane*—a stiff material ($E \sim$ GPa) held in a compliant geometry—the interplay between the droplet's Laplace pressure and the membrane's mechanical plus interfacial tension had not been systematically mapped as a function of temperature through the glass transition [s:005][s:006]. The challenge was to measure contact angles continuously from well below $T_g$ into the melt state and to connect them to a force-balance prediction [s:003][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Experiments on elastocapillary deformation of substrates are normally limited to soft materials with Young's modulus $E$ in the kPa range, because only then is the elastocapillary length on the order of a few $\mu$m—resolvable by microscopy [s:005]. Stiff materials like glassy polymers ($E \sim$ GPa) have sub-nanometer elastocapillary lengths, making direct substrate deformation invisible [s:005]. Prior work used thin free-standing films to circumvent this, but the key bottleneck was controlling and *quantitatively predicting* the membrane tension as a function of temperature, especially through the glass transition where mechanical tension vanishes [s:006][s:019]. Without a way to independently set and verify the membrane tension, one could not test whether a Neumann construction accurately predicts the observed contact angles across the full glass-to-melt transition [s:014][s:016].

## 3. What Solution Worked
The authors placed glycerol microdroplets on free-standing polystyrene (PS) films (thickness 45–110 nm) mounted on steel washers [s:007]. They annealed the film above $T_g$ to relax all pre-stress, then quenched to 65 °C, locking in a uniform mechanical tension from differential thermal expansion ($c_{PS} = 70 \times 10^{-6}$ K$^{-1}$ vs. steel) [s:008][s:019]. They then ramped temperature in 5 °C steps, imaging the droplet and bulge profiles, fitting them to spherical caps, and extracting $\theta_d$ and $\theta_b$ via $\sin\theta_{d,b} = r_c / R_{d,b}$ [s:009][s:010]. The ratio $\sin\theta_d / \sin\theta_b$ was compared to the Neumann force balance (Eq. 1), which relates the contact angles to the total film tension (mechanical + interfacial) normalized by the glycerol surface tension $\gamma$ [s:012][s:017]. The mechanical tension was extracted using Eq. (3), which incorporates known $\gamma(T)$, $\gamma_{sv}(T)$, and measured $\cos\theta_y(T)$ [s:020]. Normalizing $\Gamma_{\text{mech}}$ by film thickness $h$ collapsed all thickness data onto a single line, confirming the elastic membrane model $\Gamma_{\text{mech}} = \epsilon h E / (1-\nu)$ [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Film preparation:** PS ($M_n = 451{,}000$ kg/mol, PDI 1.10) was spin-cast onto mica, vacuum-annealed at 130 °C for ≥12 h, floated on water, and transferred to steel washers with a 3 mm hole to create free-standing films of thickness 45–110 nm [s:007].
2. **Stress-free equilibration:** The sample was heated above $T_g$ (102 °C for 2 min), allowing the film to flow and relax all pre-stress; in the melt state the only tension is from the two free surfaces ($2\gamma_{sv}$) [s:008].
3. **Quench to lock in tension:** Rapid quenching to 65 °C froze in a uniform mechanical tension arising from the mismatch in thermal expansion between PS and steel [s:008][s:019].
4. **Temperature ramp and imaging:** Temperature was increased in 5 °C increments; at each step the droplet and bulge profiles were imaged and fit to spherical caps to extract $r_c$, $R_d$, $R_b$, and hence $\theta_d$ and $\theta_b$ [s:009][s:010].
5. **Neumann force balance:** The vertical force balance at the contact line gives $\sin\theta_d / \sin\theta_b = (\Gamma_{\text{mech}} + \gamma_{sv} + \gamma_{sl}) / \gamma$, equivalently a Laplace pressure balance $\gamma / R_d = (\Gamma_{\text{mech}} + \gamma_{sv} + \gamma_{sl}) / R_b$ [s:012][s:013].
6. **Mechanical tension extraction:** Using known $\gamma(T)$ for glycerol, $\gamma_{sv}(T)$ for PS, and measured $\cos\theta_y(T)$, the mechanical tension was computed via Eq. (3): $\Gamma_{\text{mech}} = (\sin\theta_d / \sin\theta_b)\gamma - 2\gamma_{sv} + \gamma\cos\theta_y$ [s:020].
7. **Thickness collapse:** Plotting $\Gamma_{\text{mech}} / h$ vs. $T$ collapsed all thicknesses onto a single line with slope $(2.8 \pm 0.1) \times 10^5$ N °C$^{-1}$ m$^{-2}$, passing through zero at $T_g = 97\,^\circ$C, consistent with $\Gamma_{\text{mech}} = \epsilon h E / (1-\nu)$ [s:022].
8. **Angle prediction:** Using the cosine law on the Neumann triangle with $\Gamma_{\text{out}} = \Gamma_{\text{in}} + \gamma\cos\theta_y$, both $\theta_d$ and $\theta_b$ were predicted and matched the data across the full temperature range [s:026][s:027][s:028].

## 5. Concrete Walkthrough / Core Equation

Let us verify the Neumann force-balance relation (Eq. 1) with a concrete numerical example [d:toy_check].

Suppose we have a glycerol droplet on a PS film at a temperature where the total inward tension at the contact line is $\Gamma_{\text{in}} = \Gamma_{\text{mech}} + \gamma_{sv} + \gamma_{sl}$ and the outward tension in the undisturbed film plane is $\Gamma_{\text{out}} = \Gamma_{\text{mech}} + 2\gamma_{sv}$ [s:026]. The Neumann balance in the vertical direction gives $\sin\theta_d / \sin\theta_b = \Gamma_{\text{in}} / \gamma$, and the horizontal balance gives $\Gamma_{\text{out}} = \Gamma_{\text{in}} + \gamma\cos\theta_y$ (from Young's equation) [s:012][s:028].

We pick representative values: $\gamma = 63$ mN/m (glycerol at 20 °C), $\gamma_{sv} = 40.7$ mN/m (PS at 20 °C), and set $\Gamma_{\text{mech}} = 50$ mN/m [s:020]. Then $\Gamma_{\text{in}} = \Gamma_{\text{mech}} + \gamma_{sv} + \gamma_{sl}$ and $\Gamma_{\text{out}} = \Gamma_{\text{mech}} + 2\gamma_{sv}$. We solve for $\theta_d$ and $\theta_b$ using the cosine-law expressions from Eq. (4) and verify the sine-ratio identity [s:027].

```python
# [d:toy_check]
import numpy as np

# Parameters (mN/m) — values from paper spans [s:020]
gamma = 63.0          # glycerol surface tension at 20°C
gamma_sv = 40.7       # PS surface tension at 20°C
Gamma_mech = 50.0     # example mechanical tension in film

# Assume a Young's contact angle to get gamma_sl via Young's equation
theta_y = np.radians(70.0)  # example Young's angle
gamma_sl = gamma_sv - gamma * np.cos(theta_y)

# Tensions at contact line (Eq. definitions from [s:026])
Gamma_in = Gamma_mech + gamma_sv + gamma_sl
Gamma_out = Gamma_mech + 2.0 * gamma_sv

# Verify horizontal balance: Gamma_out = Gamma_in + gamma*cos(theta_y) [s:028]
assert np.isclose(Gamma_out, Gamma_in + gamma * np.cos(theta_y)), "Horizontal balance failed"

# Compute theta_d and theta_b from cosine law (Eq. 4 from [s:027])
cos_theta_d = ((Gamma_out / gamma)**2 + 1 - (Gamma_in / gamma)**2) / (2.0 * Gamma_out / gamma)
cos_theta_b = ((Gamma_out / gamma)**2 - 1 + (Gamma_in / gamma)**2) / (2.0 * Gamma_out * Gamma_in / gamma**2)

theta_d = np.arccos(cos_theta_d)
theta_b = np.arccos(cos_theta_b)

# Verify Neumann sine-ratio identity: sin(theta_d)/sin(theta_b) = Gamma_in / gamma [s:012]
ratio = np.sin(theta_d) / np.sin(theta_b)
assert np.isclose(ratio, Gamma_in / gamma, rtol=1e-12), f"Sine ratio mismatch: {ratio} vs {Gamma_in/gamma}"

# Verify physical constraint: theta_d + theta_b < pi
assert theta_d + theta_b < np.pi, "Angles sum exceeds pi — unphysical"

print(f"theta_d = {np.degrees(theta_d):.2f}°, theta_b = {np.degrees(theta_b):.2f}°")
print(f"sin(theta_d)/sin(theta_b) = {ratio:.6f}, Gamma_in/gamma = {Gamma_in/gamma:.6f}")
print("All assertions passed.")
```

The script confirms that the Neumann construction self-consistently yields contact angles whose sine ratio equals $\Gamma_{\text{in}}/\gamma$, and that the horizontal force balance $\Gamma_{\text{out}} = \Gamma_{\text{in}} + \gamma\cos\theta_y$ holds exactly [s:012][s:026][s:027].

## 6. Verification & Where It Breaks

**Verification:** The measured $\Gamma_{\text{mech}}/h$ collapsed all film thicknesses (45–110 nm) onto a single straight line with $x$-intercept at $T_g = 97\,^\circ$C, confirming the elastic membrane model $\Gamma_{\text{mech}} = \epsilon h E/(1-\nu)$ [s:022]. The extracted Young's modulus was in excellent agreement with literature values for PS [s:031]. Above $T_g$, the mechanical tension vanished and only interfacial tensions remained, consistent with the data in both the $\sin\theta_d/\sin\theta_b$ plot and the $\Gamma_{\text{mech}}/h$ plot [s:025]. At $T = 101\,^\circ$C (above $T_g$), the measured $\Gamma_{\text{in}}/\gamma = 0.69$ matched the predicted value of $0.7 \pm 0.1$ computed from interfacial tensions alone [s:029]. The predicted $\theta_d$ and $\theta_b$ from the Neumann cosine-law expressions matched the experimental angles within the uncertainty from the linear fit to $\cos\theta_y(T)$ [s:028][s:030].

**Where it breaks:** The analysis assumes the droplet is a small perturbation to the total membrane area, so the pretension is unchanged by droplet addition [s:014]. It also assumes the contact line is unpinned and the mechanical tension is uniform across it [s:014]. If the film were too thick or the droplet too large, the deformation would no longer be perturbative. Additionally, the technique relies on the film remaining flat and stress-free after annealing above $T_g$; if holes nucleated in the liquid film (which is inherently unstable to hole formation), the measurement would be invalid [s:008]. The approach also requires that the film thickness be uniform and that the spherical-cap fit to the droplet and bulge profiles is valid [s:010].
