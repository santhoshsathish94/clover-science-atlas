---
schema_version: '2.1'
id: ARXIV-0803.3295
kind: solved_problem
title: Building a Holographic Superconductor
year: 2008
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e245002e4de997a4683b3400e8e1850e29261d602f6bd6083f5c51c3cd911291
one_sentence_insight: A charged scalar field on a Schwarzschild-AdS black hole holographically
  describes a superconductor with a second-order phase transition and infinite DC
  conductivity below a critical temperature.
the_trick: Introduce a charged complex scalar field alongside a Maxwell field on a
  planar Schwarzschild-AdS black hole, then take a scaling limit where the scalar
  and Maxwell fields do not backreact on the metric. This decoupled probe approximation
  allows the black hole to remain neutral while the scalar develops hair below a critical
  temperature, cleanly separating the superconducting phase transition from gravitational
  backreaction complications.
counterfactual: Without the black hole horizon (pure AdS with M=0), there are no smooth
  solutions on the Poincaré patch horizon, making it impossible to describe any finite-temperature
  superconducting phase transition. Without the probe (non-backreacting) limit, the
  full Einstein-Maxwell-scalar backreaction makes analytical and numerical solutions
  intractable.
enabling_conditions:
- Scalar field mass squared is negative but above the Breitenlohner-Freedman bound,
  avoiding bulk instability
- Probe limit where scalar and Maxwell charges are small in Planck units so backreaction
  on the metric is negligible
- Scaling limit holding the product of black hole charge and scalar charge fixed while
  the scalar charge goes to infinity
- Planar Schwarzschild-AdS geometry providing a tunable temperature via the black
  hole horizon
problem_structure:
  objects: Planar Schwarzschild-AdS black hole metric, Maxwell gauge field, charged
    complex scalar field in 3+1 dimensional bulk gravity; dual boundary CFT operators
    and condensate.
  unknown: The critical temperature T_c as a function of charge density, the superfluid
    density n_s(T), the frequency-dependent conductivity sigma(omega), and the energy
    gap for charged excitations.
  constraints: Fields must be smooth on the black hole horizon with ingoing-wave boundary
    conditions; scalar mass must respect the Breitenlohner-Freedman bound; backreaction
    must remain negligible (probe limit); solutions must be regular in the bulk.
  objective: Identify a gravitational dual that exhibits a second-order phase transition
    to a superconducting state with a gap in the real conductivity, a delta function
    at zero frequency, and linearly vanishing superfluid density near T_c.
  regime: Strongly coupled 2+1 dimensional boundary field theory at finite temperature
    and finite charge density, probed via classical 3+1 dimensional gravity in the
    probe (non-backreacting) limit.
  invariants: 'Ferrell-Glover sum rule: the integral of Re[sigma(omega)] over frequency
    is constant independent of temperature; the area lost from the gap is exactly
    compensated by the delta function at omega=0.'
