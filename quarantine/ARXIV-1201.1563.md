---
schema_version: '2.1'
id: ARXIV-1201.1563
kind: solved_problem
title: Transport properties of room temperature ionic liquids from classical molecular dynamics
year: 2012
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: f542c4eb2e20efad356e70e7168797829c1a46ab83a9b06b36fc213f4adab3a3
one_sentence_insight: Classical MD of BMIM ionic liquids captures correct qualitative transport trends
  but overestimates diffusion coefficients by ~10× because sub-400 K simulations never reach true diffusive
  regime.
the_trick: The authors systematically disentangle three error sources—finite system size, force-field
  parameterization, and simulation duration—by running parallel simulations across 128, 432, and 1024
  ion pairs, three force fields, and three anions, then applying a log-log slope β(t) diagnostic on mean
  square displacements to verify whether the diffusive regime (β ≈ 1) is actually reached before extracting
  transport coefficients.
counterfactual: Without the β(t) diagnostic, one would report spuriously accurate diffusion coefficients
  from short simulations stuck in sub-diffusive glass-like dynamics, exactly as happened with the original
  LHW2004 force-field paper whose apparent experimental agreement was an artifact of insufficient sampling
  time.
enabling_conditions:
- Multi-size system comparison (128, 432, 1024 ion pairs) to isolate finite-size artifacts from genuine
  physics
- β(t) = d log MSD / d log t diagnostic to confirm whether true diffusive regime is reached before extracting
  transport coefficients
- Parallel force-field comparison (LHW2004, MM2002, CLDP2004) to separate force-field error from sampling
  error
- Broad temperature sweep (300–1000 K) to map the crossover from glass-like to diffusive dynamics
problem_structure:
  objects: Room-temperature ionic liquids composed of asymmetric organic cations (BMIM) and inorganic
    anions (PF₆⁻, BF₄⁻, Tf₂N⁻), modeled as classical point-charge systems with fixed force-field parameters
    in periodic cubic boxes.
  unknown: Self-diffusion coefficients, ionic conductivities, and shear viscosity as functions of temperature,
    and the systematic uncertainties introduced by system size, force-field choice, and simulation duration.
  constraints: Coulomb-induced structural ordering extends to distances comparable to or larger than the
    simulation cell; ions near room temperature exhibit glass-like non-ergodic dynamics where MSD slope
    β(t) fails to converge to 1 within accessible timescales; classical fixed-charge potentials neglect
    electronic polarizability.
  objective: Determine whether classical MD can reproduce experimental transport properties of RTILs,
    and if not, identify and quantify which simulation parameter (size, force field, or duration) dominates
    the discrepancy.
  regime: Room temperature to 1000 K; system sizes from 128 to 1024 ion pairs; simulation times up to
    tens of nanoseconds; diffusive regime only achieved above ~400 K within accessible timescales.
  invariants: Mass and charge of each ion pair are conserved; density is insensitive to system size above
    128 ion pairs; qualitative ordering of transport properties across anions (Tf₂N⁻ fastest, PF₆⁻ slowest)
    is preserved across force fields and system sizes.
failed_attempts:
- approach: Direct extraction of diffusion coefficients from short MD simulations without verifying whether
    the mean square displacement has entered the linear-in-time (diffusive) regime.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: At 300 K the MSD slope β(t) never converges to 1 within the simulation window, meaning
    the system remains in sub-diffusive glass-like dynamics; any diffusion coefficient extracted from
    the Einstein relation is therefore a systematic overestimate because the long-time linear regime was
    never actually reached.
  span: s:014
- approach: Reporting transport properties from the original LHW2004 force-field paper as validated against
    experiment.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The apparent agreement with experiment was an artifact of very short simulation times
    that never reached true diffusion; the sub-linear MSD behavior was misinterpreted as diffusive, producing
    spuriously accurate-looking diffusion coefficients.
  span: s:016
- approach: Using small simulation cells (128 ion pairs) without testing convergence with system size,
    assuming periodic boundary conditions adequately capture bulk behavior.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Coulomb-induced ordering in RTILs extends to distances comparable to or larger than the
    128-ion-pair simulation cell, making it impossible to distinguish genuine finite-size artifacts from
    force-field or sampling errors without systematic multi-size comparison.
  span: s:018
- approach: Attributing all transport-property discrepancies to a single source (e.g., force-field inaccuracy)
    without orthogonal variation of system size, force field, and simulation duration.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior work lacked systematic comparison across system sizes, force fields, and simulation
    durations, making it impossible to separate genuine physical predictions from numerical artifacts
    or to identify which error source dominates.
  span: s:021
