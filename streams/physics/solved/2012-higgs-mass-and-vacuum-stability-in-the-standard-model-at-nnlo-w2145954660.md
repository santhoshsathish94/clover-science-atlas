---
schema_version: '2.1'
id: W2145954660
kind: solved_problem
title: Higgs mass and vacuum stability in the Standard Model at NNLO
year: 2012
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: a49b310f14838c6a7ec07720387b0ca78d9c4dd87f4a853405c866467a2a2abe
one_sentence_insight: The measured Higgs mass of 125–126 GeV falls below the NNLO-corrected
  absolute vacuum stability bound of 129.4 ± 1.8 GeV, meaning the Standard Model vacuum
  is metastable rather than truly stable.
the_trick: The dominant missing piece was the two-loop threshold correction Δλ(μ)
  at the weak scale, driven by QCD (y_t⁴ g_s²) and top-Yukawa (y_t⁶) interactions,
  which are large at low energies and had never been fully computed. By working in
  the gauge-less limit (setting electroweak gauge couplings to zero), the full two-loop
  SM calculation collapses to a manageable set of diagrams, with subleading terms
  recovered via asymptotic expansion in the large top mass.
counterfactual: Without these two-loop threshold corrections the stability bound on
  M_h would be systematically underestimated, potentially misidentifying the SM vacuum
  as absolutely stable when it is in fact only metastable. The near-coincidence between
  the measured Higgs mass and the stability boundary would remain unresolvable at
  the precision needed to draw a firm conclusion.
enabling_conditions:
- Top-quark Yukawa coupling y_t is large enough (~1) that y_t⁶ and y_t⁴ g_s² terms
  dominate all other two-loop contributions, making a hierarchy-based truncation reliable.
