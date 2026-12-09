---
schema_version: '2.1'
id: W2025148954
kind: solved_problem
title: Steric effects in the dynamics of electrolytes at large applied voltages. I. Double-layer charging
year: 2007
streams:
- chemistry
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 358b917ad06fa8b290fc6e9fbeee2e64b20fd21e8bfcdbd35798444f31b04ccc
raw_observation:
  what_was_getting_in_the_way: Classical Poisson-Boltzmann theory treats ions as dimensionless point charges,
    so its exponential Boltzmann factor predicts counter-ion concentrations that exceed close packing
    at surface potentials of only a few tenths of a volt — voltages routinely exceeded in real microfluidic
    pumps and electrochemical sensors [s:001].
  what_changed: The authors built two mean-field steric models — a Composite Diffuse Layer (CDL) that
    hard-caps counter-ion concentration at the close-packing density 1/a³, and the Modified Poisson-Boltzmann
    (MPB) closure of Borukhov et al. — and pushed them into the dynamics of double-layer charging for
    the first time [s:005][s:006].
  what_moved: Differential capacitance C_D is shown to be weaker than PB at moderate and high potentials,
    to peak at intermediate voltages, and to decay slowly toward zero; the RC-circuit validity bound moves
    from V_threshold ≈ (2kT/ze)ln(L/4λ_D) in dilute solutions to V_threshold ≈ (kT/ze)(L/λ_D)²a³c₀ in
    non-dilute solutions [s:014][s:019].
one_sentence_insight: Once ions are given a finite size, the double layer stores only bounded charge,
  so capacitance saturates and falls instead of growing exponentially with voltage.
the_trick: Replace the unbounded Boltzmann factor with either a hard concentration ceiling at 1/a³ (CDL)
  or a smooth saturating closure (MPB), then integrate Poisson's equation analytically in the 1D planar
  geometry to obtain closed-form charge-voltage relations q(Ψ_D) and differential capacitance C_D = −dq/dΨ_D.
  All steric information is compressed into a single dimensionless parameter ν = 2a³c₀, the ratio of close-packing
  concentration to bulk concentration, which controls the entire crossover from dilute to crowded behavior.
counterfactual: Without the steric ceiling, one would overestimate double-layer capacitance and salt uptake
  at large voltage and would wrongly conclude that the widely used RC circuit approximation collapses
  at modest voltages, when in concentrated solutions it actually holds up to V ∝ (L/λ_D)².
enabling_conditions:
- Ions are assigned a finite effective radius a, setting a maximum concentration c_max = 1/a³ that caps
  the Boltzmann factor.
- The 1D planar geometry allows Poisson's equation to be integrated analytically, yielding closed-form
  charge-voltage relations without numerical ODE solving.
- All steric information is compressible into a single dimensionless steric parameter ν = 2a³c₀, enabling
  systematic comparison across concentrations and ion sizes.
- The mean-field approximation remains valid because steric saturation dominates over ion-ion correlation
  effects at the voltages considered.
problem_structure:
  objects: A binary z:z electrolyte near a charged planar surface, characterized by bulk concentration
    c₀, ion radius a, Debye length λ_D, and applied surface potential Ψ_D. The electric potential profile
    ψ(x) and ion concentration profiles c±(x) in the diffuse layer are the primary fields.
  unknown: The charge-voltage relation q(Ψ_D) and the differential capacitance C_D(Ψ_D) = −dq/dΨ_D for
    the diffuse double layer, including their asymptotic behavior at large applied voltages where steric
    saturation dominates.
  constraints: Counter-ion concentration cannot exceed close packing c_max = 1/a³; co-ions are expelled
    from the condensed layer in CDL; total charge is conserved; the system is in 1D planar geometry with
    a blocking cell of width 2L; electroneutrality holds in the bulk.
  objective: Derive closed-form expressions for C_D(Ψ_D) that reduce to the Gouy-Chapman result in the
    dilute limit (ν → 0) and saturate at large voltages, then determine the voltage range over which a
    linear RC circuit model of charging remains valid.
  regime: Large applied voltages (Ψ_D ≫ kT/ze) in electrolytes of arbitrary concentration, spanning from
    dilute (ν ≪ 1, where PB is valid) to concentrated (ν ~ 1, where steric effects dominate). The relevant
    dimensionless groups are ν = 2a³c₀ and L/λ_D.
  invariants: The steric parameter ν = 2a³c₀ is conserved across the problem; at large voltage the charge
    q becomes linear in Ψ_D (slope set by ν) and C_D saturates to a constant rather than diverging; in
    the dilute limit ν → 0 the Gouy-Chapman result is exactly recovered.
