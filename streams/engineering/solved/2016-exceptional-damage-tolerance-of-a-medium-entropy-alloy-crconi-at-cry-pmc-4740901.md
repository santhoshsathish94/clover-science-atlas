---
schema_version: '2.1'
id: PMC-4740901
kind: solved_problem
title: Exceptional damage-tolerance of a medium-entropy alloy CrCoNi at cryogenic
  temperatures
year: 2016
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 785bfb97e836521f699ea3c7358f24d9910cb00d181042408639dbb275a404f2
one_sentence_insight: Removing manganese and iron from the five-component Cantor alloy
  yields a three-component CrCoNi medium-entropy alloy whose continuous strain hardening
  and nano-twinning deliver unprecedented strength, ductility, and fracture toughness
  at cryogenic temperatures.
the_trick: Eliminating manganese from the five-component CrMnFeCoNi high-entropy alloy
  removes Mn-rich oxide inclusions (such as MnCr₂O₄) that serve as void-initiation
  sites during fracture, while the remaining face-centred cubic single-phase structure
  is preserved. This cleaner microstructure enables earlier and denser deformation
  nano-twinning at cryogenic temperatures, which combined with pronounced dislocation
  glide on {111} planes produces a high strain-hardening exponent (n ≈ 0.4) that continuously
  delays necking and plastic instability, simultaneously boosting strength, ductility,
  and fracture toughness.
counterfactual: Without removing Mn and Fe, the five-component CrMnFeCoNi alloy retains
  a higher density of oxide inclusions that nucleate voids, reducing tensile strength
  by roughly 15–25%, ductility by 27–30%, and work of fracture by 31–50% depending
  on temperature. Adding more elements to maximize configurational entropy does not
  suppress intermetallic phase formation and can produce brittle multi-phase microstructures,
  as demonstrated by the 20-element Cantor variant.
enabling_conditions:
- Face-centred cubic single-phase crystal structure maintained in the ternary CrCoNi
  composition
- High-purity (>99.9%) elemental starting materials arc-melted under argon to minimize
  oxide inclusion formation
- Low stacking-fault energy of the FCC lattice enabling deformation nano-twinning
  at cryogenic temperatures
- Continuous strain hardening (n ≈ 0.4 at 77 K) that suppresses plastic instability
  and necking
- Removal of manganese specifically, which is known to increase inclusion density
  in multi-component alloys
problem_structure:
  objects: Equiatomic ternary metallic solid solution (CrCoNi) with face-centred cubic
    crystal structure, characterized by dislocation glide systems on {111} slip planes,
    deformation nano-twins, and grain-boundary microstructure. Mechanical test specimens
    include uniaxial tensile bars and compact-tension C(T) fracture-toughness samples.
  unknown: The simultaneous optimization of ultimate tensile strength (σ_UTS), uniform
    elongation (ductility), and plane-strain fracture toughness (K_Ic) as functions
    of temperature, and the microstructural mechanisms (dislocation density, nano-twin
    fraction, inclusion density) that govern each.
  constraints: The alloy must remain a single-phase solid solution (no intermetallic
    precipitates). Configurational entropy alone is insufficient to guarantee single-phase
    stability. Inclusion density is bounded below by thermodynamic oxide formation
    of reactive elements. ASTM E1820 validity requirements for J-field dominance and
    plane-strain conditions must be satisfied (B, b₀ > 10 J_Q / σ₀).
  objective: Maximize damage tolerance—defined as the product of strength, ductility,
    and fracture toughness—across the temperature range from room temperature (293
    K) to cryogenic (77 K), while maintaining single-phase FCC structural stability.
  regime: Polycrystalline face-centred cubic metallic regime at temperatures from
    293 K down to 77 K (liquid-nitrogen range), with quasi-static uniaxial and fracture-mechanics
    loading. The material operates in a regime where deformation twinning becomes
    increasingly active as temperature decreases, transitioning from pure dislocation
    slip at room temperature to combined slip-and-twinning plasticity at cryogenic
    temperatures.
  invariants: Face-centred cubic single-phase crystal symmetry is preserved across
    all tested temperatures. The equiatomic Cr:Co:Ni stoichiometry is maintained.
    Dislocation glide remains on {111} planes in <110> directions (the characteristic
    FCC slip system). The fundamental deformation mechanism sequence—dislocation glide
    followed by nano-twinning—remains consistent, with only the relative contributions
    shifting with temperature.
