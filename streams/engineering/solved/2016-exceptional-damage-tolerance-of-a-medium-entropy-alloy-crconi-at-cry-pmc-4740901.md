---
schema_version: '2.1'
id: PMC-4740901
kind: solved_problem
title: Exceptional damage-tolerance of a medium-entropy alloy CrCoNi at cryogenic temperatures
year: 2016
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 785bfb97e836521f699ea3c7358f24d9910cb00d181042408639dbb275a404f2
one_sentence_insight: Removing manganese from a five-component high-entropy alloy to form ternary CrCoNi
  enables nano-twinning that boosts strength, ductility, and toughness simultaneously at cryogenic temperatures.
the_trick: Eliminating Mn and Fe from the five-component CrMnFeCoNi alloy removes Mn-rich oxide inclusions
  that act as void-initiation sites during fracture, dramatically reducing the number of crack-nucleation
  points. The simpler ternary composition also lowers the stacking-fault energy barrier enough that deformation
  nano-twinning activates at cryogenic temperatures, providing a sustained source of strain hardening
  (n ≈ 0.4) that delays necking and allows failure strains up to 90% even as strength rises above 1.3
  GPa.
counterfactual: Without progressive nano-twinning activation at low temperatures, the alloy would rely
  solely on dislocation slip and solid-solution hardening, causing plastic instability (necking) to set
  in much earlier and collapsing both ductility and fracture toughness. Reintroducing Mn would restore
  the dense oxide-inclusion population, re-opening void-nucleation pathways that cut work of fracture
  by roughly 30–50%.
enabling_conditions:
- Equiatomic ternary composition (CrCoNi) that crystallizes as a single-phase fcc solid solution confirmed
  by XRD, BSE, and EBSD
- Absence of Mn, which eliminates Mn-rich oxide inclusions that nucleate voids during fracture
- Cryogenic temperatures low enough to activate deformation nano-twinning alongside dislocation glide
  on {111} planes
- Arc-melting under argon with >99.9% pure elements to minimize residual oxide chemistry
- Annealing at 800 °C for 1 h to achieve fully recrystallized equiaxed grain microstructure
problem_structure:
  objects: Equiatomic multi-component alloy systems (CrMnFeCoNi five-component vs. CrCoNi three-component),
    their grain-scale microstructures (equiaxed fcc grains 5–50 μm), dislocation substructures, nano-twin
    lamellae, oxide inclusion populations, and compact-tension C(T) fracture specimens tested across 293–77
    K.
  unknown: The optimal elemental composition and resulting microstructure that simultaneously maximizes
    yield strength, uniform elongation (strain to failure), strain-hardening exponent n, and plane-strain
    fracture toughness K_JIc at cryogenic temperatures while maintaining a single-phase fcc solid solution.
  constraints: Single-phase fcc crystal structure must be preserved (no intermetallic precipitation).
    Configurational entropy alone does not guarantee single-phase solidification—equiatomic composition
    maximizes entropy but does not necessarily minimize total Gibbs free energy. Grain size non-uniformity
    (5–50 μm) from the processing route limits achievable yield strength. ASTM E1820 validity requires
    B, b₀ > 10 J_Q / σ₀ for J-field dominance and plane-strain conditions.
  objective: Maximize the simultaneous product of strength (σ_UTS), ductility (ε_f), and fracture toughness
    (K_JIc) at 77 K, subject to single-phase fcc stability and ductile (microvoid-coalescence) fracture
    mode.
  regime: Cryogenic-to-room-temperature regime (77–293 K) for face-centered-cubic polycrystalline metals;
    strain-hardening exponent n ≈ 0.4 places the material in a high-work-hardening regime well above typical
    austenitic steels (n ≈ 0.2–0.3).
  invariants: fcc crystal structure is maintained across all tested temperatures (293, 198, 77 K). Dislocation
    glide on {111} planes with ½⟨110⟩ Burgers vectors is the baseline deformation mechanism at all temperatures.
    Fracture mode remains fully ductile (dimpled microvoid coalescence) at all temperatures. Young's modulus
    varies only mildly (229–241 GPa) and Poisson's ratio is nearly constant (0.30–0.31) across the temperature
    range.
failed_attempts:
- approach: Five-component CrMnFeCoNi (Cantor) high-entropy alloy with Mn and Fe retained
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Manganese in the five-component alloy increases the number of Mn-rich oxide inclusions
    in the melt, which act as void-initiation sites during fracture and limit ductility and work of fracture;
    at cryogenic temperatures CrCoNi outperformed the five-component alloy by approximately 25% in K_JIc,
    27% in tensile ductility, and 31% in work of fracture.
  span: s:012