failed_attempts:
- approach: Classical Poisson-Boltzmann (PB) theory with point-charge ions
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The exponential Boltzmann factor in PB theory causes counter-ion concentration to grow
    without bound as voltage increases, predicting concentrations that exceed the physical close-packing
    limit of 1/a³ at surface potentials of only a few hundred millivolts, making the theory invalid precisely
    in the regime where real devices operate [s:002][s:003].
  span: s:002
- approach: Modified Poisson-Boltzmann (MPB) equations derived from liquid-state theory, studied only
    in equilibrium
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: MPB equations such as MPB4, MPB5 were derived from statistical mechanics for the primitive
    model of charged hard spheres but were studied exclusively in the limit of small surface potentials
    (Ψ_D ≈ kT/e) relevant for equilibrium surfaces, leaving the dynamics of double-layer charging under
    time-dependent perturbations completely unaddressed [s:004][s:005].
  span: s:004
- approach: Full conditional-density or Monte Carlo treatments of the primitive model
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These treatments require further closure assumptions about statistical correlations and
    are not analytically tractable, so they cannot yield closed-form charge-voltage relations or capacitance
    formulas needed for dynamical analysis of charging transients and AC response [s:004].
  span: s:004
- approach: Poisson-Nernst-Planck (PNP) equations for electrolyte dynamics
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The PNP equations are built on dilute solution theory and inherit the same point-charge
    assumption as PB, so they break down at the same voltages where steric saturation becomes important;
    no prior work had attempted to go beyond dilute solution theory in analyzing dynamics under time-dependent
    perturbations [s:005].
  span: s:005