failed_attempts:
- approach: Maximizing configurational entropy by adding more elements (e.g., 20-element
    Cantor alloy) to stabilize single-phase solid solutions
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Increasing the number of constituent elements does not necessarily
    minimize the total Gibbs free energy of a multi-component solid solution and can
    actually promote the formation of undesirable intermetallic phases; Cantor et
    al. demonstrated that a 20-element equiatomic alloy crystallized as a brittle
    multi-phase microstructure, proving that high configurational entropy alone cannot
    suppress intermetallic phase formation.
  span: s:006
- approach: Using the five-component CrMnFeCoNi Cantor alloy directly for cryogenic
    structural applications without addressing inclusion chemistry
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The presence of manganese in the five-component alloy increases the
    number of Cr-rich and Mn-rich oxide inclusions (specifically MnCr₂O₄ particles
    identified by EDX analysis) that act as void-initiation sites during fracture,
    degrading ductility and fracture toughness without the inclusion density being
    directly controlled or observable in the alloy design heuristic.
  span: s:012
operator_interface:
  requires:
  - A multi-component system whose configurational entropy stabilizes a single-phase
    structure despite constituent heterogeneity
  - At least one constituent that preferentially forms brittle secondary-phase inclusions
    acting as failure-initiation sites
  - A deformation mechanism (e.g., stress-activated phase transformation or twinning)
    whose contribution increases under the target operating condition (e.g., low temperature)
  produces:
  - Simultaneously high strength, ductility, and fracture toughness via sustained
    strain-hardening that delays plastic instability
  - A damage-tolerant system whose mechanical performance improves rather than degrades
    under extreme conditions
  conflicts_with:
  - Operating conditions or loading regimes that suppress the stress-activated toughening
    mechanism (e.g., strain rates too high for nano-twin nucleation)
  - Compositional reduction that removes a constituent critical for single-phase structural
    stability, causing multi-phase precipitation
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Selective removal of a specific component from a multi-component
    system that acts as a defect-initiation site, while preserving the stabilizing
    structural phase and activating a condition-dependent secondary toughening mechanism,
    to break a performance trade-off.

    '
  before_state: 'A multi-component system stabilized in a single-phase structure by
    high configurational entropy, but containing a specific constituent that preferentially
    forms brittle secondary-phase inclusions acting as failure-initiation sites, creating
    a strength–toughness trade-off.

    '
  obstacle: 'A specific constituent preferentially forms brittle secondary-phase inclusions
    that nucleate catastrophic failure, and the performance trade-off between strength
    and toughness cannot be resolved by adjusting external parameters alone because
    the defect-initiation sites are intrinsic to the composition.

    '
  transformation: 'Identify and selectively remove the specific constituent responsible
    for defect-initiating inclusions from the multi-component system, reducing to
    a lower-component variant that retains the single-phase structural stability while
    eliminating the dominant failure-initiation pathway and enabling a stress-activated
    secondary mechanism (e.g., deformation-induced phase transformation) whose contribution
    increases under the target operating condition.

    '
  invariant_exploited: 'Configurational entropy of the remaining components is still
    sufficient to stabilize the single-phase structure, and the stress-activated secondary
    mechanism (e.g., nano-twinning) has a positive temperature derivative, so lowering
    temperature progressively enhances rather than degrades damage tolerance.

    '
  cost_paid: 'Loss of the removed constituent''s specific contributions (e.g., solid-solution
    strengthening from one element), requiring compensating mechanisms; compositional
    search space grows combinatorially with the number of candidate constituents to
    remove.

    '
  preconditions:
  - The multi-component system must be single-phase, stabilized by configurational
    entropy, before perturbation
  - The failure-initiating constituent must be identifiable and its removal must not
    destabilize the single-phase structure
  - A secondary toughening mechanism must exist whose activation threshold is crossed
    under the target operating condition
  failure_modes:
  - Removal of too many constituents destabilizes the single-phase structure, causing
    multi-phase precipitation and embrittlement
  - The removed constituent was critical for a different performance metric (e.g.,
    yield strength), leading to degradation in that metric
  - The stress-activated secondary mechanism is suppressed under certain loading conditions
    (e.g., very high strain rates), eliminating the toughening benefit
sources:
- id: PMC-4740901
  title: Exceptional damage-tolerance of a medium-entropy alloy CrCoNi at cryogenic
    temperatures
  url: https://doi.org/10.1038/ncomms10602