- The gauge-less limit (g = g' = 0) is an excellent approximation at leading two-loop
  order because electroweak gauge couplings are small compared to y_t and g_s at the
  weak scale.
- Three-loop renormalization-group equations for λ are already known, so the threshold-corrected
  λ(μ) can be evolved reliably up to the Planck scale.
- Precise experimental inputs for M_t (173.1 ± 0.7 GeV) and α_s(M_Z) (0.1184 ± 0.0007)
  are available to propagate uncertainties into the stability bound.
problem_structure:
  objects: The Higgs quartic coupling λ(μ) as a running renormalized parameter, the
    pole Higgs mass M_h, the top-quark mass M_t, the strong coupling α_s, the Fermi
    constant G_μ, and the effective potential V_eff(φ) whose curvature at the origin
    sets the vacuum structure.
  unknown: The precise numerical lower bound on M_h for absolute vacuum stability
    of the Standard Model up to the Planck scale, including all NNLO threshold corrections
    to λ.
  constraints: λ must remain positive from the weak scale to the Planck scale for
    absolute stability; the matching between the pole mass and the MS-bar coupling
    must be exact to two-loop order; tadpole cancellation and renormalization conditions
    must be simultaneously satisfied; the SM is assumed valid up to the Planck scale
    with no new physics.
  objective: Determine whether λ(μ) crosses zero at any scale between the electroweak
    and Planck scales, and if so, compute the minimum M_h that keeps λ > 0 everywhere.
  regime: Energy scales from the electroweak scale (~100 GeV) up to the Planck scale
    (~10¹⁹ GeV); perturbative regime where α_s, y_t, and λ all remain small enough
    for loop expansion to converge.
  invariants: The Fermi constant G_μ and the physical pole mass M_h are fixed observables;
    the relation λ = G_μ M_h² / √2 + Δλ(μ) must hold at every matching scale; the
    sign of λ at the Planck scale is the ultimate stability indicator.
failed_attempts:
- approach: Incomplete two-loop matching between the pole Higgs mass and the MS-bar
    quartic coupling λ(μ), with only partial QCD and top-Yukawa threshold corrections
    computed.
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The full SM two-loop computation is quite cumbersome due to the large
    number of diagrams and the need to handle both QCD and electroweak sectors simultaneously,
    leaving the dominant y_t⁶ and y_t⁴ g_s² threshold corrections uncomputed at the
    weak scale where these couplings are sizable.
  span: s:003
- approach: Prior NLO-level vacuum stability analysis using only one-loop threshold
    corrections to λ.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The two-loop threshold corrections Δλ(μ) are sizable at low energy
    because the top Yukawa and strong couplings are large there, so omitting them
    introduces a systematic underestimate of the stability bound that shifts the conclusion
    about vacuum stability.
  span: s:004
operator_interface:
  requires:
  - A coupling constant whose sign at a high reference scale determines qualitative
    system behavior (stability boundary)
  - A perturbative expansion in which a dominant sub-sector (large-coupling or large-mass
    channel) can be isolated from subdominant sectors
  - A known tree-level relation connecting an observable mass to the running coupling
    plus threshold corrections
  - A calculable RG evolution (beta function) to high scales from the matched low-scale
    coupling
  produces:
  - A scale-matched effective coupling at the low scale incorporating all dominant
    threshold corrections up to the computed loop order
  - A rigorous stability or metastability boundary in the observable-mass parameter
    space, with quantified theoretical and parametric uncertainty bands
  - A sign determination of the running coupling at the high reference scale, classifying
    the vacuum phase
  conflicts_with:
  - New physics at intermediate scales modifies the RG beta function, invalidating
    the extrapolated high-scale coupling sign
  - The perturbative hierarchy breaks down when subdominant contributions are comparable
    to leading ones (no clean separation of scales)
  - Non-perturbative effects dominate at the high scale, rendering the RG-evolved
    coupling unreliable
operator_card:
  operator_class: renormalization_or_coarse_graining
  abstract_form: 'Compute dominant higher-loop threshold corrections that bridge a
    bare tree-level coupling to a physical observable mass, then evolve the matched
    coupling via RG equations to a high reference scale to determine the sign of the
    coupling and hence the qualitative stability of the system.

    '
  before_state: 'A coupling constant defined at tree level from a physical observable
    mass, with unknown higher-order corrections; the sign of the coupling at a high
    reference scale (and thus the system''s stability phase) is undetermined because
    the tree-level relation between observable mass and running coupling is incomplete.

    '
  obstacle: 'The dominant higher-loop threshold corrections (proportional to the largest
    coupling or mass to the highest available power) are uncomputed, causing a systematic
    bias in the matched coupling that shifts the inferred stability boundary, potentially
    misclassifying a metastable phase as absolutely stable.

    '
  transformation: '(1) Identify the dominant perturbative sector by power-counting
    in the large mass/coupling ratio, isolating the leading contributions at each
    loop order. (2) Compute the leading threshold corrections in a simplified limit
    (e.g., gauge-less limit) where the full problem reduces to a tractable subset
    of diagrams. (3) Match the corrected coupling to the renormalized scheme at the
    low scale. (4) Evolve the matched coupling to the high reference scale via multi-loop
    RG equations. (5) Determine the stability boundary by solving the condition that
    the coupling and its beta function simultaneously vanish at the boundary scale.

    '
  invariant_exploited: 'The renormalization group invariance of physical observables:
    the pole mass is scale-independent, so all scale dependence in the running coupling
    must cancel against the threshold corrections, enabling a consistent matching
    between the low-scale effective theory and the high-scale evolution.

    '
  cost_paid: 'Computation of a large number of multi-loop Feynman diagrams (two-loop
    vacuum and self-energy topologies in the full theory, simplified by working in
    a restricted limit); residual theoretical uncertainty from uncomputed subleading
    terms estimated by varying the matching scale; perturbative convergence assumed
    but not guaranteed at the high scale where the coupling may become large.

    '
  preconditions:
  - A perturbative expansion parameter exists and is small enough at the low scale
    for the threshold correction to converge
  - A clear hierarchy of contributions exists (one sector dominates), enabling a simplified
    computation in a restricted limit
  - The RG beta function is known to sufficient loop order for reliable evolution
    to the high reference scale
  - The physical observable (pole mass) is well-defined and measurable with quantified
    uncertainty
  failure_modes:
  - New physics at intermediate scales modifies the RG evolution, invalidating the
    extrapolated high-scale coupling sign and stability conclusion
  - The perturbative hierarchy breaks down when subdominant contributions become comparable
    to leading ones, requiring a full (unreduced) computation
  - Non-perturbative effects dominate at the high reference scale, making the RG-evolved
    coupling unreliable for stability determination
  - The matching scale variation introduces a theoretical uncertainty that, when combined
    with parametric uncertainties, makes the stability boundary indeterminate at the
    precision of the observable mass