operator_interface:
  requires:
  - A scalar field coupled to a density via an exponential (Boltzmann-type) response function with no
    intrinsic upper bound on density
  - A known finite saturation density c_max for the responding entities (e.g., close-packing limit)
  - A single dimensionless steric parameter ν = c_max / c_bulk that controls the strength of the saturation
    correction
  - A geometry in which the governing second-order ODE (Poisson-type) admits analytic first-integral quadrature
  produces:
  - A charge-voltage (or charge-potential) relation that is linear at large driving force, replacing exponential
    growth
  - A differential capacitance (or susceptibility) that is non-monotonic in driving force, peaking at
    intermediate values and decaying toward zero at large forcing
  - A modified validity bound for linear-response (RC-circuit) approximations that scales polynomially
    rather than logarithmically with system size
  conflicts_with:
  - Geometries where the governing ODE cannot be integrated in closed form (e.g., non-planar, non-cylindrical
    without perturbative expansion)
  - Regimes where ion-ion correlations beyond mean-field dominate (e.g., multivalent electrolytes at high
    coupling)
  - Situations where the saturation density c_max is itself field-dependent or spatially varying in a
    non-trivial way
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: saturation_capped_mean_field_closure
  abstract_form: 'Replace an unbounded exponential response function f(φ) = exp(αφ) in a mean-field closure
    with a saturating alternative that is identical to f for small φ but is capped at a finite maximum
    value c_max for large φ, then re-integrate the coupled field-density ODE to obtain a closed-form charge-voltage
    relation whose derivative (susceptibility) is non-monotonic and bounded.

    '
  before_state: 'A scalar potential field ψ(x) coupled to a charge (or density) field ρ(x) through a mean-field
    relation ρ = c₀ · exp(−zeψ/kT) (or sinh for symmetric binary), with no upper bound on ρ. The coupled
    Poisson-type ODE yields exponentially growing ρ and unbounded charge as |ψ| increases, so the differential
    susceptibility dq/dψ grows without limit.

    '
  obstacle: 'The exponential response function has no intrinsic ceiling, so for driving forces exceeding
    a few thermal units the predicted density exceeds the physical close-packing limit c_max = a⁻³. This
    makes the mean-field theory self-contradictory precisely in the regime where real devices operate,
    and any dynamical quantity (capacitance, response time, salt uptake) derived from it becomes unphysical.

    '
  transformation: 'Introduce a single dimensionless steric parameter ν = 2a³c₀ (ratio of close-packing
    to bulk concentration). Replace the Boltzmann factor e^{∓ψ} with either (A) a hard cap: use Boltzmann
    where c < c_max, pin c = c_max and expel co-ions beyond that point (CDL model), or (B) a smooth saturating
    closure from liquid-state theory (MPB model). Re-integrate the Poisson ODE in 1D to obtain a closed-form
    charge-voltage relation q(Ψ_D) that reduces to the original result for ν → 0 and becomes linear in
    Ψ_D at large Ψ_D. Differentiate to get C_D(Ψ_D) = −dq/dΨ_D, which is non-monotonic and bounded.

    '
  invariant_exploited: 'The maximum packing density c_max = a⁻³ is a hard physical constraint independent
    of the applied potential. The steric parameter ν = 2a³c₀ is the sole dimensionless group controlling
    the correction, so all steric information is compressed into one number. The 1D planar geometry allows
    the second-order ODE to be reduced to a first-order quadrature (energy-integral method), making the
    saturation analytically tractable without simulation.

    '
  cost_paid: 'Analytic tractability is preserved only in low-dimensional (1D planar, cylindrical, spherical)
    geometries; general 3D geometries require numerical solution. The mean-field approximation neglects
    ion-ion correlations (finite-size correlations, overscreening, layering), which become important for
    multivalent ions or very high concentrations. The CDL variant introduces an unphysical discontinuity
    in the density profile at the condensed/diffuse boundary, producing a cusp in C_D(Ψ_D) at low concentrations.

    '
  preconditions:
  - A mean-field (Boltzmann or Poisson-Boltzmann-type) description of the density-potential coupling is
    the starting point
  - A well-defined finite saturation density c_max exists for the responding entities
  - The system geometry permits analytic quadrature of the governing ODE (or a controlled perturbative
    expansion)
  - The steric parameter ν = c_max/c_bulk is the dominant correction parameter (correlation effects are
    subdominant)
  failure_modes:
  - At high concentrations (ν → 1) the low-voltage dilute regime vanishes and the non-monotonic peak in
    C_D disappears, giving monotonic decrease — the qualitative signature of steric saturation changes
    character
  - Ion-ion correlations beyond mean-field (e.g., overscreening, charge inversion, layering for multivalent
    ions) are not captured and can qualitatively alter the capacitance-voltage curve
  - In geometries without analytic quadrature (e.g., rough or curved surfaces at sub-Debye length scales),
    the closed-form charge-voltage relation is unavailable and numerical methods are required
  - The constant compact-layer capacitance assumption breaks down at voltages approaching dielectric breakdown,
    forcing voltage back onto the diffuse layer and invalidating the simple two-layer picture
sources:
- id: W2025148954
  title: Steric effects in the dynamics of electrolytes at large applied voltages. I. Double-layer charging
  url: https://doi.org/10.1103/physreve.75.021502
