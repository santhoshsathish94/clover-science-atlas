---
schema_version: '2.1'
id: W1986113254
kind: solved_problem
title: THE ADSORPTION OF GASES ON PLANE SURFACES OF GLASS, MICA AND PLATINUM.
year: 1918
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: public-domain
source_sha256: eeebf074f1177d9e24ebf9f6d915ee2afee03c1f48ac8f3f246da45ffb6f1230
one_sentence_insight: Gas adsorption on a solid surface saturates because each elementary
  surface site holds at most one molecule, so uptake rises with pressure only until
  every site is filled.
the_trick: 'Replace the vague notion of long-range surface attraction with a kinetic
  balance: molecules strike the surface at a calculable rate from kinetic theory,
  stick with a coefficient close to unity on bare sites, and evaporate at a rate proportional
  to the fraction of surface still uncovered. At equilibrium the condensation and
  evaporation rates cancel, yielding a single closed-form relation between pressure
  and adsorbed amount that naturally produces low-pressure linearity and high-pressure
  saturation.'
counterfactual: Without the one-molecule-per-site picture, adsorption appears as an
  unbounded coating process with no natural stopping point, making it impossible to
  explain why uptake plateaus at a definite monolayer limit. The gradual transition-layer
  model cannot account for stepwise site filling, definite molecular orientation,
  or crystal-face-dependent saturation.
enabling_conditions:
- Surface forces are short-ranged (effective range of order 10⁻⁸ cm) and saturable,
  so a single molecular layer blocks further condensation.
- Each elementary space on the crystal surface holds at most one adsorbed molecule
  or atom, giving a finite saturation capacity.
- Experiments use large, flat, clean surfaces (mica, glass, platinum) at low pressures
  to isolate monolayer adsorption from capillary condensation and multilayer effects.
- Molecular impact rate is calculable from kinetic theory using pressure, molecular
  weight, temperature, and the gas constant.
problem_structure:
  objects: A solid surface modeled as a discrete lattice of elementary spaces (adsorption
    sites), gas-phase molecules characterized by pressure, molecular weight, and temperature,
    and the adsorbed film treated as a two-dimensional population of occupied versus
    bare sites.
  unknown: The equilibrium adsorbed amount q as a function of gas pressure p, and
    the saturation capacity N0 corresponding to one molecule per elementary space.
  constraints: Each elementary space holds at most one molecule; surface forces are
    short-ranged and saturable; the sticking coefficient α is close to unity on bare
    sites and effectively zero on covered sites; the system is at thermodynamic equilibrium
    between condensation and evaporation fluxes.
  objective: Derive a closed-form pressure-adsorption relation that reproduces low-pressure
    proportionality, high-pressure saturation, and a definite monolayer limit, all
    from a single kinetic balance.
  regime: Low-to-moderate pressures on clean plane surfaces where monolayer adsorption
    dominates and capillary condensation, multilayer growth, and surface roughness
    are negligible.
  invariants: The total number of elementary spaces N0 per unit area is fixed by the
    crystal lattice; at saturation the occupied fraction approaches unity regardless
    of further pressure increase; the ratio of evaporation to condensation rates at
    equilibrium equals the bare-to-covered site ratio.
failed_attempts:
- approach: Eucken's transition-layer model treating the surface boundary as a miniature
    atmosphere with gradually varying density
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Eucken described the surface region as molecules attracted to the
    solid by action at a distance, producing a gradual density gradient rather than
    a discrete saturated layer, which could not explain why adsorption stops at exactly
    one molecular thickness or why different crystal faces yield distinct elementary
    spaces.
  span: s:003
- approach: Bakker's inverse-exponential attraction model for surface tension and
    adsorption
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Bakker used an inverse exponential attraction law to explain surface-tension
    phenomena, but this long-range force picture obscured the short-range saturation
    of surface forces whose effective range is of the order of 10⁻⁸ cm, making it
    impossible to predict monolayer saturation or definite molecular orientation on
    the surface.
  span: s:004
operator_interface:
  requires:
  - A discrete set of finite, countable binding sites on a bounded domain
  - Short-range interaction so that each site is independently occupiable
  - Known molecular flux rate from external driving (pressure, concentration)
  - Single-molecule-per-site occupancy constraint (or known extension)
  produces:
  - A saturating input-output response curve parameterized by site density and relative
    lifetime
  - Low-pressure linear regime and high-pressure plateau as diagnostic signatures
  - A maximum capacity bound equal to the number of available sites
  conflicts_with:
  - Sites that can hold multiple molecules without extension to multi-layer occupancy
  - Surfaces with long-range interactions violating site independence
  - Heterogeneous site distributions requiring a distribution of binding constants
    rather than a single relative life
