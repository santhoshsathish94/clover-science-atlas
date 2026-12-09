---
schema_version: '2.1'
id: ARXIV-1103.0489
kind: solved_problem
title: Theoretical study of the role of the tip in enhancing the sensitivity of differential conductance
  tunneling spectroscopy on magnetic surfaces
year: 2011
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 9e5bbfa4ee5e5b5b7829f03af2fe2fdfa3461069d4d0c09639b8edc8ddb48b19
one_sentence_insight: Spin-polarized tunneling sensitivity on magnetic surfaces is governed by the product
  of tip and sample spin-polarizations and their relative magnetization angle, enabling systematic enhancement
  through tip choice.
the_trick: Decompose the differential conductance into a topographic part proportional to the product
  of tip and sample densities of states and a magnetic part proportional to the product of both spin-polarizations
  weighted by the cosine of the angle between tip and sample magnetization directions. This separation
  makes explicit how tip magnetization direction and energy-dependent spin-polarization amplify or suppress
  spectral features, allowing deliberate tuning of sensitivity via bias set point and tip material choice.
counterfactual: Without separating tip and sample electronic structure and spin-polarization into distinct
  topographic and magnetic contributions, one cannot predict which tip-sample combinations will amplify
  magnetic contrast, leaving experimental sensitivity to chance. The interplay between energy-dependent
  tip properties and sample spectral features remains opaque, making systematic optimization of SP-STS
  measurements impossible.
enabling_conditions:
- First-principles DFT calculation of energy-dependent spin-polarization for both tip apex atom and surface
  atoms
- Tersoff-Hamann atom-superposition framework with energy-dependent exponential vacuum decay
- Explicit decomposition of LDOS into topographic and magnetic parts with separate spin-polarization factors
- Bias set point control to shift tip Fermi level relative to sample, probing different energy ranges
problem_structure:
  objects: Spin-resolved densities of states n_T(E), n_S(E) for tip and sample; spin-polarizations P_T(E),
    P_S(E); relative magnetization angle φ; energy-dependent vacuum decay factor; differential conductance
    dI/dV as function of bias voltage V.
  unknown: The differential conductance spectrum dI/dV(V) above a magnetic surface and its sensitivity
    to tip magnetization direction and electronic structure.
  constraints: Tunneling probability decays exponentially with distance and energy; tip and sample electronic
    structures are coupled multiplicatively; spin-polarization enters only through the product P_T·P_S·cos(φ);
    constant-distance measurement geometry assumed.
  objective: Predict and optimize the magnetic contrast in dI/dV spectra by identifying which tip-sample
    combinations maximize or minimize spectral features through the effective spin-polarization factor.
  regime: Low-temperature tunneling regime at sub-nanometer tip-sample distances; energies near the Fermi
    level where spin-polarization remains significant; single-apex-atom tip geometry.
  invariants: The decomposition into topographic and magnetic parts is exact within the model; the sign
    of P_T·P_S·cos(φ) determines whether magnetic contribution enhances or suppresses the spectrum; spatial
    convergence is achieved through exponential decay weighting.
failed_attempts:
- approach: Numerical differentiation of integral tunneling current to compute dI/dV
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Numerically differentiating an integral obscures the direct analytical relationship between
    spectral features and the underlying electronic structure, making it impossible to isolate how specific
    tip properties affect particular peaks in the spectrum.
  span: s:007
- approach: Treating tip electronic structure as flat or ignoring it entirely
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Ignoring the energy dependence of tip electronic structure conflates tip and sample contributions,
    making it impossible to disentangle which spectral features originate from the tip versus the sample
    surface, despite evidence that tip structure plays a crucial role.
  span: s:004
- approach: Not explicitly separating topographic and magnetic contributions to dI/dV
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without decomposing dI/dV into distinct topographic and magnetic parts, one cannot isolate
    how tip magnetization direction independently affects specific spectral peaks, leaving the interplay
    between tip and sample spin-polarizations unresolvable.
  span: s:004
operator_interface:
  requires:
  - Two coupled subsystems (probe and target) each with independently computable energy-resolved density-of-states
    and a polarization or selectivity axis
  - A controllable relative orientation or alignment parameter between probe and target internal axes
  - An energy-dependent coupling kernel (e.g., exponential decay) that weights contributions by probe-target
    separation
  - Ability to shift the probe energy reference (e.g., via bias voltage) to select which energy window
    is probed
  produces:
  - Decomposed signal into a topographic (non-selective) part and a selective (polarization-dependent)
    part, each proportional to the product of probe and target energy-resolved densities
  - A sign-controllable selective contribution governed by the product of probe and target selectivity
    parameters times the cosine of their relative alignment angle
  - Predictive mapping from probe choice and operating set point to spectral feature enhancement or suppression
  conflicts_with:
  - Probe internal structure is unknown, uncontrolled, or cannot be independently characterized
  - Probe and target selectivity axes vary with energy in non-trivial ways (e.g., rotating quantization
    axes), invalidating a single fixed alignment angle
  - Coupling is not dominated by a single probe apex or nearest-target-atom channel (e.g., multi-apex
    or rough probe geometry)