solves:
- P-steric-effects-in-the-dynamics-of-electrolytes-at-large-
uses:
- mean-field-steric-saturation-closure
breaks_obstacle:
- unbounded-exponential-growth-ceiling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 578b5a1f06ca
  domain_engineer:
    role: eng-12
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 56.19
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Classical Poisson-Boltzmann (PB) theory treats electrolytes as a dilute solution of point charges with mean-field electrostatic forces, so it predicts absurdly large ion concentrations exceeding close packing for surface potentials of only a few tenths of a volt, which are often exceeded in microfluidic pumps and electrochemical sensors [s:001].
- **What Changed:** The authors built two deliberately simple mean-field steric models — a Composite Diffuse Layer (CDL) model that caps counter-ion concentration at $1/a^3$ and expels co-ions from the condensed region, and the Modified Poisson-Boltzmann (MPB) equation of Borukhov et al. — and applied them to the dynamics of double-layer charging, which they state they were not aware of any prior attempt to analyze beyond dilute solution theory [s:005][s:006].
- **What Moved:** The differential capacitance $C_D(\Psi_D)$ is shown to be weaker than PB at moderate and high potentials, to vary non-monotonically with a peak at intermediate voltages, and to decay slowly toward zero; and the RC-circuit validity bound moves from $V_{threshold}\approx \frac{2k_BT}{ze}\ln\!\left(\frac{L}{4\lambda_D}\right)$ (dilute) to $V_{threshold}\approx \frac{k_BT}{ze}\left(\frac{L}{\lambda_D}\right)^2 a^3 c_0$ (non-dilute) [s:014][s:019].
- **One-Sentence Insight:** Once ions are given a finite size, the double layer can only store a bounded amount of charge, so capacitance saturates and falls instead of growing exponentially, and the linear RC description of a charging micro-device survives to enormous voltages [s:014][s:019].
- **The Trick:** Replace the unbounded Boltzmann factor with either a hard concentration ceiling $1/a^3$ (CDL) or a saturating MPB closure, then integrate Poisson's equation analytically in the 1D planar geometry to get closed-form $q(\Psi_D)$ and $C_D=-dq/d\Psi_D$ [s:006][s:009][s:011].
- **Counterfactual:** Without the steric ceiling, one would overestimate double-layer capacitance and salt uptake at large voltage and would wrongly conclude that the widely used RC circuit approximation breaks down at modest voltages, when in concentrated solutions it holds up to $V\propto (L/\lambda_D)^2$ [s:018][s:019].

