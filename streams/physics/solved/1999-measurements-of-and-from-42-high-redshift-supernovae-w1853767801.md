---
schema_version: '2.1'
id: W1853767801
kind: solved_problem
title: Measurements of Ω and Λ from 42 High‐Redshift Supernovae
year: 1999
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d77936d227efdaf5fbe85fe54a2e985a74f86999aca7a19c47d6b3c1593a7af0
one_sentence_insight: Fitting 42 high-redshift and 18 low-redshift Type Ia supernovae
  jointly to the Friedmann equation revealed a matter density of 0.28, ruling out
  a flat empty-universe model.
the_trick: Standardize each supernova's peak brightness using the lightcurve width-luminosity
  relation (the stretch factor), then fit all 60 supernovae simultaneously across
  two widely separated redshift ranges so that the low-z sample calibrates the absolute
  magnitude and stretch slope while the high-z sample constrains the cosmological
  parameters. This wide lever arm in redshift breaks the degeneracy between matter
  density and dark energy that no single redshift range can resolve.
counterfactual: Without the width-luminosity standardization, the residual 0.17 mag
  intrinsic dispersion would have swamped the cosmological signal entirely. Without
  the joint low/high-z fitting strategy, the absolute magnitude and stretch slope
  would remain degenerate with the cosmological parameters, making it impossible to
  separate Ω_M from Ω_Λ.
enabling_conditions:
- Systematic discovery pipeline producing 42 Type Ia supernovae at redshifts 0.18–0.83,
  overcoming the prior bottleneck of only one SN Ia at z=0.31
- Lightcurve width-luminosity relation providing a standardizable candle with ~0.17
  mag residual dispersion after stretch correction
- Joint fitting of 18 low-z Calán/Tololo supernovae with 42 high-z SCP supernovae
  to marginalize nuisance parameters (absolute magnitude and stretch slope)
- Improved K-correction templates from low-z SN Ia spectra and IUE/HST data reducing
  systematic bandpass-matching errors
- Verified consistency of stretch and color-excess distributions between low-z and
  high-z samples, ruling out differential Malmquist bias and host-galaxy reddening
problem_structure:
  objects: Type Ia supernovae characterized by peak apparent magnitude, lightcurve
    stretch factor, redshift, and K-correction; the Friedmann-Robertson-Walker luminosity
    distance as a function of redshift parameterized by Ω_M and Ω_Λ.
  unknown: 'The matter density Ω_M and cosmological-constant density Ω_Λ (or equivalently
    the deceleration parameter and its deviation from unity), along with nuisance
    parameters: the absolute B-band magnitude M_B and the width-luminosity slope α.'
  constraints: Flat-universe assumption (Ω_M + Ω_Λ = 1) reduces the parameter space
    to one dimension; the width-luminosity relation must hold identically across redshift
    ranges; K-corrections and Galactic extinction must be accurately modeled; the
    two samples must share the same intrinsic SN Ia population.
  objective: Minimize χ² of the joint fit of standardized magnitudes to the FRW magnitude-redshift
    relation, marginalizing over M_B and α, to identify the confidence region in the
    (Ω_M, Ω_Λ) plane.
  regime: Intermediate-to-high redshift regime (0.18 ≤ z ≤ 0.83) where the expansion
    history departs measurably from linear Hubble flow; sample size of 60 supernovae
    is the minimum to overcome ~0.17 mag per-object scatter and resolve the Ω_M–Ω_Λ
    degeneracy.
  invariants: The width-luminosity slope α and absolute magnitude M_B are invariant
    across redshift (verified by stretch-distribution consistency); the restframe
    B-band luminosity of SN Ia is an intrinsic standard candle property; the FRW luminosity
    distance relation holds universally given the cosmological parameters.
failed_attempts:
- approach: Early deceleration-parameter measurements from very few high-redshift
    supernovae
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Only one SN Ia at z=0.31 had been followed to peak brightness after
    a multi-year effort, providing far too few data points to constrain the expansion
    history beyond a crude deceleration estimate.
  span: s:007