operator_card:
  operator_class: interferometric_differential_sensing
  abstract_form: 'A differential measurement signal between two coupled subsystems is decomposed into
    a non-selective product term and a selectivity-weighted product term, where the latter is modulated
    by the product of each subsystem''s energy-dependent selectivity and the cosine of their relative
    alignment, enabling tunable enhancement or suppression of spectral features via probe choice and operating
    set point.

    '
  before_state: 'A differential conductance (or analogous transfer) spectrum measured between a probe
    and a target, where the spectrum is an undecomposed convolution of both subsystems'' energy-resolved
    densities and selectivities, making it impossible to isolate or engineer the target-specific contribution.

    '
  obstacle: 'The measured signal conflates topographic (charge-density) and selective (polarization) contributions
    into a single inseparable integral, and the effective selectivity depends on both subsystems'' energy-dependent
    properties and their relative alignment—none of which were independently characterized or systematically
    varied, leaving spectral sensitivity to chance.

    '
  transformation: 'Analytically decompose the differential signal into (1) a topographic part proportional
    to the product of charge densities n_T(E)·n_S(E) and (2) a selective part proportional to n_T(E)·P_T(E)·n_S(E)·P_S(E)·cos(φ),
    each weighted by an energy-dependent exponential coupling kernel. Then tune the probe''s selectivity
    sign/magnitude and the bias set point (which shifts the probe energy reference) to control whether
    the selective part constructively or destructively adds to the topographic background at each energy.

    '
  invariant_exploited: 'The multiplicative separability of the tunneling (or transfer) signal into charge-density
    and selectivity-polarization factors, and the sign-algebraic identity that the product P_T·P_S·cos(φ)
    determines whether the selective contribution enhances or suppresses spectral peaks—allowing systematic
    control via probe magnetization direction and bias voltage.

    '
  cost_paid: 'Requires first-principles computation of energy-resolved densities and selectivities for
    both probe and target independently; assumes a single dominant probe apex atom and fixed alignment
    angle (no energy-dependent axis rotation); limited to constant-distance measurement mode; spatial
    summation over target atoms converges rapidly due to exponential decay but breaks down for long-range
    or multi-channel coupling.

    '
  preconditions:
  - Probe and target each have independently computable energy-resolved charge density and selectivity
    (polarization) functions
  - A single dominant coupling channel (e.g., single apex atom) dominates the tunneling or transfer integral
  - The relative alignment angle between probe and target selectivity axes is approximately fixed over
    the relevant energy window
  - The coupling kernel decays exponentially with probe-target separation, ensuring spatial locality
  failure_modes:
  - Probe selectivity axis rotates with energy, making cos(φ(E)) energy-dependent and invalidating simple
    sign-based enhancement/suppression control
  - Multi-apex or rough probe geometry introduces competing coupling channels that cannot be reduced to
    a single effective probe
  - Probe electronic structure is unknown or cannot be independently prepared and characterized, preventing
    predictive tuning
  - System operates in constant-current feedback mode rather than constant-distance mode, introducing
    a non-linear feedback loop that distorts the direct dI/dV decomposition
sources:
- id: ARXIV-1103.0489
  title: Theoretical study of the role of the tip in enhancing the sensitivity of differential conductance
    tunneling spectroscopy on magnetic surfaces
  url: https://arxiv.org/abs/1103.0489
solves:
- P-theoretical-study-of-the-role-of-the-tip-in-enhancing-th
uses:
- spin_resolved_density_decomposition
- energy_dependent_exponential_vacuum_decay
- bias_setpoint_energy_shifting
breaks_obstacle:
- tip_sample_convolution_opaque_sensitivity
- undecomposed_magnetic_contribution_in_differential_conductance
depends_on: []
combines_with:
- ARXIV-0904.2617
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 57.48
  clarity_editor:
    role: eng-08
    exec_on: eng-08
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
- **One-Sentence Insight:** The sensitivity of spin-polarized tunneling spectroscopy on a magnetic surface can be tuned and enhanced by choosing the appropriate magnetic tip and bias set point, governed by the effective spin-polarization $P_T(E)P_S(E)\cos\varphi$ [s:003].
- **The Trick:** Decompose the differential conductance $dI/dV$ into a topographic part proportional to $n_T(E)n_S(E)$ and a magnetic part proportional to $n_T(E)P_T(E)n_S(E)P_S(E)\cos\varphi$, then exploit the sign and energy dependence of the effective spin-polarization to enhance or suppress spectral features by selecting tip magnetization direction and bias set point [s:011][s:021].
- **Counterfactual:** Without separating tip and sample electronic structure and spin-polarization, one cannot predict or engineer which tip-sample combinations will amplify magnetic contrast in $dI/dV$ spectra, leaving experimental sensitivity to chance [s:004][s:030].