sources:
- id: W2145954660
  title: Higgs mass and vacuum stability in the Standard Model at NNLO
  url: https://doi.org/10.1007/jhep08(2012)098
solves:
- P-higgs-mass-and-vacuum-stability-in-the-standard-model-at
uses:
- renormalization-group-scale-matching
- perturbative-hierarchy-truncation
breaks_obstacle:
- incomplete-higher-order-threshold-corrections
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: fb8a9da80cd8
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 56.65
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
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
- **One-Sentence Insight:** The measured Higgs mass $M_h \approx 125\text{--}126$ GeV sits tantalizingly close to the absolute vacuum stability bound, but a complete NNLO calculation of threshold corrections to the Higgs quartic coupling $\lambda$ shifts the stability boundary to $M_h > 129.4 \pm 1.8$ GeV, excluding absolute stability at $2\sigma$ for the observed mass [s:004].
- **The Trick:** The dominant missing NNLO piece was the two-loop threshold correction $\Delta\lambda(\mu)$ at the weak scale due to QCD ($y_t^4 g_s^2$) and top Yukawa ($y_t^6$) interactions, which are sizable at low energy and were previously uncomputed [s:003].
- **Counterfactual:** Without these two-loop threshold corrections, the stability bound on $M_h$ would have been systematically underestimated, potentially misidentifying the SM vacuum as absolutely stable when it is in fact metastable [s:004].