- approach: Relying solely on dislocation slip for strain hardening (no nano-twinning regime)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The five-component alloy deformed solely by dislocation slip at room temperature with
    no nano-twinning, providing insufficient strain-hardening rate to sustain large uniform elongation;
    without the additional hardening mechanism of nano-twinning, the strain-hardening exponent could not
    reach the n ≈ 0.4 needed to postpone necking to 90% strain.
  span: s:015
- approach: Equiatomic composition as a universal design rule for single-phase high-entropy alloys
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Equiatomic composition maximizes configurational entropy but does not necessarily minimize
    total Gibbs free energy, so many reported multi-element high-entropy alloys form brittle multi-phase
    microstructures rather than single-phase solid solutions, making it impossible to identify which elemental
    combinations actually yield the desired ductile fcc phase.
  span: s:006
operator_interface:
  requires:
  - A multi-component system where selective removal of one or more constituents eliminates a specific
    defect-nucleating species without destroying the single-phase host structure
  - A host lattice whose stacking-fault energy or deformation temperature window permits progressive activation
    of a secondary deformation mode at the operating condition
  - A constitutive regime where the strain-hardening exponent n remains sufficiently high to delay diffuse
    necking throughout the working strain range
  produces:
  - Simultaneous high strength and high ductility/toughness via sustained strain hardening from a progressively
    activating secondary deformation mechanism
  - A damage-tolerant material whose toughness increases with decreasing temperature rather than exhibiting
    a ductile-to-brittle transition
  conflicts_with:
  - Operating conditions or compositions that suppress the secondary deformation mode, reverting to single-mode
    slip and losing the strain-hardening reservoir
  - Compositions where reintroducing the eliminated constituent re-establishes defect-nucleating inclusions,
    collapsing ductility and fracture work
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: selective_decomposition_with_progressive_hardening
  abstract_form: 'Remove specific constituents from a multi-component system to eliminate a defect-nucleating
    species, then exploit a temperature-activated secondary energy-dissipation channel that provides sustained
    resistance to instability throughout the working regime.

    '
  before_state: 'A multi-component system containing a constituent that generates a high density of defect-nucleating
    inclusions, limiting ductility and damage tolerance; the system deforms via a single mechanism whose
    hardening capacity saturates, permitting premature instability.

    '
  obstacle: 'A specific constituent in the multi-component system acts as a nucleation site for defects
    that initiate failure, and the single available deformation channel cannot sustain hardening at the
    rate needed to postpone instability, creating a coupled strength-toughness trade-off that worsens
    under extreme conditions.

    '
  transformation: 'Selectively eliminate the defect-generating constituent(s) from the multi-component
    system, reducing to a simpler sub-system that has fewer defect-nucleation sites and admits a secondary
    deformation channel that activates progressively under the target operating condition, providing a
    continuously replenishing source of hardening that delays instability onset.

    '
  invariant_exploited: 'The Considere instability criterion states that diffuse necking is postponed as
    long as the strain-hardening rate d(sigma)/d(epsilon) exceeds the true stress sigma. A secondary deformation
    mode that activates progressively with increasing strain maintains d(sigma)/d(epsilon) at a high value,
    effectively raising the strain-hardening exponent n and pushing the instability point to larger strains.
    The elimination of the defect-generating constituent is orthogonal to this hardening mechanism, so
    the two improvements are independent and additive.

    '
  cost_paid: 'Reduction in configurational entropy from five to three principal components, which may
    limit the compositional design space and preclude properties that specifically require the eliminated
    constituents; the secondary deformation mode is condition-dependent and may not activate outside a
    specific operating window, reverting to single-mode behavior.

    '
  preconditions:
  - The eliminated constituent must be identifiable as the dominant source of defect nucleation
  - The reduced sub-system must still form a single-phase structure with no intermetallic precipitation
    upon simplification
  - A secondary deformation or dissipation channel must exist in the reduced system that activates progressively
    under the target condition and contributes to sustained hardening
  - The operating condition must be within the window where the secondary channel is active
  failure_modes:
  - Reintroduction of the eliminated constituent re-establishes defect nucleation, collapsing ductility
    and fracture work
  - Operating conditions outside the activation window of the secondary channel cause a return to single-mode
    deformation, premature instability, and loss of the toughness advantage
  - Processing routes that induce intermetallic phase formation in the reduced system destroy the single-phase
    host and its deformation mechanisms
  - The secondary channel saturates at very large strains, eventually permitting instability if the working
    regime exceeds the saturation strain
sources:
- id: PMC-4740901
  title: Exceptional damage-tolerance of a medium-entropy alloy CrCoNi at cryogenic temperatures
  url: https://doi.org/10.1038/ncomms10602