operator_card:
  operator_class: fixed_point_or_contraction
  abstract_form: 'Model a bounded set of discrete sites as a lattice of finite capacity,
    then derive a saturating equilibrium by balancing an incoming flux rate against
    a departure rate proportional to the fraction of still-empty sites, yielding a
    rational function that contracts toward a fixed saturation bound.

    '
  before_state: 'A continuous external flux impinging on a boundary whose interaction
    with the incoming quantity is modeled as a gradual, unbounded transition layer
    extending into the bulk, with no natural capacity limit.

    '
  obstacle: 'Long-range attraction models predict unbounded accumulation and cannot
    explain why uptake stops at a definite finite value, nor why uptake is proportional
    to driving force at low intensity but plateaus at high intensity.

    '
  transformation: 'Discretize the boundary into a finite lattice of elementary sites,
    each holding at most one unit; compute the incoming flux from kinetic or transport
    theory; let the departure rate scale with the fraction of bare (unoccupied) sites;
    set incoming flux equal to departure flux at equilibrium to obtain a rational
    saturation function.

    '
  invariant_exploited: 'Conservation of site count — the total number of discrete
    sites is fixed, so occupied fraction plus bare fraction equals one, which closes
    the rate-balance equation and forces the rational-function form with a hard upper
    bound.

    '
  cost_paid: 'Assumes site independence (no lateral interactions between occupied
    sites), single-molecule occupancy per site, and short-range interaction range;
    heterogeneous or multi-layer scenarios require distributional or multi-parameter
    extensions that increase model complexity.

    '
  preconditions:
  - The domain of accumulation must be decomposable into a finite number of discrete,
    countable sites
  - The interaction range between the incoming quantity and each site must be short
    enough that sites are approximately independent
  - Each site must accommodate at most one unit (or the extension to multi-unit occupancy
    must be specified)
  - The incoming flux must be calculable from bulk properties (e.g., pressure, temperature)
    via an independent transport theory
  failure_modes:
  - When sites are heterogeneous with a distribution of binding energies, a single
    relative-lifetime parameter is insufficient and the rational function must be
    replaced by a distribution-weighted integral
  - When one site can hold multiple units, the saturation bound shifts and the simple
    rational form underestimates high-driving-force uptake
  - When interaction range is long (comparable to inter-site spacing), site independence
    breaks and cooperative effects produce non-Langmuir isotherm shapes
  - When a second layer begins to form beyond the primary saturation, the model's
    hard capacity bound is violated and must be extended to multi-layer kinetics
sources:
- id: W1986113254
  title: THE ADSORPTION OF GASES ON PLANE SURFACES OF GLASS, MICA AND PLATINUM.
  url: https://doi.org/10.1021/ja02242a004
solves:
- P-the-adsorption-of-gases-on-plane-surfaces-of-glass-mica-
uses:
- kinetic-theory-molecular-flux
- surface-site-lattice-discretization
- dynamic-equilibrium-rate-balance
breaks_obstacle:
- gradual-transition-layer-model
- unbounded-adsorption-assumption
depends_on: []
combines_with:
- ARXIV-2305.10981
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 54.89
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Langmuir showed that gas adsorption on a solid surface is governed by a finite number of elementary spaces, each holding at most one molecule, so that the adsorbed amount rises with pressure until every space is filled and saturation is reached [s:005][s:021].
- **The Trick:** Replace vague “surface attraction” with a kinetic balance: molecules strike the surface at a calculable rate, stick with coefficient α, and evaporate at a rate tied to the fraction of bare elementary spaces [s:015][s:016][s:017].
- **Counterfactual:** Without the one-molecule-per-space picture, adsorption looks like an unbounded coating process; with it, low-pressure proportionality, high-pressure saturation, and stepwise filling all follow from one equation [s:017][s:021][s:027].