## 1. What Was the Problem?
The Higgs mass measured by ATLAS and CMS at $M_h \approx 125\text{--}126$ GeV sits remarkably close to the minimum value ensuring absolute vacuum stability within the Standard Model, which implies a vanishing Higgs quartic coupling $\lambda$ around the Planck scale [s:002]. This near-coincidence demands a precise computation to determine whether the SM vacuum is truly stable, metastable, or unstable. The Higgs quartic coupling $\lambda$ runs from the electroweak scale up to the Planck scale via renormalization group equations, and its sign at high scales determines the vacuum structure [s:003]. A precise determination requires connecting $\lambda$ to the physical Higgs mass and Fermi coupling $G_\mu$ through the relation $\lambda(\mu) = G_\mu M_h^2 / \sqrt{2} + \Delta\lambda(\mu)$, where $\Delta\lambda(\mu)$ denotes threshold corrections beyond tree level [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The most important missing NNLO piece for the vacuum stability analysis was the two-loop threshold corrections to $\lambda$ at the weak scale due to QCD and top Yukawa interactions, because such couplings are sizable at low energy [s:003]. Prior to this work, the top Yukawa coupling ($y_t$) and Higgs anomalous dimension had been computed, but the full two-loop matching between the pole Higgs mass and the $\overline{\text{MS}}$ quartic coupling $\lambda(\mu)$ was incomplete [s:003]. The calculation of these terms is non-trivial because it requires evaluating two-loop vacuum diagrams (dominated by $y_t^6$ and $y_t^4 g_s^2$ contributions) and two-loop scalar self-energy corrections to the Higgs propagator [s:007]. The full SM computation is "quite cumbersome" due to the large number of diagrams and the need to handle both QCD and electroweak sectors simultaneously [s:011].

## 3. What Solution Worked
The authors computed the complete NNLO threshold correction $\Delta\lambda(\mu)$ by separating the problem into dominant leading terms ($y_t^6$ and $y_t^4 g_s^2$) and subleading contributions [s:007]. The leading two-loop QCD contribution is $\lambda^{(2)}_{\text{QCD,lead.}}(\mu) = G_\mu^2 M_t^4 / (4\pi)^4 \cdot 64 g_s^2(\mu)(-4 - 6L_T + 3L_T^2)$, and the leading Yukawa contribution is $\lambda^{(2)}_{\text{Yuk,lead.}}(\mu) = 8\sqrt{2} G_\mu^3 M_t^6 / (4\pi)^4 \cdot (30 + \pi^2 + 36L_T - 45L_T^2)$ [s:008]. The full calculation was simplified by working in the gauge-less limit of the SM where electroweak gauge couplings are set to zero, then adding back subleading terms [s:011]. The final result combines these threshold corrections with three-loop RG running to determine the stability bound: $M_h > 129.4 + 1.4(M_t - 173.1) - 0.5(\alpha_s - 0.1184) \pm 1.0_{\text{th}}$ GeV [s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the pole mass equation:** The physical Higgs mass satisfies $M_h^2 = -m^2 + 3\lambda v^2 + \Pi_{hh}(M_h^2)$, where $\Pi_{hh}$ is the Higgs self-energy function, split into potential and momentum-dependent parts [s:005].
2. **Extract $\lambda$ from physical observables:** The renormalized quartic coupling is set by $\lambda_r = G_\mu \sqrt{2} M_h^2$, with corrections $\delta\lambda$ computed from tadpole cancellation, self-energy, and $W$-boson self-energy conditions [s:010].
3. **Compute dominant two-loop diagrams:** Only QCD and top-Yukawa vacuum diagrams (figure 2) contribute at leading two-loop order, proportional to $y_t^6$ and $y_t^4 g_s^2$, dramatically simplifying the calculation [s:007].
4. **Apply gauge-less limit:** Setting $g = g' = 0$ reduces the full SM two-loop computation to a manageable form, with subleading terms computed via asymptotic expansion in the large top mass [s:011].
5. **Match to $\overline{\text{MS}}$ and run:** The threshold-corrected $\lambda(\mu)$ is evolved via three-loop RG equations up to the Planck scale, with inputs $\alpha_s(M_Z) = 0.1184 \pm 0.0007$ and $M_t = 173.1 \pm 0.7$ GeV [s:015].
6. **Determine stability boundary:** The condition $\lambda(\Lambda_0) = \beta_\lambda(\Lambda_0) = 0$ defines the minimum $M_h$ for absolute stability, yielding $M_h > 129.4 \pm 1.8$ GeV when all uncertainties are combined [s:004].

## 5. Concrete Walkthrough / Core Equation
Let's verify the leading two-loop QCD threshold correction formula from equation (2.23): $\lambda^{(2)}_{\text{QCD,lead.}} = G_\mu^2 M_t^4 / (4\pi)^4 \cdot 64 g_s^2(-4 - 6L_T + 3L_T^2)$ [d:toy_check]. We'll check that for specific values of $G_\mu$, $M_t$, $g_s$, and $L_T = \ln(\mu^2/M_t^2)$, the formula produces the expected numerical result.

```python
# [d:toy_check]
import numpy as np

# Fixed parameters from the paper
G_mu = 1.166e-5  # GeV^-2
M_t = 173.1      # GeV
g_s = 1.1645     # Strong coupling at M_t (from eq 3.11)
L_T = 0.0        # ln(mu^2/M_t^2) at mu = M_t

# Compute leading QCD two-loop correction
prefactor = G_mu**2 * M_t**4 / (4*np.pi)**4
loop_factor = 64 * g_s**2 * (-4 - 6*L_T + 3*L_T**2)
lambda_2_qcd = prefactor * loop_factor

# Verify the formula structure: at L_T = 0, we get -4 * 64 * g_s^2
assert np.isclose(loop_factor, -256 * g_s**2), "Formula structure check failed"
print(f"λ^(2)_QCD at μ = M_t: {lambda_2_qcd:.3e}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The NNLO calculation shifts the central stability bound from the NLO value, with the theoretical uncertainty estimated at $\pm 1.0$ GeV by varying the low-energy matching scale between $M_Z$ and $2M_t$ [s:016]. The dominant experimental uncertainties come from $M_t$ ($\pm 1.4$ GeV impact) and $\alpha_s$ ($\pm 0.5$ GeV impact), while theoretical uncertainties include scale variation in $\lambda$ ($\pm 0.7$ GeV), $O(\Lambda_{\text{QCD}})$ corrections to $M_t$ ($\pm 0.6$ GeV), and higher-order QCD/EW corrections ($\pm 0.3$ GeV) [s:017]. The calculation assumes the SM remains valid up to the Planck scale; new physics at intermediate scales would modify the RG evolution and could alter the stability conclusion [s:019]. The best-fit value $\lambda(M_{\text{Pl}}) = -0.0144$ is small and negative, suggesting the SM sits near but not exactly at the stability boundary, which could hint at new physics if $\lambda = 0$ at $M_{\text{Pl}}$ were imposed as a boundary condition [s:019].