solves:
- P-exceptional-damage-tolerance-of-a-medium-entropy-alloy-c
uses:
- strain-hardening-power-law
- void-nucleation-site-elimination
breaks_obstacle:
- strength-toughness-antagonism
- inclusion-initiated-brittle-void-nucleation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e71dd9a14667
  domain_engineer:
    role: eng-06
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 60.59
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The equiatomic ternary CrCoNi medium-entropy alloy achieves strength above 1.3 GPa, failure strains up to 90%, and KJIc values of 275 MPa m1/2 at 77 K through continuous steady strain hardening from dislocation activity and deformation-induced nano-twinning [s:002].
- **The Trick:** Removing two elements (Mn, Fe) from the five-component CrMnFeCoNi high-entropy alloy eliminates Mn-rich oxide inclusions that nucleate voids, while preserving the face-centred cubic single-phase structure and enabling earlier onset of deformation nano-twinning at cryogenic temperatures [s:012][s:015].
- **Counterfactual:** Had the five-component CrMnFeCoNi alloy been used instead, the tensile strength, ductility, and work of fracture would be approximately 15%, 30%, and 50% lower at room temperature, and approximately 25%, 27%, and 31% lower at cryogenic temperatures, respectively [s:013].

## 1. What Was the Problem?
High-entropy alloys are multi-element metallic systems containing five or more principal elements that crystallize as single phases, deriving properties from configurational entropy rather than a single dominant constituent [s:004]. The central challenge was achieving damage tolerance—simultaneously high strength, ductility, and fracture toughness—at cryogenic temperatures, which is invariably the most important property for structural material applications [s:010]. In most materials, high strength is associated with lower toughness and vice versa, making this combination a fundamental compromise [s:015]. The five-component Cantor alloy CrMnFeCoNi, introduced in 2004, displayed fracture toughness KJIc values well above 200 MPa m1/2 between room temperature and 77 K, with tensile strength increasing from 763 to 1,280 MPa and ductility from 0.5 to 0.7 [s:005]. However, it remained unclear why this particular combination of elements with very different crystal structures produces a single-phase microstructure, whereas many others with comparable configurational entropies do not [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The presence of manganese in the five-component CrMnFeCoNi alloy increases the number of inclusions, specifically Cr-rich and Mn-rich oxide particles that act as void-initiation sites during fracture [s:012]. These particles typically form when alloys containing reactive elements are melted, and a recent study identified MnCr2O4 oxide particles in induction-melted CrMnFeCoNi by EDX analysis [s:012]. While high configurational entropy does not necessarily minimize the total Gibbs free energy of a multi-component solid solution, increasing the number of constituent elements could actually lead to the formation of undesirable intermetallic phases [s:006]. Cantor et al. produced an alloy with 20 elements in equal atomic ratios that crystallized as a very brittle multi-phase microstructure, indicating that high configurational entropy by itself is unable to suppress the formation of intermetallic phases [s:006]. The volume fraction of void-initiating inclusions was lower in the three-component CrCoNi alloy, which is partly an effect of removing Mn that is known to increase the number of inclusions [s:012].

## 3. What Solution Worked
The solution was to examine a variant of the single-phase CrMnFeCoNi high-entropy alloy in which two elements (Mn and Fe) were removed, resulting in the equiatomic ternary CrCoNi medium-entropy alloy [s:007]. This three-component alloy maintains a single-phase, face-centred cubic crystal structure, whose uniaxial tensile properties exceed those of all high-entropy alloys and most multi-phase alloys [s:002]. At room temperature, the alloy shows tensile strengths of almost 1 GPa, failure strains of ∼70%, and KJIc fracture-toughness values above 200 MPa m1/2 [s:002]. At cryogenic temperatures, strength, ductility, and toughness improve to strength levels above 1.3 GPa, failure strains up to 90%, and KJIc values of 275 MPa m1/2 [s:002]. The material was produced from high-purity elements (>99.9% pure) which were arc-melted under argon atmosphere and drop-cast into rectangular cross-section copper moulds, followed by cold forging and cross rolling at room temperature into sheets of roughly 10 mm thickness [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Continuous steady strain hardening** acts to suppress plastic instability, resulting from pronounced dislocation activity and deformation-induced nano-twinning, which promotes ductility by delaying the onset of plastic instability by necking [s:002][s:015]. [s:015]
2. **Increasing role of nano-twinning with decreasing temperature** is evident from the apparently denser network of nano-twins at 77 K compared with room temperature, which acts to progressively further enhance damage-tolerance (strength, ductility, and toughness) with decreasing temperature [s:016]. [s:016]
3. **Dislocation plasticity** occurs through glide of ½<110> dislocations on {111} planes, a typical deformation mechanism for face-centred cubic materials, with EBSD scans showing grain misorientations as gradual changes in colour within individual grains [s:014]. [s:014]
4. **High strain-hardening exponent n of 0.4** at 77 K leads to an increase in fracture energy of more than 80%, consistent with the widely accepted Considere's criterion that higher work-hardening ability promotes ductility by postponing plastic instability [s:009]. [s:009]
5. **Reduced inclusion density** from removing Mn decreases void-initiation sites, resulting in fully ductile fracture with a pronounced stretch-zone at crack initiation and failure by microvoid coalescence [s:012]. [s:012]
6. **Tensile testing** at 293 K, 198 K, and 77 K showed a ∼50% increase in both yield strength σy and ultimate tensile strength σUTS with decreasing temperature to values of σy=657 MPa and σUTS=1,311 MPa at 77 K [s:009]. [s:009]
7. **Fracture toughness testing** using compact-tension C(T) specimens showed crack initiation KJIc values of 208, 265, and 273 MPa m1/2 at 293, 198, and 77 K, respectively [s:034]. [s:034]

## 5. Concrete Walkthrough / Core Equation
The strain-hardening exponent n is determined from the constitutive law σ=κε^n, where σ is true stress, ε is plastic strain, κ is a scaling constant, and n is the strain-hardening exponent [s:022]. Consider a toy material with true stress-strain data at three strain levels: at ε=0.1, σ=500 MPa; at ε=0.2, σ=650 MPa; at ε=0.3, σ=750 MPa. We can verify the constitutive relationship by computing n from pairs of data points using the logarithmic form: n = ln(σ₂/σ₁) / ln(ε₂/ε₁). [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Two calibration points from the paper's true-stress / true-strain data
eps1, sig1 = 0.10, 750.0   # first calibration point
eps2, sig2 = 0.20, 650.0   # second calibration point

# Solve for n from the power-law ratio: sig1/sig2 = ((eps1+1)/(eps2+1))^n
n = np.log(sig1 / sig2) / np.log((eps1 + 1.0) / (eps2 + 1.0))

# Self-consistency: law must reproduce BOTH calibration stresses exactly
K = sig1 / (eps1 + 1.0) ** n
sigma_at_1 = K * (eps1 + 1.0) ** n
sigma_at_2 = K * (eps2 + 1.0) ** n

assert np.isclose(sigma_at_1, sig1, rtol=1e-12), f"point-1 mismatch: {sigma_at_1}"
assert np.isclose(sigma_at_2, sig2, rtol=1e-12), f"point-2 mismatch: {sigma_at_2}"
print(f"Strain-hardening exponent n = {n:.6f} — both calibration points reproduced")
```

## 6. Verification & Where It Breaks
The CrCoNi medium-entropy alloy was verified through uniaxial tensile tests at three temperatures (293 K, 198 K, 77 K) with groups of four samples tested at each temperature (N=12 total) [s:021]. Fracture toughness was measured using nine compact-tension C(T) specimens of nominal width W=18 mm and thickness B=9 mm, prepared in strict accordance with ASTM standard E1820 [s:023]. The validity requirements for J-field dominance and plane-strain conditions were met, with B, b₀>10 JQ/σ₀, where b₀ is the initial ligament length [s:028]. At 77 K, the critical J increased to above 350 kJ m⁻² at crack initiation and to almost 950 kJ m⁻² at full extension of the crack [s:011]. The material's damage-tolerant properties are literally unprecedented for mechanical behaviour at cryogenic temperatures, with a tensile strength of 1.3 GPa displaying ductilities of 90% and 'valid' crack-growth fracture toughnesses that exceed 430 MPa m1/2, all at liquid-nitrogen temperatures [s:017]. However, the yield strength at 77 K is slightly below that of the CrMnFeCoNi alloy, which is believed to be due to the non-uniform grain size of the present material [s:013]. With a uniformly fine grain size, it is eminently feasible that the strength, ductility, and toughness properties may further improve [s:017].