- approach: Seven-supernova sample at z~0.4 yielding a confidence region for flat
    Λ=0 cosmology
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The confidence region was suggestive but had error bars too large
    to distinguish between cosmological models, because seven supernovae cannot overcome
    photometric scatter and systematic uncertainties at the required precision.
  span: s:009
- approach: Single z=0.83 supernova added to low-z sample giving Ω_M = 0.2 ± 0.4
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A single high-redshift supernova produced an error bar of ±0.4 on
    Ω_M, consistent with zero and therefore unable to distinguish between an accelerating,
    decelerating, or coasting universe.
  span: s:009
- approach: Independent four-supernova analysis giving Ω_M = -0.1 ± 0.5
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Four supernovae yielded a negative central value with ±0.5 uncertainty,
    demonstrating that the sample was too small for the systematic-error subset analyses
    to have any statistical power to discriminate cosmological models.
  span: s:009
operator_interface:
  requires:
  - A population of individually noisy observations each linked to shared latent parameters
    through a known forward model
  - At least one nuisance parameter that can be calibrated from a subset of the data
    (low-noise or low-complexity regime)
  - A second subset spanning a regime where the target parameters produce measurably
    different predictions than the nuisance parameters alone
  - An empirical standardization relation (observable vs. a measurable shape or width
    statistic) that reduces per-item scatter below the inter-model signal
  produces:
  - Posterior constraints on target parameters with nuisance parameters analytically
    or numerically marginalized out
  - Degeneracy breaking between parameters that are individually degenerate over any
    single data subset
  - Quantified systematic-error budget from cross-regime consistency checks (color,
    stretch, extinction distributions)
  conflicts_with:
  - When the standardization relation slope differs systematically between calibration
    and target regimes, marginalization absorbs a bias instead of removing it
  - When the target-regime sample is too small for subset-based systematic-error checks
    to have statistical power
  - When the forward model itself is misspecified (wrong functional form), the joint
    fit converges to a biased optimum with artificially tight error bars
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Standardize heterogeneous noisy observations via an empirical calibration
    relation, then jointly fit a parametric forward model across two or more widely
    separated data regimes so that nuisance parameters are constrained by the regime
    where they dominate and target parameters are constrained by the regime where
    they produce distinct predictions, with nuisance parameters marginalized over
    the joint likelihood.

    '
  before_state: 'A population of noisy scalar observations, each linked to a small
    set of shared latent parameters through a known forward model, but where the latent
    parameters are mutually degenerate over any single data subset and per-item scatter
    is comparable to or larger than the inter-model signal.

    '
  obstacle: 'Two structural barriers compound: (1) intrinsic per-item dispersion is
    large relative to the inter-model prediction differences, so individual observations
    carry too little information; (2) the target parameters are degenerate with each
    other (and with nuisance parameters) when the data covers only a narrow range
    of the independent variable, making it impossible to separate their contributions
    from a single regime alone.

    '
  transformation: 'Step 1 — Standardize each observation by correcting it with an
    empirically calibrated relation between a measurable shape statistic and the observable,
    reducing per-item scatter. Step 2 — Fit the parametric forward model simultaneously
    to data from at least two widely separated regimes, treating nuisance parameters
    as free variables integrated over (marginalized), so that the regime where nuisance
    parameters dominate pins them down and the regime where target parameters produce
    distinct predictions breaks their mutual degeneracy. Step 3 — Verify systematic
    robustness by comparing distributional statistics (color, shape, extinction) across
    regimes to confirm no differential bias.

    '
  invariant_exploited: 'The forward model''s predictions for the target parameters
    vary measurably across the independent variable (e.g., redshift), while nuisance
    parameters enter as additive or multiplicative corrections that are approximately
    constant across regimes — this differential sensitivity is what allows the joint
    fit to orthogonalize nuisance from target parameters.

    '
  cost_paid: 'Requires a large, systematically discovered sample spanning a wide lever
    arm in the independent variable (orders of magnitude more observations than a
    single-regime study); requires an empirical calibration relation whose slope must
    be assumed regime-independent; requires numerical integration of the forward model
    over the parameter space for marginalization.

    '
  preconditions:
  - A known parametric forward model mapping latent parameters to observable predictions
    as a function of the independent variable
  - An empirical standardization relation (shape statistic vs. observable) that reduces
    per-item scatter below the inter-model signal, with a slope assumed constant across
    regimes
  - Data coverage in at least two widely separated regimes of the independent variable,
    with sufficient sample size in each for systematic-error subset analyses
  - Nuisance parameters that are approximately regime-independent (or whose regime
    dependence is independently constrained)
  failure_modes:
  - The standardization relation slope differs systematically between regimes, causing
    the joint fit to absorb a bias into the marginalized nuisance parameters rather
    than removing it
  - The target-regime sample is too small for cross-regime consistency checks (distributional
    comparisons) to detect systematic biases, leaving undetected errors
  - The forward model is misspecified (wrong functional form for the parameter-to-observable
    map), causing the joint fit to converge to a biased optimum with artificially
    tight error bars
  - The independent variable lever arm is too narrow, leaving the target parameters
    mutually degenerate even after nuisance marginalization