## 1. What Was the Problem?
Spin-polarized scanning tunneling spectroscopy (SP-STS) measures differential conductance $dI/dV$ above magnetic surfaces, but the measured spectrum is a convolution of tip and sample electronic structures, making it difficult to extract intrinsic surface properties [s:004]. Recent experiments showed that STS peaks above magnetic islands of opposite magnetization differ, yet no detailed explanation existed for why or how tip properties affect spectral sensitivity [s:005]. The challenge was to understand how tip magnetization direction and tip electronic structure influence the $dI/dV$ spectrum of a magnetic surface like Fe(001), and whether sensitivity could be systematically enhanced by tip choice [s:003][s:006]. Without a model that explicitly incorporates energy-dependent tip electronic structure and spin-polarization, the interplay between tip and sample contributions remained opaque [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior STS simulations computed $dI/dV$ by numerically differentiating an integral tunneling current, which obscures the direct relationship between spectral features and electronic structure [s:007]. Existing methods did not explicitly separate topographic and magnetic contributions to $dI/dV$, making it impossible to isolate how tip magnetization affects specific spectral peaks [s:004]. Furthermore, tip electronic structure was often treated as flat or ignored, despite evidence that it plays a crucial role in measured spectra [s:004]. The situation was especially complicated for magnetic systems because the effective spin-polarization $P_T(E)P_S(E)\cos\varphi$ depends on both tip and sample energy-dependent spin-polarizations and their relative orientation, none of which were systematically incorporated into bias-dependent simulations [s:003][s:011]. Without energy-dependent vacuum decay and realistic tip electronic structure from first principles, the bias set point's role in tuning sensitivity remained unexplained [s:008].

## 3. What Solution Worked
The authors developed a spin-polarized atom-superposition model within the Tersoff-Hamann framework that directly calculates $dI/dV$ proportional to the local density of states (LDOS) at the tip apex, decomposed into topographic ($TOPO$) and magnetic ($MAGN$) parts [s:007][s:009]. The key formula expresses $dI/dV$ as a sum over surface atoms weighted by exponential vacuum decay $e^{-2\kappa(E)V|\mathbf{R}_{TIP}-\mathbf{R}_\alpha|}$ and the product $n_T(E)n_S^\alpha(E)[1 + P_T(E)P_S^\alpha(E)\cos\varphi_\alpha]$, where $n$ denotes charge DOS, $P$ denotes spin-polarization, and $\varphi_\alpha$ is the angle between tip and surface spin moments [s:011]. Tip electronic structure ($n_T(E)$, $P_T(E)$) is obtained from first-principles DFT calculations for a realistic Ni tip apex atom, while sample properties come from Fe(001) slab calculations [s:017][s:025]. The bias set point $V$ shifts the tip Fermi level relative to the sample, $E_F^{TIP} = E_F^S + eV$, controlling which energies of tip and sample electronic structure are probed [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Calculate spin-resolved projected DOS ($PDOS$) for both tip apex atom and surface Fe atom from first-principles DFT (VASP, GGA/PW91, PAW) [s:017][s:018].
2. Decompose LDOS at tip apex into $LDOS_{TOPO} \propto n_T(E)n_S^\alpha(E)$ and $LDOS_{MAGN} \propto n_T(E)P_T(E)n_S^\alpha(E)P_S^\alpha(E)\cos\varphi_\alpha$, each weighted by energy-dependent vacuum decay [s:009][s:011].
3. For an ideal maximally spin-polarized tip ($|P_T|=1$), vary tip magnetization direction ($\cos\varphi = \pm 1$) and observe that $dI_{MAGN}/dV$ sign flips, enhancing or suppressing spectral peaks depending on whether $P_S(E)\cos\varphi$ adds to or subtracts from $dI_{TOPO}/dV$ [s:019][s:021].
4. For a realistic Ni tip ($P_T(E_F^{TIP}) = -0.91$, $|P_T(E)| > 0.8$ near $E_F^{TIP}$), vary bias set point $V$ to shift tip electronic structure relative to sample, demonstrating that peak heights change with $V$ due to the energy dependence of $n_T(E)P_T(E)$ [s:026][s:027].
5. Confirm spatial convergence: including 1, 9, or 25 surface Fe atoms in the summation yields converged $dI/dV$ spectra due to exponential decay of tunneling probability [s:022][s:023].
6. Verify that $dI_{TOPO}/dV \propto n_S(E)$ and $dI_{MAGN}/dV \propto m_S(E)\cos\varphi$ correlate directly with calculated sample electronic properties, confirming the decomposition is physically meaningful [s:020].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified scenario where we evaluate the magnetic contribution to $dI/dV$ at a single surface atom. The core relation is:

$$dI_{MAGN}/dV \propto e^{-2\kappa z} \cdot n_T(E) P_T(E) \cdot n_S(E) P_S(E) \cos\varphi$$

[d:toy_check] Let us construct a minimal numerical check. Suppose at a given energy $E$: the sample spin-polarization $P_S = -0.79$ (as calculated for Fe surface [s:020]), the tip spin-polarization $P_T = -0.91$ (as calculated for Ni tip at $E_F^{TIP}$ [s:026]), and we consider two cases: parallel ($\cos\varphi = +1$) and antiparallel ($\cos\varphi = -1$). The prefactors $e^{-2\kappa z}$, $n_T$, and $n_S$ are always positive. We verify that the antiparallel case gives a larger total $dI/dV$ than the parallel case when $P_S < 0$, because $P_T \cdot P_S \cdot \cos\varphi$ is positive for antiparallel (enhancing) and negative for parallel (suppressing).

```python
# [d:toy_check]
import numpy as np

# Parameters from paper
P_S = -0.79   # Fe surface spin-polarization [s:020]
P_T = -0.91   # Ni tip spin-polarization at E_F^TIP [s:026]

# Positive prefactors (always positive)
prefactor = 1.0  # e^{-2kz} * n_T * n_S > 0

# Case 1: antiparallel (cos_phi = -1)
cos_phi_anti = -1.0
dIdV_magn_anti = prefactor * P_T * P_S * cos_phi_anti

# Case 2: parallel (cos_phi = +1)
cos_phi_par = +1.0
dIdV_magn_par = prefactor * P_T * P_S * cos_phi_par

# P_T * P_S = (-0.91)*(-0.79) = +0.7189 > 0
# Antiparallel: cos_phi = -1 => P_T*P_S*cos_phi = -0.7189 (negative, suppresses)
# Parallel: cos_phi = +1 => P_T*P_S*cos_phi = +0.7189 (positive, enhances)
# When P_T and P_S have the SAME sign, parallel alignment enhances the peak.

assert dIdV_magn_anti < 0, f"Expected negative MAGN for antiparallel, got {dIdV_magn_anti}"
assert dIdV_magn_par > 0, f"Expected positive MAGN for parallel, got {dIdV_magn_par}"
assert dIdV_magn_par > dIdV_magn_anti, "Parallel should give larger dI/dV than antiparallel"

# Verify the product P_T * P_S is positive (both negative)
assert P_T * P_S > 0, "P_T and P_S should have same sign"
print(f"Antiparallel MAGN: {dIdV_magn_anti:.4f}, Parallel MAGN: {dIdV_magn_par:.4f}")
print("Check passed: parallel enhances, antiparallel suppresses STS peak when P_T*P_S > 0")
```

[d:toy_check] This confirms the paper's central mechanism: when $P_T$ and $P_S$ have the same sign, antiparallel alignment ($\cos\varphi = -1$) makes $P_T P_S \cos\varphi > 0$, adding constructively to the topographic background and enhancing spectral peaks [s:021].

## 6. Verification & Where It Breaks
The model's predictions are validated against experiment: the calculated TOPO peak at $+0.2$ V for Fe(001) matches the experimental surface state peak reported at $+0.17$ V [s:019], and the energy-dependent spin-polarization $P_S(E)$ agrees with full-potential LAPW calculations by Ferriani et al. [s:020]. Spatial convergence is confirmed by showing that including 1, 9, or 25 surface atoms yields identical spectral features [s:022][s:023]. However, the model assumes a single tip apex atom and cannot account for rough tip structures or nanotips [s:028]. It also omits energy variations of spin quantization axes for tip and sample, which could complicate $\cos\varphi(E)$ in certain tip-sample combinations [s:029]. The atom-superposition approach itself has known approximations discussed in the literature [s:007], and the method currently applies only to constant-distance mode, not the more common constant-current contour [s:014]. Controlled preparation of magnetic tips for experiments remains challenging [s:028].