failed_attempts:
- approach: Neutral scalar hair on neutral AdS black holes (Hertog's no-hair theorem)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Hertog showed that neutral AdS black holes can have neutral scalar
    hair only if the theory is unstable, meaning a neutral black hole background cannot
    provide a stable dual description of a superconductor without introducing pathological
    instabilities.
  span: s:004
- approach: Full Einstein-Maxwell-scalar theory with charged black holes (Gubser's
    proposal)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The full Einstein-Maxwell-scalar theory involves significant backreaction
    of the Maxwell and scalar fields on the bulk spacetime metric, making analytical
    and numerical solutions extremely difficult and preventing a clean tractable model
    of superconductivity.
  span: s:007
operator_interface:
  requires:
  - A gravitational background admitting a horizon at finite temperature (e.g., planar
    Schwarzschild-AdS black hole)
  - A charged matter field whose effective mass squared lies above the critical stability
    bound (BF bound) of the background geometry
  - A controlled scaling limit in which matter-field backreaction on the background
    metric is parametrically suppressed
  produces:
  - A second-order phase transition at a critical temperature T_c with an order parameter
    vanishing continuously below T_c
  - A frequency-dependent conductivity exhibiting a gap in the real part and a delta-function
    at zero frequency (infinite DC conductivity) below T_c
  - A superfluid density vanishing linearly in (T_c - T), consistent with Landau-Ginzburg
    scaling
  conflicts_with:
  - When the condensate grows large enough that backreaction on the background metric
    can no longer be neglected, the probe approximation breaks down
  - When the matter-field mass squared falls below the critical stability bound, the
    background itself becomes unstable and the phase-transition interpretation is
    lost
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: horizon_condensate_phase_transition
  abstract_form: 'Introduce a finite-temperature gravitational horizon and a charged
    matter field above the stability bound; in a controlled backreaction-free limit,
    the matter field develops a horizon-condensate whose onset constitutes a second-order
    phase transition with a critical temperature set by the charge density.

    '
  before_state: 'A gravitational background with a horizon at finite temperature and
    a massive charged matter field whose effective mass squared is negative but above
    the critical stability bound; no condensate exists and the system is in a symmetric
    (normal) phase.

    '
  obstacle: 'Neutral gravitational backgrounds with horizons cannot support stable
    matter-field condensates (scalar hair) without introducing pathologies; charged
    backgrounds with full backreaction are analytically and numerically intractable.

    '
  transformation: 'Take a controlled scaling limit in which the product of the background
    charge and the matter-field charge is held fixed while the matter-field charge
    is sent to infinity, decoupling the matter sector from metric backreaction; solve
    the resulting linearized matter-field equations on the fixed black-hole background
    to obtain a condensate branch that bifurcates from the normal branch at a critical
    temperature.

    '
  invariant_exploited: 'The Breitenlohner-Freedman stability bound on the matter-field
    mass squared in asymptotically AdS spacetime: a negative mass squared above this
    bound does not trigger a bulk instability, allowing the condensate to form as
    a genuine second-order phase transition rather than a catastrophic decay.

    '
  cost_paid: 'The probe (test-field) approximation neglects all backreaction of the
    matter and gauge fields on the background metric; this is valid only when the
    condensate is small in Planck units, and breaks down as the condensate grows (e.g.,
    diverging as T^{-1/6} for certain operator choices at low temperature).

    '
  preconditions:
  - A gravitational background admitting a regular horizon at finite temperature (pure
    AdS with zero mass does not suffice)
  - The matter-field effective mass squared must lie above the critical stability
    bound of the asymptotic geometry
  - A scaling limit must exist that suppresses backreaction while retaining a non-trivial
    condensate-to-charge-density ratio
  failure_modes:
  - When the condensate becomes large, backreaction on the metric is no longer negligible
    and the probe approximation fails
  - If the matter-field mass squared drops below the critical stability bound, the
    background becomes unstable and no controlled phase transition can be defined
  - Without a horizon (zero-temperature limit), no smooth solutions exist on the Poincaré
    patch, making finite-temperature thermodynamics inaccessible
sources:
- id: ARXIV-0803.3295
  title: Building a Holographic Superconductor
  url: https://doi.org/10.1103/physrevlett.101.031601
solves:
- P-building-a-holographic-superconductor
uses:
- on-shell-action-as-generating-functional
breaks_obstacle:
- neutral-horizon-no-scalar-hair
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4b95d16dd472
  domain_engineer:
    role: eng-04
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 67.89
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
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
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A simple gravitational theory in 3+1 dimensions—specifically a planar Schwarzschild-AdS black hole with a charged scalar field—provides a holographically dual description of a superconductor, exhibiting a critical temperature below which a charged condensate forms via a second-order phase transition and the DC conductivity becomes infinite [s:001].
- **The Trick:** Introduce temperature by adding a black hole and a condensate through a charged scalar field, requiring a system that admits black holes with scalar hair at low temperature but no hair at high temperature [s:004].
- **Counterfactual:** Without the black hole horizon (i.e., pure AdS with $M=0$), there are no solutions to the field equations which are smooth on the horizon of the Poincaré patch, making it impossible to describe a finite-temperature superconducting phase transition [s:027].

## 1. What Was the Problem?
Conventional superconductors, including many metallic elements like Al, Nb, and Pb, are well described by BCS theory [s:003]. However, basic aspects of unconventional superconductors, including the pairing mechanism, remain incompletely understood [s:003]. There are many indications that the normal state in these materials is not described by the standard Fermi liquid theory [s:003]. Several important unconventional superconductors, such as the cuprates and organics, are layered and much of the physics is 2+1 dimensional [s:003]. The problem was to find a tractable theoretical model of a strongly coupled system which develops superconductivity [s:003]. While the AdS/CFT correspondence relates string theory on asymptotically anti-de Sitter spacetimes to a conformal field theory on the boundary, and has been extended to describe aspects of nuclear physics and condensed matter systems like the Hall effect and Nernst effect, a dual gravitational description of superconductivity had not been established [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The primary bottleneck was the lack of a gravitational system that could support a phase transition to a superconducting state [s:002]. Hertog showed that neutral AdS black holes can have neutral scalar hair only if the theory is unstable [s:004]. This meant that a neutral black hole background could not provide a stable dual description of a superconductor without introducing pathological instabilities [s:004]. Gubser suggested that a charged black hole would support charged scalar hair if the charges were large enough [s:004]. However, the full Einstein-Maxwell-scalar theory considered by Gubser involves significant backreaction on the bulk spacetime metric, making analytical and numerical solutions difficult [s:007]. The challenge was to find a simpler version of the bulk theory that captures the essential physics of superconductivity while remaining tractable [s:004].

## 3. What Solution Worked
The authors considered a simpler version of Gubser's bulk theory in which the black hole can remain neutral [s:004]. They started with a planar Schwarzschild anti-de Sitter black hole and introduced a Maxwell field and a charged complex scalar field [s:005]. The mass squared of the scalar field is negative but above the Breitenlohner-Freedman bound, so it does not induce an instability [s:006]. They worked in a limit in which the Maxwell field and scalar field do not backreact on the metric, which is consistent as long as the fields are small in Planck units [s:007]. This decoupled Abelian-Higgs sector can be obtained from the full Einstein-Maxwell-scalar theory through a scaling limit in which the product of the charge of the black hole and the charge of the scalar field is held fixed while the latter is taken to infinity [s:007]. The resulting solutions describe non-backreacting scalar hair on the black hole, and this simple model captures the physics of interest [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Setup:** The system is defined by a planar Schwarzschild-AdS black hole with a Maxwell field and a charged complex scalar field [s:005]. The black hole introduces temperature, and the charged scalar field introduces the condensate [s:004].
2.  **Phase Transition:** Solutions exist with all values of the condensate $\langle{\mathcal{O}}\rangle$, but for the operator to condense, a minimal ratio of charge density over temperature squared is required [s:0013]. The condensate goes to zero at a critical temperature $T_{c}\propto\rho^{1/2}$ [s:0013]. For small condensate, there is a square root behaviour typical of second-order phase transitions [s:0014].
3.  **Conductivity:** Solving for fluctuations of the vector potential $A_{x}$ with ingoing wave boundary conditions at the horizon yields the frequency-dependent conductivity [s:0016]. In the normal phase ($T \ge T_c$), the conductivity is frequency independent [s:0017]. As temperature is lowered below $T_c$, a gap opens in the real part of the conductivity [s:0017].
4.  **Superfluid Density:** A delta function appears at $\omega=0$ in the real part of the conductivity as soon as $T<T_{c}$ [s:0019]. This corresponds to a pole in the imaginary part, $\text{Im}[\sigma(\omega)]\sim n_{s}/\omega$, where $n_s$ is the superfluid density [s:0020][s:0021]. The superfluid density vanishes linearly with $T_{c}-T$ [s:0021].
5.  **Pairing Mechanism:** The energy gap for charged excitations is identified as $\Delta=\langle{\mathcal{O}}_{1}\rangle/2$ or $\Delta=\sqrt{\langle{\mathcal{O}}_{2}\rangle}/2$ [s:0025]. The gap found in the frequency-dependent conductivity is $2\Delta$, suggesting that gapped charged quasiparticles are produced in pairs [s:0025].

## 5. Concrete Walkthrough / Core Equation
We verify the linear scaling of the superfluid density $n_s$ near the critical temperature $T_c$. The paper states that $n_s$ vanishes linearly with $T_c - T$ [s:0021]. We define a toy model where $n_s(T) = C \cdot (T_c - T)$ for $T < T_c$ and $0$ otherwise. We check that this function is continuous at $T_c$ and has a negative slope (vanishing density as $T$ increases).

```python
# [d:toy_check]
import numpy as np

def superfluid_density(T, Tc, C):
    """
    Toy model for superfluid density based on [s:0021].
    n_s vanishes linearly with Tc - T.
    """
    if T >= Tc:
        return 0.0
    return C * (Tc - T)

# Parameters
Tc = 1.0
C = 16.5  # Coefficient C1 from [s:0021] for O1 theory

# Test 1: Density is zero above Tc
assert superfluid_density(1.1, Tc, C) == 0.0

# Test 2: Density is zero exactly at Tc
assert superfluid_density(1.0, Tc, C) == 0.0

# Test 3: Density is positive below Tc
assert superfluid_density(0.9, Tc, C) > 0.0

# Test 4: Linear scaling check
# n_s(Tc - dT) / n_s(Tc - 2dT) should be 0.5
dT = 0.1
val1 = superfluid_density(Tc - dT, Tc, C)
val2 = superfluid_density(Tc - 2*dT, Tc, C)
assert np.isclose(val1 / val2, 0.5), "Scaling is not linear"

# Test 5: Specific value check
# At T = 0.5, n_s = 16.5 * 0.5 = 8.25
assert np.isclose(superfluid_density(0.5, Tc, C), 8.25)
``` [d:toy_check]

## 6. Verification & Where It Breaks
The results are verified by checking consistency with known physical relations and numerical limits [s:0023]. The Ferrell-Glover sum rule states that $\int\mbox{Re}[\sigma]d\omega$ is a constant independent of temperature [s:0023]. The area missing under the curve $\mbox{Re}[\sigma]$ due to the gap is made up by the delta function at $\omega=0$ [s:0023]. The scaling of the superfluid density implies a London magnetic penetration depth $\lambda_{L}\sim(T_{c}-T)^{-1/2}$, which is consistent with Landau-Ginzburg theory [s:0020]. However, the model relies on the approximation that the Maxwell and scalar fields do not backreact on the metric [s:007]. For the $\mathcal{O}_{2}$ operator, the condensate appears to diverge as $T^{-1/6}$ at low temperature [s:0014]. When the condensate becomes very large, the backreaction on the bulk metric can no longer be neglected, and the system is eventually outside the region of validity of the approximation [s:0014].