sources:
- id: W1853767801
  title: Measurements of Ω and Λ from 42 High‐Redshift Supernovae
  url: https://doi.org/10.1086/307221
solves:
- P-measurements-of-and-from-42-high-redshift-supernovae
uses:
- nuisance-parameter-marginalization
- standardization-via-empirical-calibration-relation
- joint-fit-across-separated-regimes
breaks_obstacle:
- parameter-degeneracy-from-narrow-coverage
- intrinsic-dispersion-swamping-signal
depends_on: []
combines_with:
- W2160234571
- PMC-4402510
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 50.6
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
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
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-10
    box: BoxC
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By jointly fitting 42 high-redshift and 18 low-redshift Type Ia supernova magnitudes to the Friedmann-Robertson-Walker magnitude-redshift relation, the Supernova Cosmology Project measured $\Omega_{\rm M}^{\rm flat} = 0.28^{+0.09}_{-0.08}$ and found the data strongly inconsistent with a $\Lambda = 0$ flat cosmology [s:006].
- **The Trick:** Standardize each SN Ia peak magnitude using the lightcurve width-luminosity relation, then fit the resulting Hubble diagram simultaneously across two widely separated redshift ranges so that low-$z$ data calibrates the absolute magnitude and width-luminosity slope while high-$z$ data constrains $\Omega_{\rm M}$ and $\Omega_\Lambda$ [s:021].
- **Counterfactual:** Without the width-luminosity standardization and the joint low/high-$z$ fitting strategy, the residual 0.17 mag intrinsic dispersion would have swamped the cosmological signal, making it impossible to separate $\Omega_{\rm M}$ from $\Omega_\Lambda$ [s:019][s:021].