solves:
- P-exceptional-damage-tolerance-of-a-medium-entropy-alloy-c
uses:
- selective-component-elimination
- progressive-activation-of-secondary-deformation-mode
- sustained-strain-hardening-suppresses-instability
breaks_obstacle:
- strength-toughness-tradeoff
- premature-plastic-instability-necking
- inclusion-nucleated-void-initiation
depends_on: []
combines_with:
- PMC-5988827
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 59.12
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The equiatomic medium-entropy alloy CrCoNi achieves strength, ductility, and fracture toughness that improve simultaneously at cryogenic temperatures—reaching above 1.3 GPa strength, up to 90% failure strain, and $K_{JIc}$ values of 275 MPa m$^{1/2}$ at 77 K—because continuous steady strain hardening suppresses plastic instability through pronounced dislocation activity and deformation-induced nano-twinning [s:002].
- **The Trick:** Removing two elements (Mn, Fe) from the five-component CrMnFeCoNi high-entropy alloy to form a three-component medium-entropy alloy eliminates Mn-rich oxide inclusions that nucleate voids, reduces inclusion volume fraction, and earlier onset of deformation nano-twinning at low temperatures, which together provide a steady source of strain hardening that delays necking and adds a deformation mode beyond dislocation slip [s:012][s:015][s:016].
- **Counterfactual:** Without the progressive activation of nano-twinning at cryogenic temperatures, the alloy would lose its primary mechanism for sustaining strain-hardening exponents on the order of 0.4, and plastic instability (necking) would set in earlier, collapsing both ductility and fracture toughness despite solid-solution hardening alone [s:015][s:016].