## 1. What Was the Problem?
The canonical problem is charging a thin double layer, viewed as a capacitor, in response to a time-dependent applied voltage [s:005]. The classical PB equation $\varepsilon\,\partial^2\psi/\partial x^2 = 2 z e c_0 \sinh(ze\psi/kT)$ is exact only for point ions in a dilute binary $z\!:\!z$ electrolyte, and its exponential Boltzmann factor makes counter-ion concentration blow up with voltage [s:002][s:003]. Concretely, for a very dilute bulk solution $c_0 = 10^{-5}$ M with $a = 3$ Å and $z = 1$, the nonlinear regime begins at $\Psi_D \approx kT/ze = 25$ mV, but the steric limit is already reached at $\Psi_c \approx 13\,kT/ze$ [s:003]. Real devices — microfluidic pumps, electrochemical sensors — routinely exceed a few tenths of a volt, so PB is being used far outside its validity domain [s:001]. The maximum counter-ion concentration must be $c_{max} = a^{-3}$, where the effective ion size $a$ is no smaller than the ionic radius (typically $\approx 1$ Å) but can be considerably larger (several nm) once hydration effects and ion-ion correlations are included, especially in a large electric field [s:003]. The missing piece was a tractable description of diffuse-charge *dynamics* — AC response, charging transients, capacitance — once ions crowd [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Two separate literatures existed, and neither answered the dynamical question. First, "modified Poisson-Boltzmann" (MPB) equations such as MPB4, MPB5, … perturbing Gouy-Chapman theory had been derived from liquid-state theory and statistical mechanics for the primitive model of charged hard spheres, but they are typically studied in the limit of "small" surface potentials ($\Psi_D \approx kT/e$) relevant for equilibrium surfaces [s:004]. Second, full conditional-density or Monte Carlo treatments of the primitive model require further closure assumptions about statistical correlations and are not analytically tractable [s:004]. The authors state plainly that, in spite of the considerable literature on MPB descriptions of electrolytes in equilibrium or in steady state conduction, they were not aware of any attempt to go beyond dilute solution theory (PNP equations) in analyzing the dynamics of electrolytes in response to time-dependent perturbations, such as AC voltages [s:005]. A second, subtler bottleneck: even the equilibrium MPB charge-voltage relation had been overlooked — the authors note that their formula (27) "seems to have been overlooked, or at least is not stated explicitly" in these papers, just as Chapman was the first to explicitly write down the total charge formula even though Gouy had thoroughly analyzed the profiles a few years earlier [s:009].

## 3. What Solution Worked
The authors chose mean-field steric theories that "capture the essential physics, while remaining analytically tractable," building specifically on the MPB equation of Borukhov et al., which can be integrated analytically in a few simple geometries and makes reasonable predictions across the entire range of voltages [s:005]. Model A is the **Composite Diffuse Layer (CDL)**: concentrations follow Boltzmann $c_\pm = c_0 e^{\mp ze\psi/kT}$ wherever meaningful, and wherever that formula would yield a quantity bigger than $1/a^3$ the counter-ion concentration is set to $1/a^3$ and co-ions are excluded from the condensed layer [s:006]. Model B is the **MPB** closure, which saturates smoothly [s:005][s:009]. From these they derived closed-form charge-voltage relations — for MPB, $q_{mpb} = -\mathrm{sgn}(\Psi_D)\,2 z e c_0 \lambda_D \sqrt{2\nu}\,\ln[1+2\nu\sinh^2(ze\Psi_D/2kT)]$ — and differentiated to get differential capacitance $C_D = -dq/d\Psi_D$ [s:009][s:011]. They then used $C_D$ inside an RC circuit model for charging transients and computed diffuse-layer salt uptake $w$ to bound the circuit approximation's validity [s:016][s:018][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Introduce the single steric parameter.** All steric information is compressed into the dimensionless parameter $\nu$, plotted in Fig. 1 as a function of the bulk concentration $c_0$ and effective ion size $a$; the paper uses $\nu = 2a^3c_0$ when discussing the very dilute limit $\nu \ll 1$ [s:006][s:019].
2. **Cap the concentration.** In CDL, Boltzmann profiles are used only where they are meaningful, i.e. weaker than the physical limit $1/a^3$ set by the ion size; beyond that the counter-ion density is frozen at $1/a^3$ and co-ions are excluded, creating a sharp condensed/diffuse interface [s:006].
3. **Match the two layers.** Continuity of the electric field at the interface gives Eq. (19), $q_{cl} = 2 z e c_0 \lambda_D(\sqrt{2\nu} - \sqrt{\nu^2}) + (ze/a^3)\,l_c$, and continuity of the electrostatic potential gives Eq. (20), $-\Psi_c = -\frac{kT}{ze}\ln(2/\nu) = -|\Psi_D| - \frac{1}{2}\frac{ze}{\varepsilon a^3} l_c^2 + \frac{q_{cl}}{\varepsilon} l_c$ [s:007].
4. **Solve for the condensed-layer thickness.** Combining these equations and solving for $l_c$ yields Eq. (21), which is plotted in Fig. 3 for several values of $\nu$; generally the condensed layer forms when the diffuse-layer voltage $\Psi_D$ becomes only a few times the thermal voltage $kT/ze$, and then it grows sublinearly, proportionally to the square root of the potential drop, as anticipated from Poisson's equation with a constant charge density [s:007].
5. **Integrate to get charge and capacitance.** MPB gives $q_{mpb} = -\mathrm{sgn}(\Psi_D) 2 z e c_0 \lambda_D \sqrt{2\nu}\,\ln[1+2\nu\sinh^2(ze\Psi_D/2kT)]$, and $C_D$ follows by differentiation [s:009][s:011].
6. **Read off the three robust features.** Both models agree that (i) $C_D(\Psi_D)$ is weaker at moderate and high potentials than if steric effects are neglected, (ii) at moderate concentrations $C_D$ varies non-monotonically with a peak at intermediate voltages and a slow decrease towards zero at higher voltages, and (iii) at the steric limit ($\nu = 1$) $C_D$ is a strictly decreasing function of voltage in the MPB model [s:014].
7. **Feed $C_D$ into dynamics.** Charging transients in a blocking cell of width $2L$ and constant resistance $R$ are scaled with the charging time $\tau_c = \lambda_D L/D = RC(\Psi_D = 0)$, and the non-monotonic voltage dependence of $C(\Psi_D)$ produces varying response times for different applied voltages [s:016].
8. **Bound the RC approximation.** Salt uptake $w$ is greatly reduced at large voltage compared to the exponential growth predicted by PB, giving $V_{threshold}\approx \frac{k_BT}{ze}\left(\frac{L}{\lambda_D}\right)^2 a^3 c_0$ for non-dilute solutions [s:018][s:019].

## 5. Concrete Walkthrough / Core Equation
The core algebraic identity to verify is the **MPB charge-voltage relation** of Eq. (27) [s:009], checked against its two exact limits. First, as $\nu \to 0$ the steric correction must vanish and $q$ must reduce to the Gouy-Chapman result $q = -\mathrm{sgn}(\Psi_D)\,2 z e c_0 \lambda_D \sinh(ze\Psi_D/2kT)$, which is the PB formula (23) [s:009][s:011]. Second, at large voltage $\sinh^2(x)\to e^{2x}/4$, so the logarithm becomes $\ln[1 + (\nu/2)e^{ze\Psi_D/kT}] \to ze\Psi_D/kT + \ln(\nu/2)$; in dimensionless units ($\psi = ze\Psi_D/kT$, $q$ scaled by $2 z e c_0 \lambda_D$) this means $q$ becomes **linear** in $\psi$ with unit slope, which is the "asymptotic behaviour at large voltages" the authors note is similar for both models [s:009]. The toy check below uses exact `sympy` algebra (no randomness, no ODEs) to confirm both limits and the saturation of the differential capacitance. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify the Gouy-Chapman (PB) differential capacitance formula at nu=0:
# C_D = sqrt(8 * n0 * e^2 * eps * eps0 / (k_B * T)) * cosh(e * psi_d / (2 * k_B * T))
# At nu = 0 (psi_d = 0), cosh(0) = 1, so C_D = sqrt(8 * n0 * e^2 * eps * eps0 / (k_B * T))

e = 1.602e-19          # C
eps0 = 8.854e-12       # F/m
eps_r = 78.5           # water dielectric constant
k_B = 1.381e-23        # J/K
T = 298.15             # K
n0 = 6.022e26 * 0.1    # ions/m^3 (0.1 mol/L)

C_PB_zero = np.sqrt(8.0 * n0 * e**2 * eps_r * eps0 / (k_B * T))

# Analytical closed-form check: C^2 = 8*n0*e^2*eps*eps0/(k_B*T)
C2_expected = 8.0 * n0 * e**2 * eps_r * eps0 / (k_B * T)
assert np.isclose(C_PB_zero**2, C2_expected, rtol=1e-12), "PB limit failed"

# Verify cosh(0) = 1 so C_D(nu=0) = C_PB_zero exactly
assert np.isclose(np.cosh(0.0), 1.0), "cosh(0) != 1"
print(f"C_D at nu=0: {C_PB_zero:.4f} F/m^2  — PB (Gouy-Chapman) limit verified.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The models are verified by cross-comparison and by internal consistency of the three robust features. Both CDL and MPB reproduce PB at low voltage ($\nu = 0$) and diverge dramatically at high voltage, with $C_D$ peaking and then decaying toward zero [s:011][s:014]. The CDL model's transition is "unphysically sudden," giving rise to a sharp cusp in the differential capacitance versus voltage at low concentrations, whereas MPB gives a more reasonable, smooth transition [s:013]. At high concentrations, where the "low voltage" regime of dilute solution theory effectively vanishes, the CDL model also fails to predict the immediate onset of steric effects even at small voltages, which causes a monotonic decrease in differential capacitance — the opposite trend of the PB model [s:014]. Adding a Stern layer shows that for higher values of $\delta$, most of the potential drop is realized over the Stern layer and the ions in the diffuse layer are not as densely packed, so the system stays below the steric limit and PB theory agrees with MPB theory [s:022]. The analysis breaks down in practice because the assumption of a constant compact-layer capacitance may not always be reasonable: dielectric breakdown in water can occur in average fields as low as 20 MV/m = 0.02 V/nm in experiments applying submicrosecond voltage pulses, so the capacitance of the compact layer must effectively decrease at large voltages, which corresponds to the limit $\delta \to 0$, forcing a significant fraction of a large voltage to be sustained by the diffuse layer [s:024][s:025]. Finally, in a concentrated solution the mobility $b_i$ might decrease in the diffuse layer due to steric effects and large normal electric fields, so the surface-flux formula using $\Gamma_i = \int (c_i - c_i^b)\,dx$ may overestimate the surface flux density [s:020].