## 1. What Was the Problem?
Cosmologists needed to determine the mass density $\Omega_{\rm M}$ and the cosmological-constant energy density $\Omega_\Lambda$ of the universe, which together dictate its expansion history and ultimate fate [s:006]. Type Ia supernovae had long been proposed as standard candles for this purpose, but measuring the deceleration parameter required supernovae at high redshift ($z \gtrsim 0.3$), where the expansion history imprints itself on apparent brightness [s:007]. The key challenge was that $\Omega_{\rm M}$ and $\Lambda$ contribute differently to the expansion rate at different redshifts, so a single redshift range cannot break their degeneracy — one needs supernovae spanning a wide lever arm in $z$ [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Attempts to measure the deceleration parameter were stymied for lack of high-redshift supernovae; even after a multi-year effort, only one SN Ia at $z = 0.31$ had been followed, discovered 18 days past peak brightness [s:007]. Early results from seven supernovae at $z \sim 0.4$ yielded a confidence region suggestive of a flat, $\Lambda = 0$ universe but with large uncertainty [s:009]. Adding a single $z = 0.83$ supernova gave $\Omega_{\rm M} = 0.2 \pm 0.4$ for $\Lambda = 0$, and independent work with four supernovae gave $\Omega_{\rm M} = -0.1 \pm 0.5$ — both consistent with zero but with error bars too large to distinguish cosmological models [s:009]. The bottleneck was simply sample size: too few high-$z$ supernovae to overcome photometric scatter and systematic uncertainties [s:028].

## 3. What Solution Worked
The Supernova Cosmology Project systematically discovered and followed 42 Type Ia supernovae at redshifts $0.18$–$0.83$ using the CTIO 4-meter telescope with a $2048^2$-pixel prime-focus CCD camera and the Big Throughput Camera, then obtained spectroscopic confirmation and redshifts with Keck I/II and ESO 3.6-m telescopes [s:011][s:012]. Each supernova's peak magnitude was standardized via the lightcurve width-luminosity relation, corrected for $K$-corrections using improved template spectra, and corrected for Galactic extinction [s:015][s:013][s:017]. These 42 high-$z$ supernovae were then fit jointly with 18 low-$z$ Calán/Tololo supernovae ($z \le 0.1$) to the FRW magnitude-redshift relation, treating the absolute magnitude $\mathcal{M}_B$ and width-luminosity slope $\alpha$ as nuisance parameters marginalized over [s:020][s:021]. This yielded $\Omega_{\rm M}^{\rm flat} = 0.28^{+0.09}_{-0.08}$ (statistical) $^{+0.05}_{-0.04}$ (systematics) for a flat universe, strongly inconsistent with $\Lambda = 0$ [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Systematic discovery pipeline:** Supernovae were discovered while still brightening using wide-field CCD imaging on the CTIO 4-m, then followed photometrically over peak and ~40–60 restframe days, with spectroscopic classification and host-galaxy redshifts from Keck and ESO telescopes [s:011][s:012].
2. **Standardization via width-luminosity relation:** Each SN Ia peak magnitude was corrected using $m_B^{\rm corr} = m_B + \Delta_{\rm corr}(s)$, where $s$ is the stretch factor that dilates a template lightcurve to match the observed one, accounting for cosmological time dilation by $(1+z)$ [s:015].
3. **$K$-correction with improved templates:** Cross-filter $K$-corrections were recalculated using an extensive database of low-$z$ SN Ia spectra from the Calán/Tololo survey plus IUE/HST spectra, reducing systematic errors in restframe bandpass matching [s:013][s:014].
4. **Galactic extinction correction:** Each supernova was corrected for Milky Way extinction $A_R$ using color excess $E(B-V)$ and a redshift-dependent total-to-selective extinction ratio $\mathcal{R}_R$ ranging from 2.56 at $z=0$ to 4.88 at $z=0.83$ [s:017].
5. **Joint fit to FRW relation:** The effective magnitude $m_B^{\rm effective} = m_R + \alpha(s-1) - K_{BR} - A_R$ was fit to $\mathcal{M}_B + 5\log\mathcal{D}_L(z;\Omega_{\rm M},\Omega_\Lambda)$ simultaneously for all 60 supernovae, with $\mathcal{M}_B$ and $\alpha$ as nuisance parameters integrated over [s:020][s:021].
6. **Systematic error control:** Host-galaxy reddening was checked by comparing restframe color excess distributions between low- and high-$z$ samples, finding $\langle E(B-V)\rangle_{\rm Hamuy} = 0.033 \pm 0.014$ mag and $\langle E(B-V)\rangle_{\rm SCP} = 0.035 \pm 0.022$ mag — statistically identical, confirming no differential reddening bias [s:032].
7. **Robustness checks:** Malmquist bias was shown to be absorbed by $\mathcal{M}_B$ and $\alpha$ if the same in both samples, and the stretch distributions of high- and low-$z$ samples were confirmed consistent ($\langle s\rangle_{\rm Hamuy} = 0.99 \pm 0.01$ vs. $\langle s\rangle_{\rm SCP} = 1.00 \pm 0.01$) [s:042][s:025].

## 5. Concrete Walkthrough / Core Equation
The core equation is the FRW magnitude-redshift relation: $m_B^{\rm effective} = \mathcal{M}_B + 5\log_{10}\mathcal{D}_L(z;\Omega_{\rm M},\Omega_\Lambda)$, where $\mathcal{D}_L = H_0 d_L$ is the Hubble-constant-free luminosity distance [s:020][s:021]. For a flat universe ($\Omega_{\rm M} + \Omega_\Lambda = 1$), the luminosity distance is:

$$d_L(z) = \frac{c}{H_0}(1+z)\int_0^z \frac{dz'}{\sqrt{\Omega_{\rm M}(1+z')^3 + \Omega_\Lambda}}$$