## 1. What Was the Problem?
The problem was to decide whether gases adsorb as a gradual transition layer or as a sharply bounded surface film, because the gradual view had been applied broadly to surface tension and adsorption [s:003]. Langmuir’s alternative was that there is an abrupt change in properties through the surface of a solid or liquid, with surface atoms held by forces similar to those inside the solid [s:004]. The experimental difficulty was that ordinary adsorption measurements could be spoiled by capillary condensation, impure surfaces, and tiny gas quantities [s:007]. He therefore chose plane surfaces of glass, mica, and platinum, used gases at very low pressures, and worked with relatively large solid surfaces to make monolayer adsorption easier to isolate [s:007]. The key question was whether measured gas uptake matched a theory in which surface forces saturate after one molecular layer [s:005][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior surface theories treated the boundary as a miniature atmosphere whose density and properties varied gradually from liquid-like to vapor-like values [s:003]. Eucken described the transition layer as molecules attracted to the surface by an “action at a distance,” while Bakker used an inverse exponential attraction to explain surface-tension phenomena [s:003][s:004]. That picture did not naturally explain why adsorption often stops at a single molecular layer, why molecules orient in definite ways, or why different crystal faces give definite elementary spaces [s:005][s:008]. The real bottleneck was therefore conceptual and experimental at once: long-range attraction models obscured the short-range saturation of surface forces, whose effective range was found to be extremely small, of the order of `IO+ cm` [s:005]. Experiments also had to avoid capillary condensation and measure very small gas volumes accurately [s:007].

## 3. What Solution Worked
The working solution was a surface-site kinetic theory: a crystal or solid surface contains elementary spaces, each capable of holding one adsorbed molecule or atom, and adsorption proceeds until those spaces are chemically saturated [s:005][s:009]. The rate at which molecules strike the surface is calculated from kinetic theory, while the rate of evaporation depends on the fraction of surface still bare [s:015][s:016][s:017]. At equilibrium, condensation on bare surface balances evaporation, giving a relation between pressure and adsorbed amount [s:017][s:018]. At very low pressure, the adsorbed amount is proportional to pressure; at high pressure, the occupied fraction approaches one and adsorption approaches a saturation limit [s:020][s:021]. Langmuir also extended the model to several kinds of elementary spaces, amorphous surfaces, multi-molecule spaces, atomic adsorption, and thicker films [s:024][s:027][s:028][s:029][s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Identify the surface as a lattice of atoms, so that a unit area contains a definite number of elementary spaces, each able to hold one adsorbed molecule or atom [s:008][s:009].  
2. Treat surface forces as short-ranged and saturable, so that once a single molecular layer covers the surface, further condensation is negligible [s:005][s:017].  
3. Calculate the molecular impact rate from pressure, molecular weight, temperature, and the gas constant, giving the flux of molecules striking the surface [s:015][s:016].  
4. Let α be close to unity, so most striking molecules condense on bare surface, while molecules striking covered surface evaporate so quickly that they are effectively reflected [s:017].  
5. Write the adsorbed amount in terms of the fraction of bare surface and the relative life of an adsorbed molecule, producing the pressure-adsorption relation [s:018][s:019].  
6. In the low-pressure limit, evaporation dominates the correction terms, so adsorbed amount becomes proportional to pressure [s:020].  
7. In the high-pressure limit, occupied fraction approaches saturation, so adsorption approaches a definite limit corresponding to one molecule per elementary space [s:021][s:022].

## 5. Concrete Walkthrough / Core Equation
Take a toy surface with `N0 = 1000` elementary spaces per square centimeter and a relative life `τ = 0.20` per pressure unit [d:toy_check]. The core relation is `q = N0 τ p / (1 + τ p)`, where `q` is adsorbed amount and `p` is pressure [s:018][s:019]. At `p = 0.50`, the denominator is `1 + 0.20 × 0.50 = 1.10`, so `q = 1000 × 0.20 × 0.50 / 1.10 = 90.909...` molecules per square centimeter [d:toy_check]. At `p = 100`, the denominator is `1 + 0.20 × 100 = 21`, so `q = 1000 × 0.20 × 100 / 21 = 952.380...`, close to the saturation value `1000` [s:021][s:022]. At very low pressure, `τp` is negligible compared with unity, so the formula reduces to `q ≈ N0 τ p`, matching the low-pressure proportionality [s:020].

```python
# [d:toy_check]
import numpy as np

def langmuir_q(p, N0, tau):
    return N0 * tau * p / (1.0 + tau * p)

N0 = 1000.0
tau = 0.20

q_half = langmuir_q(0.50, N0, tau)
q_high = langmuir_q(100.0, N0, tau)
q_low = langmuir_q(1e-6, N0, tau)

assert np.isclose(q_half, 1000.0 * 0.20 * 0.50 / 1.10)
assert np.isclose(q_high, 1000.0 * 0.20 * 100.0 / 21.0)
assert q_high < N0
assert np.isclose(q_low, N0 * tau * 1e-6, rtol=1e-5)
```

## 6. Verification & Where It Breaks
Verification came from experiments on large plane surfaces, especially mica, glass, and platinum, using low-pressure gases and careful blank measurements [s:002][s:007][s:037]. Hydrogen calibration showed no measurable adsorption of hydrogen by glass or mica even at liquid-air temperatures, which justified using hydrogen for pressure-ratio calibration [s:039]. Heating experiments showed that glass and mica released water vapor and other gases, and the measured water quantities were interpreted in terms of molecular layers and dissolved water rather than simple adsorption [s:040][s:042]. The model breaks when its assumptions fail: amorphous surfaces may have many unlike elementary spaces, so a single relative life is replaced by a distribution [s:027]. It also breaks when one elementary space can hold more than one molecule, when atoms recombine before evaporation, or when films grow beyond one molecular thickness near saturation [s:028][s:029][s:030][s:033].