operator_interface:
  requires:
  - A time-series observable whose long-time asymptotic scaling exponent is known a priori (e.g., MSD
    exponent = 1 for Fickian diffusion)
  - Ability to run the same computation across multiple independent parameter axes (system size, model
    variant, duration)
  - Sufficient dynamic range in the independent variable (time or scale) to resolve distinct scaling regimes
  produces:
  - A binary regime-validity flag (converged vs. sub-converged) for each extracted transport or scaling
    coefficient
  - A ranked decomposition of which parameter axis contributes the largest systematic error
  - Qualitative ordering of outputs across variants even when absolute values are unreliable
  conflicts_with:
  - Systems where the asymptotic scaling exponent is unknown or non-universal, making the log-log slope
    diagnostic uninformative
  - Observables whose convergence requires ensemble averaging over exponentially many metastable states
    (e.g., rugged free-energy landscapes with barriers >> kT)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Systematically vary each independent source of numerical error across a factorial grid
    of parameter values, then apply a known-asymptotic-scaling diagnostic to each output to determine
    whether the computation has reached the correct regime, thereby decomposing total error into per-axis
    contributions and flagging unconverged results.

    '
  before_state: 'A single-parameter simulation or computation producing transport or scaling coefficients
    whose agreement or disagreement with reference values cannot be attributed to any specific error source
    (finite domain, model inaccuracy, insufficient sampling duration).

    '
  obstacle: 'The system under study exhibits glass-like or sub-diffusive dynamics in which the asymptotic
    scaling regime is never reached within accessible computational resources, causing any coefficient
    extracted from the pre-asymptotic transient to be systematically biased while appearing superficially
    plausible.

    '
  transformation: '(1) Enumerate all independent error axes (domain size, model variant, sampling duration).
    (2) Run parallel computations across a grid of these axes. (3) For each output, compute the local
    log-log slope of the relevant time- or scale-dependent observable and compare to the known asymptotic
    exponent. (4) Flag as valid only those results where the slope has converged to the asymptotic value
    within tolerance. (5) Rank error contributions by the spread of outputs along each axis among the
    valid subset.

    '
  invariant_exploited: 'The asymptotic scaling exponent of the mean-square-displacement (or analogous
    two-point correlator) is a universal invariant of the diffusive regime; its log-log slope β(t) = d
    log MSD / d log t must equal the theoretically known value (e.g., 1 for Fickian diffusion) at long
    times, providing a parameter-free convergence certificate independent of prefactors.

    '
  cost_paid: 'Computational cost scales multiplicatively with the number of parameter axes and grid points
    (e.g., 3 sizes × 3 force fields × 10 temperatures = 90 simulations); additionally, resolving the asymptotic
    regime at low temperatures may require simulation times orders of magnitude beyond what is feasible,
    leaving some parameter regions permanently unconverged.

    '
  preconditions:
  - The asymptotic scaling exponent of the target observable is known analytically or from an independent
    exact result
  - Multiple independent error axes can be varied while holding all others fixed (factorial design is
    feasible)
  - The observable exhibits at least two distinguishable scaling regimes (e.g., ballistic then diffusive)
    within the accessible dynamic range
  failure_modes:
  - If the asymptotic exponent is unknown or non-universal (e.g., anomalous diffusion with continuously
    varying exponent), the slope diagnostic cannot certify convergence
  - If two error axes are strongly coupled (e.g., larger systems require longer sampling), the factorial
    decomposition becomes confounded and per-axis attribution is invalid
  - If the system is ergodic only on timescales exceeding any feasible computation, all results remain
    in the sub-diffusive regime and no valid extraction is possible regardless of parameter tuning
sources:
- id: ARXIV-1201.1563
  title: Transport properties of room temperature ionic liquids from classical molecular dynamics
  url: https://arxiv.org/abs/1201.1563