Let's verify with a toy example: for a flat universe with $\Omega_{\rm M} = 0.28$, $\Omega_\Lambda = 0.72$, $H_0 = 70$ km/s/Mpc, compute $\mathcal{D}_L$ at $z = 0.5$ and $z = 0.8$, then check that the distance modulus difference is consistent with the supernova being fainter at higher $z$ than a pure $\Lambda=0$ decelerating universe would predict. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

c = 299792.458  # km/s
H0 = 70.0       # km/s/Mpc
N = 100000      # integration steps

def dL_flat(z, Om, OL):
    """Hubble-constant-free luminosity distance D_L = H0 * d_L for flat universe."""
    zp = np.linspace(0, z, N)
    integrand = 1.0 / np.sqrt(Om * (1 + zp)**3 + OL)
    integral = np.trapezoid(integrand, zp)
    return (c / H0) * (1 + z) * integral

# Case 1: Omega_M = 0.28, Omega_Lambda = 0.72 (accelerating, flat)
dL_028_z05 = dL_flat(0.5, 0.28, 0.72)
dL_028_z08 = dL_flat(0.8, 0.28, 0.72)

# Case 2: Omega_M = 1.0, Omega_Lambda = 0.0 (decelerating, flat)
dL_100_z05 = dL_flat(0.5, 1.0, 0.0)
dL_100_z08 = dL_flat(0.8, 1.0, 0.0)

# Distance modulus difference between z=0.8 and z=0.5
dm_028 = 5 * np.log10(dL_028_z08 / dL_028_z05)
dm_100 = 5 * np.log10(dL_100_z08 / dL_100_z05)

# In the accelerating universe (Om=0.28, OL=0.72), the luminosity
# distance at high z is LARGER than in a decelerating universe (Om=1.0),
# so the distance modulus grows MORE steeply: dm_028 > dm_100.
# This means high-z SNe appear FAINTER (larger apparent magnitude)
# in the accelerating universe than in the decelerating one.
assert dm_028 > dm_100, (
    f"Accelerating universe should have larger distance modulus "
    f"step from z=0.5 to z=0.8 than decelerating: "
    f"got dm_028={dm_028:.4f}, dm_100={dm_100:.4f}"
)
print(f"Delta mu (Om=0.28, OL=0.72): {dm_028:.4f} mag")
print(f"Delta mu (Om=1.0,  OL=0.0):  {dm_100:.4f} mag")
print(f"Difference: {dm_028 - dm_100:.4f} mag")
print("Accelerating universe: high-z SNe are fainter (larger dm) than decelerating.")
```

[d:toy_check]

## 6. Verification & Where It Breaks
The analysis was verified through multiple independent checks: Fits A, B, and C (with progressively more aggressive outlier removal) gave consistent results, with $\Omega_{\rm M}^{\rm flat} = 0.26^{+0.09}_{-0.08}$ for Fit A [s:026]. The goodness-of-fit improved dramatically from $\chi^2_\nu = 1.76$ (Fit A) to $\chi^2_\nu = 1.16$ (Fit B), over 300 times more probable, confirming that outlier removal was justified [s:026]. Color-excess distributions for low- and high-$z$ samples were statistically identical, ruling out differential host-galaxy reddening as a systematic bias [s:032]. The stretch distributions of the two samples matched closely, confirming no Malmquist bias differential [s:042][s:025].

The approach would break down if: (1) the width-luminosity relation slope $\alpha$ differed systematically between low- and high-$z$ populations, which the stretch-distribution consistency check rules out [s:042]; (2) host-galaxy extinction were significantly different between the two redshift ranges, which the color-excess comparison rules out [s:032]; or (3) the sample were too small for systematic-error subset analyses to have statistical power — which is precisely why earlier 5–7 supernova samples could not distinguish cosmological models [s:009][s:028].