## 1. What Was the Problem?
Structural materials must combine high strength with high damage tolerance (fracture toughness), but these properties are invariably in conflict—high strength is often associated with lower toughness and vice versa [s:015]. At cryogenic temperatures this trade-off becomes especially severe. The five-component Cantor alloy CrMnFeCoNi already showed remarkable cryogenic properties, with $K_{JIc}$ values well above 200 MPa m$^{1/2}$ between room temperature and 77 K, but its tensile ductility and work of fracture lagged behind what was achievable [s:005][s:013]. The broader question was whether high configurational entropy was essential for useful properties, or whether simpler multi-component systems could outperform five-element alloys [s:006][s:018]. Additionally, many reported multi-element high-entropy alloys form brittle multi-phase microstructures rather than single-phase solid solutions, because equiatomic composition maximizes configurational entropy but does not necessarily minimize total Gibbs free energy [s:006]. The problem was to identify a composition that maintains a single-phase fcc structure while delivering superior strength, ductility, and fracture toughness at cryogenic temperatures [s:007][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The five-component CrMnFeCoNi alloy contained Mn, which is known to increase the number of oxide inclusions in the melt [s:012]. These inclusions act as void-initiation sites during fracture, limiting ductility and work of fracture. At room temperature, the CrCoNi three-component alloy already showed tensile strengths, tensile ductility, and work of fracture higher by approximately 15%, 30%, and 50% respectively compared to the five-component alloy [s:013]. At cryogenic temperatures, $K_{JIc}$ fracture toughness, tensile ductility, and work of fracture were again markedly higher in CrCoNi, by approximately 25%, 27%, and 31% respectively [s:013]. The five-component alloy also did not exhibit deformation nano-twinning at room temperature, where deformation was solely carried by dislocation slip [s:015]. The earlier onset of nano-twinning in the three-component alloy was identified as key to its exceptional damage tolerance [s:015]. Furthermore, the non-uniform grain size (5–50 μm) in the processed CrCoNi sheets may have suppressed yield strength relative to what a uniform fine grain structure could achieve [s:013][s:008].

## 3. What Solution Worked
The solution was to use the equiatomic ternary CrCoNi medium-entropy alloy, which crystallizes as a single-phase fcc solid solution [s:002][s:007]. The alloy was produced by arc-melting high-purity elements (>99.9% pure) under argon, drop-casting into copper moulds, cold-forging and cross-rolling at room temperature to approximately 10 mm thickness, then annealing at 800 °C for 1 h in air to achieve a fully recrystallized equiaxed grain microstructure [s:008][s:019]. At 77 K, the alloy achieved yield strength $\sigma_y = 657$ MPa, ultimate tensile strength $\sigma_{UTS} = 1{,}311$ MPa, strain to failure $\varepsilon_f \sim 0.9$, and strain-hardening exponent $n$ of 0.4 [s:009]. Fracture toughness measured by J-integral analysis on compact-tension C(T) specimens reached $K_{JIc}$ values of 208, 265, and 273 MPa m$^{1/2}$ at 293, 198, and 77 K respectively [s:034]. The J-integral at crack initiation exceeded 200 kJ m$^{-2}$ at room temperature and 350 kJ m$^{-2}$ at 77 K, rising to almost 950 kJ m$^{-2}$ at full crack extension at 77 K [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Composition design:** Removing Mn and Fe from CrMnFeCoNi to form equiatomic CrCoNi eliminates Mn-rich oxide inclusions, reducing void-initiation sites and improving ductility and fracture work [s:012].
2. **Single-phase solid solution:** The ternary equiatomic composition crystallizes as a single-phase fcc structure, confirmed by XRD, BSE imaging, and EBSD, consistent with ternary phase diagrams indicating single-phase solid solution at elevated temperatures [s:007][s:008].
3. **Dislocation plasticity at all temperatures:** EBSD scans show grain misorientations within individual grains indicative of significant dislocation plasticity at 293 K, 198 K, and 77 K, with dislocation motion associated with glide of $\frac{1}{2}\langle110\rangle$ dislocations on {111} planes, a typical fcc deformation mechanism [s:014].
4. **Progressive nano-twinning at cryogenic temperatures:** At 77 K, pronounced deformation nano-twinning appears alongside dislocation cells, providing an additional deformation mode and a steady source of strain hardening [s:014][s:015][s:016].
5. **Strain hardening suppresses necking:** The high strain-hardening exponent $n \approx 0.4$ satisfies Considère's criterion—higher work-hardening ability promotes ductility by postponing plastic (geometric) instability—allowing failure strains up to 90% at 77 K [s:009][s:015].
6. **Fracture by microvoid coalescence with fewer inclusions:** Fracture surfaces show fully ductile dimpled fracture with Cr-rich (not Mn-rich) particles as void-initiation sites, and the volume fraction of void-initiating inclusions is lower than in the five-component alloy [s:012].
7. **Toughness increases with decreasing temperature:** Both $J$-integral values and $K_{JIc}$ increase from 293 K to 77 K despite higher strength, because the increasing role of nano-twinning progressively enhances damage tolerance [s:011][s:016][s:034].

## 5. Concrete Walkthrough / Core Equation
The strain-hardening exponent $n$ is extracted from the constitutive power law $\sigma = \kappa \varepsilon^n$, where $\sigma$ is true stress, $\varepsilon$ is true plastic strain, and $\kappa$ is a scaling constant [s:022]. Taking logarithms gives $\ln\sigma = \ln\kappa + n\ln\varepsilon$, so $n$ is the slope of $\ln\sigma$ versus $\ln\varepsilon$. We construct a toy example: suppose at two plastic strain levels the true stress is $\sigma_1 = 800$ MPa at $\varepsilon_1 = 0.10$ and $\sigma_2 = 1100$ MPa at $\varepsilon_2 = 0.30$. Then $n = \frac{\ln\sigma_2 - \ln\sigma_1}{\ln\varepsilon_2 - \ln\varepsilon_1}$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy true stress-strain data points (MPa, true plastic strain)
eps1, sigma1 = 0.10, 800.0   # [d:toy_check]
eps2, sigma2 = 0.30, 1100.0  # [d:toy_check]

# Compute strain-hardening exponent from power law sigma = kappa * eps^n
n = (np.log(sigma2) - np.log(sigma1)) / (np.log(eps2) - np.log(eps1))

# Verify: reconstruct sigma1 from sigma2 and n
kappa = sigma2 / eps2**n
sigma1_reconstructed = kappa * eps1**n

# Assert the identity holds (power law is self-consistent)
assert np.isclose(sigma1_reconstructed, sigma1, rtol=1e-12), \
    f"Power law check failed: {sigma1_reconstructed} != {sigma1}"
assert np.isclose(n, (np.log(1100) - np.log(800)) / (np.log(0.30) - np.log(0.10)), rtol=1e-12)
print(f"Strain-hardening exponent n = {n:.4f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The fracture toughness measurements were validated by meeting ASTM E1820 validity requirements for J-field dominance and plane-strain conditions, specifically $B, b_0 > 10\, J_Q / \sigma_0$, where $b_0$ is the initial ligament length [s:028]. Crack lengths were tracked by elastic unloading compliance during testing and verified post-test by optical measurements [s:024][s:025]. Young's moduli and Poisson's ratios at each temperature were determined independently by resonance ultrasound spectroscopy (E = 229, 235, 241 GPa and $\nu$ = 0.31, 0.30, 0.30 at 293, 198, 77 K respectively) [s:028]. The alloy's properties are sensitive to grain size: the non-uniform 5–50 μm grain structure from the processing route may have suppressed yield strength, and with a uniformly fine grain size the authors note it is "eminently feasible" that strength, ductility, and toughness may further improve [s:013][s:017]. The approach breaks down if the alloy is processed to form intermetallic phases—equiatomic composition does not guarantee single-phase solidification, and adding more elements can actually promote undesirable intermetallic formation [s:006]. The advantage over the five-component alloy also depends on the absence of Mn; reintroducing Mn would increase oxide inclusion density and reduce ductility and fracture work [s:012][s:013].