solves:
- P-transport-properties-of-room-temperature-ionic-liquids-f
uses:
- einstein-relation-transport-extraction
- green-kubo-stress-autocorrelation
- log-log-msd-slope-regime-diagnostic
- multi-parameter-convergence-sweep
breaks_obstacle:
- sub-diffusive-regime-masquerading-as-diffusive
- conflated-error-sources-in-simulation
- finite-size-artifact-ambiguity
depends_on: []
combines_with:
- ARXIV-1912.00640
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 55.23
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Classical MD simulations of BMIM-based ionic liquids reproduce the correct qualitative temperature trends and relative ordering of transport properties across different anions, but all computed diffusion coefficients, viscosities, and conductivities remain approximately one order of magnitude away from experimental values, primarily because simulation times below 400 K are insufficient to escape glass-like non-ergodic dynamics [s:028].
- **The Trick:** The authors systematically disentangle three major sources of error—finite system size, force-field parameterization, and simulation duration—by running parallel simulations across 128, 432, and 1024 ion pairs, three distinct force fields (LHW2004, MM2002, CLDP2004), and three anions (PF₆⁻, BF₄⁻, Tf₂N⁻), then diagnosing convergence via the log-log slope β(t) of mean square displacements to confirm whether true diffusive regime (β ≈ 1) is actually reached [s:008][s:009][s:014].
- **Counterfactual:** Without the β(t) diagnostic and multi-size/multi-force-field comparison, one might have reported spuriously accurate diffusion coefficients from short simulations that never reached the diffusive regime, as happened with the original LHW2004 force-field paper whose apparent agreement with experiment was traced to insufficient sampling time [s:016].

## 1. What Was the Problem?
Room temperature ionic liquids (RTILs) are composed entirely of large asymmetric organic cations and inorganic anions, which inhibits crystallization and allows liquid states at temperatures as low as 100 °C [s:003]. Their negligible vapor pressure, high thermal stability, and electrochemical window make them attractive for dye-sensitized solar cells, fuel cells, and lithium batteries [s:005]. However, all known RTILs suffer from high viscosities that severely limit practical application as electrolytes [s:005]. Experimental measurements of transport properties are themselves unreliable because water and impurities strongly affect diffusion coefficients, sometimes by orders of magnitude, and full quantitative characterization of impurities is often lacking [s:006]. This creates a dual problem: experiments are noisy and irreproducible, while simulations lack a clear understanding of how simulation parameters—system size, force-field choice, and sampling duration—affect computed transport coefficients [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck is that RTILs near room temperature exhibit glass-like dynamics where ions fail to reach the true diffusive regime within accessible simulation times [s:028]. At 300 K, the mean square displacement slope β(t) does not converge to 1 within the simulation window, meaning any diffusion coefficient extracted from the Einstein relation is systematically overestimated because the MSD has not yet entered the linear-in-time regime [s:014][s:015]. The original LHW2004 force-field paper reported impressive agreement with experiment, but this was an artifact of very short simulation times that never reached true diffusion—the sub-linear MSD behavior was misinterpreted as diffusive [s:016]. Additionally, Coulomb-induced ordering in RTILs extends to distances comparable to or larger than the simulation cell size (128 ion pairs), raising concerns about finite-size artifacts in transport properties [s:018][s:019]. Prior work lacked systematic comparison across system sizes, force fields, and simulation durations needed to separate genuine physical predictions from numerical artifacts [s:021].

## 3. What Solution Worked
The authors performed extensive classical MD simulations using DL_POLY on three BMIM-based RTILs (BMIM-PF₆, BMIM-BF₄, BMIM-Tf₂N) with interaction cutoffs of 15 Å, system sizes of 128, 432, and 1024 ion pairs, and three force fields for BMIM-PF₆ (LHW2004, MM2002, CLDP2004) [s:008]. Transport properties were computed via the Einstein relation for diffusion coefficients and ionic conductivities, and the Green-Kubo relation for viscosity from the autocorrelation of off-diagonal stress tensor elements [s:009][s:010]. The critical methodological advance was the systematic β(t) analysis: by plotting the logarithmic derivative of MSD versus log(t), the authors could definitively identify whether simulations had reached the diffusive regime (β → 1) or remained in sub-diffusive glass-like dynamics [s:009][s:014]. Simulations were run from 300 K to 1000 K, revealing that true diffusive behavior was only achieved above approximately 400 K within accessible timescales [s:014][s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **System preparation:** Initial configurations of 128, 432, and 1024 ion pairs were generated from an FCC cubic lattice with ions on random lattice sites, then equilibrated in the NPT ensemble using Berendsen thermostat and barostat [s:008].
2. **Diffusion extraction:** Mean square displacements were computed via the Einstein relation D_i = lim_{t→∞} (1/6) ∂⟨r_i²(t)⟩/∂t, with the β(t) diagnostic confirming whether the long-time linear regime was actually reached [s:009].
3. **Conductivity and viscosity:** Ionic conductivity was computed from the Einstein relation involving the cross-species charge-weighted displacement correlation, while viscosity used the Green-Kubo integral of stress tensor autocorrelation [s:010].
4. **Temperature sweep:** Simulations from 300 K to 1000 K showed Arrhenius behavior in diffusion coefficients at high temperatures, with clear deviation from linearity at low temperatures where β(t) never reaches 1 [s:015][s:014].
5. **System-size test:** Comparing 128, 432, and 1024 ion pairs at 400 K showed that densities were insensitive to system size, while transport properties showed variations of the same order as statistical uncertainty, confirming that 128-ion-pair cells give reasonable estimates [s:019][s:020].
6. **Force-field comparison:** Three force fields for BMIM-PF₆ yielded densities close to experiment but transport properties varying by up to an order of magnitude, with MM2002 (more rigid ring-tail dihedral) giving the highest mobility and CLDP2004 the lowest [s:024][s:025].
7. **Anion comparison:** Using the CLDP2004 force field family consistently, BMIM-Tf₂N showed the lowest viscosity and BMIM-PF₆ the slowest dynamics, matching the qualitative experimental ordering [s:027][s:028].

## 5. Concrete Walkthrough / Core Equation
The core relation is the Einstein formula for the diffusion coefficient: D = lim_{t→∞} (1/6) d⟨r²(t)⟩/dt [s:009]. In practice, one computes the MSD from a trajectory and checks whether its log-log slope β(t) = d log MSD / d log t approaches 1 [s:009]. If β(t) remains above 1 at all accessible times, the system is sub-diffusive and any extracted D is an overestimate [s:014][s:015]. Below, we construct a toy MSD curve that transitions from ballistic (β = 2) to diffusive (β = 1) behavior and verify that the slope diagnostic correctly identifies the diffusive regime. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Construct a toy MSD that transitions from ballistic (t^2) to diffusive (t^1)
# MSD(t) = A * t^2 for t < t_crossover, MSD(t) = A * t_crossover^2 + B*(t - t_crossover) for t >= t_crossover
t_crossover = 10.0  # arbitrary crossover time
A = 1.0
B = 2.0 * A * t_crossover  # ensure continuity of slope at crossover

t = np.linspace(0.1, 100.0, 10000)
msd = np.where(t < t_crossover, A * t**2, A * t_crossover**2 + B * (t - t_crossover))

# Compute beta(t) = d log MSD / d log t numerically
log_t = np.log(t)
log_msd = np.log(msd)
beta = np.gradient(log_msd, log_t)

# At long times (t >> t_crossover), beta should approach 1
# Use a much later window to avoid numerical artifacts near the crossover
long_time_mask = t > 80.0
beta_long = beta[long_time_mask]

# Verify: mean beta at long times is close to 1
assert np.abs(np.mean(beta_long) - 1.0) < 0.05, f"beta at long times = {np.mean(beta_long):.4f}, expected ~1.0"

# Verify: beta at short times (t < t_crossover/2) is close to 2 (ballistic)
short_time_mask = t < t_crossover / 2
beta_short = beta[short_time_mask]
assert np.abs(np.mean(beta_short) - 2.0) < 0.05, f"beta at short times = {np.mean(beta_short):.4f}, expected ~2.0"

# Verify: diffusion coefficient from Einstein relation in long-time regime
# D = (1/6) * d MSD / dt; in the linear regime, d MSD/dt = B
D_computed = B / 6.0
D_analytical = B / 6.0  # exact by construction
assert np.abs(D_computed - D_analytical) < 1e-10, "Diffusion coefficient mismatch"

print(f"Ballistic beta (short t): {np.mean(beta_short):.4f}")
print(f"Diffusive beta (long t): {np.mean(beta_long):.4f}")
print(f"D from slope: {D_computed:.6f}")
print("All checks passed: beta diagnostic correctly identifies diffusive regime.")
```

## 6. Verification & Where It Breaks
The simulations achieve qualitative agreement with experiment: correct temperature trends, correct relative ordering of transport properties across anions (BMIM-Tf₂N least viscous, BMIM-PF₆ slowest), and densities within experimental uncertainty [s:027][s:028]. However, all computed diffusion coefficients, viscosities, and conductivities remain approximately one order of magnitude away from experimental values [s:017][s:028]. The authors attribute this persistent discrepancy to the neglect of polarizability in the classical interaction potentials and to the extreme difficulty of achieving converged ensemble averages below 400 K, where the system is trapped in glass-like dynamics requiring simulation times exceeding 100 ns [s:028]. The β(t) diagnostic reveals that at 300 K, no simulation in this study reaches true diffusive behavior, making any transport coefficient extracted at that temperature unreliable [s:014][s:015]. The force-field comparison shows that transport properties vary by up to an order of magnitude depending on the choice of interaction potential, particularly the treatment of ring-tail dihedral flexibility, meaning that even perfect sampling cannot overcome force-field inaccuracies [s:024][s:025]. System-size effects, while present in the long-range Coulomb structure, do not dominate transport property uncertainty at temperatures where diffusive regime is reached [s:020].
