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
one_sentence_insight: Removing manganese from the Cantor alloy to form equiatomic CrCoNi triggers nano-twinning
  that sustains strain hardening, enabling 275 MPa·m^½ toughness at 77 K.
the_trick: Drop manganese from the five-component Cantor alloy to eliminate Mn-rich oxide inclusions that
  act as void-initiation sites during fracture. The resulting equiatomic ternary CrCoNi alloy deforms
  by nano-twinning at cryogenic temperatures, which provides a continuous strain-hardening reservoir (exponent
  n ≈ 0.4) that postpones necking and allows failure strains up to 90%.
counterfactual: Without the steady strain hardening supplied by nano-twinning, the alloy would undergo
  plastic instability (necking) at much lower strains, capping ductility and fracture toughness far below
  the observed values. Retaining manganese would reintroduce brittle oxide inclusions that nucleate microvoids,
  prematurely limiting the work of fracture.
enabling_conditions:
- Equiatomic CrCoNi composition forming a stable single-phase face-centred cubic solid solution
- Cryogenic temperature (77 K) low enough to activate deformation nano-twinning as a secondary mechanism
  alongside dislocation slip
- Removal of manganese to suppress Mn-rich and Cr-rich oxide inclusion formation
- Arc-melting, drop-casting, and cold-forging processing to produce equiaxed-grain sheets
problem_structure:
  objects: Equiatomic ternary alloy system (Cr, Co, Ni) crystallizing as a single-phase face-centred cubic
    solid solution, characterized by grain morphology, dislocation density, and nano-twin lamellae within
    the microstructure.
  unknown: The combination of fracture toughness (K_JIc), uniform elongation (failure strain), and strain-hardening
    exponent n as functions of temperature and deformation mechanism.
  constraints: Single-phase fcc crystal symmetry must be maintained; no brittle intermetallic or oxide
    secondary phases may form; J-field dominance validity requires specimen dimensions B and b₀ to exceed
    10·J_Q/σ₀ per ASTM E1820.
  objective: Maximize fracture toughness and failure strain simultaneously at cryogenic temperature (77
    K) by identifying a deformation mechanism that sustains strain hardening and delays plastic instability.
  regime: Cryogenic (77 K) to room-temperature regime for a polycrystalline fcc medium-entropy alloy with
    grain sizes spanning 5–50 μm, tested under monotonic and fracture-mechanics loading.
  invariants: The fcc single-phase crystal structure is conserved throughout deformation; the equiatomic
    stoichiometry of Cr, Co, and Ni remains fixed; the total configurational entropy of the ternary system
    is constant.
failed_attempts:
- approach: Maximizing configurational entropy by including five or more elements (e.g., the Cantor alloy
    CrMnFeCoNi) to stabilize single-phase solid solutions
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: High configurational entropy alone could not suppress intermetallic phase formation,
    and increasing the element count introduced additional elements like manganese that formed brittle
    Mn-rich oxide inclusions, which acted as void-initiation sites and limited ductility.
  span: s:004
- approach: Relying on element count as the primary design criterion for high-entropy alloy stability
    and performance
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The belief that more constituent elements necessarily improved properties conflated entropy-driven
    phase stability with actual mechanical performance, masking the fact that specific elemental drawbacks
    (such as inclusion formation from Mn) dominated the failure behaviour.
  span: s:006
operator_interface:
  requires:
  - A multi-component system where at least one constituent generates brittle secondary-phase inclusions
    acting as failure-initiation sites
  - A base crystal structure whose symmetry permits a secondary deformation mode (e.g., twinning) to activate
    at low temperatures
  - Sufficient compositional freedom to remove a harmful constituent without destabilizing the primary
    phase
  produces:
  - A single-phase system with suppressed void-nucleation sites and sustained strain-hardening capacity
    at low temperatures
  - A continuous hardening rate that delays diffuse necking instability to large strains
  conflicts_with:
  - Systems where the removed constituent is essential for primary-phase thermodynamic stability
  - Conditions where the secondary deformation mode (e.g., twinning) is suppressed by grain refinement
    or stacking-fault-energy changes
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: defect_site_elimination_with_hardening_activation
  abstract_form: 'Remove a component that generates localized failure-initiation defects while simultaneously
    activating a secondary deformation mode that provides continuous strain-hardening, thereby suppressing
    both brittle nucleation and ductile localization instabilities.

    '
  before_state: 'A multi-component system where one constituent forms brittle secondary-phase inclusions
    that serve as void-nucleation sites, and where the dominant deformation mode provides insufficient
    hardening to delay plastic instability (necking) at low temperatures.

    '
  obstacle: 'Brittle inclusions nucleate microvoids at low strain, capping ductility; simultaneously,
    the absence of sustained strain-hardening allows plastic localization (necking) once a critical strain
    is reached, creating a dual failure pathway (brittle fracture and ductile instability).

    '
  transformation: 'Eliminate the inclusion-forming constituent from the composition to remove void-nucleation
    sites, and tune the remaining composition so that a secondary deformation mode (e.g., deformation
    twinning) activates at low temperatures, providing a continuous source of strain-hardening (n ≈ 0.4)
    that postpones the onset of diffuse necking instability to very large strains.

    '
  invariant_exploited: 'The constitutive power-law hardening relation σ = κ ε^n with n > 0 ensures that
    the Considère criterion for necking (dσ/dε = σ) is satisfied only at large strains, so sustained hardening
    from an activated secondary mode shifts the instability point far beyond the strain at which void
    nucleation would otherwise occur.

    '
  cost_paid: 'The removed constituent may have contributed to primary-phase thermodynamic stability, requiring
    verification that the reduced system remains single-phase; the secondary deformation mode is temperature-activated
    and may not operate at all temperatures; grain-size non-uniformity in processing can lower yield strength
    relative to an idealized uniform fine-grained structure.

    '
  preconditions:
  - The harmful constituent's primary detrimental effect is inclusion/secondary-phase formation rather
    than essential contribution to matrix stability
  - The remaining composition supports a single-phase structure with a crystal symmetry that permits activation
    of a secondary deformation mode at the target temperature
  - The secondary deformation mode provides a measurable and sustained strain-hardening rate over a wide
    strain range
  failure_modes:
  - If the removed constituent is critical for single-phase stability, its elimination triggers formation
    of brittle intermetallic or ordered phases
  - If the secondary deformation mode is not activated (e.g., temperature too high, stacking-fault energy
    too high), the system reverts to slip-dominated deformation with insufficient hardening, and necking
    instability occurs at moderate strains
  - If inclusion elimination is incomplete (residual inclusions remain), void nucleation still occurs
    at reduced but finite strain, capping toughness below the theoretical maximum
sources:
- id: PMC-4740901
  title: Exceptional damage-tolerance of a medium-entropy alloy CrCoNi at cryogenic temperatures
  url: https://doi.org/10.1038/ncomms10602
solves:
- P-exceptional-damage-tolerance-of-a-medium-entropy-alloy-c
uses:
- continuous-hardening-instability-suppression
- defect-site-elimination
breaks_obstacle:
- brittle-inclusion-void-nucleation
- plastic-instability-necking-localization
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 8dabaf4a6a80
  domain_engineer:
    role: eng-06
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 54.63
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The equiatomic ternary CrCoNi medium-entropy alloy achieves fracture toughness of 275 MPa m$^{1/2}$ and failure strains up to 90% at 77 K because continuous strain hardening suppresses plastic instability via deformation nano-twinning [s:002]. [s:016]
- **The Trick:** Remove Manganese (Mn) from the five-component Cantor alloy to eliminate brittle oxide inclusions and trigger earlier onset of nano-twinning at cryogenic temperatures [s:012]. [s:015]
- **Counterfactual:** Without the steady strain hardening provided by nano-twinning, the alloy would succumb to plastic instability (necking) at lower strains, failing to achieve the observed damage tolerance [s:009]. [s:015]

## 1. What Was the Problem?
Historically, high-entropy alloys (HEAs) were believed to derive superior properties from high configurational entropy of five or more elements [s:004]. However, it remained unclear why specific combinations formed single-phase solid solutions while others formed brittle intermetallic phases [s:006]. The five-component Cantor alloy (CrMnFeCoNi) showed excellent cryogenic properties but contained Manganese, which increases the number of inclusions [s:005]. [s:012] The challenge was to identify if a simpler medium-entropy alloy could match or exceed these properties while avoiding specific elemental drawbacks like inclusion formation [s:007]. [s:018]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches relied on the belief that maximizing the number of constituent elements was necessary for stability [s:004]. It was found that high configurational entropy alone cannot suppress intermetallic phases, and increasing element count could lead to undesirable phases [s:006]. Furthermore, in the five-component HEA, the presence of Manganese led to the formation of Mn-rich oxide particles [s:012]. These particles acted as void-initiating sites during fracture, limiting the ductility and work of fracture compared to what was theoretically possible [s:012]. [s:013]

## 3. What Solution Worked
The solution was the CrCoNi medium-entropy alloy, an equiatomic ternary system (Cr, Co, Ni) [s:007]. This alloy crystallizes as a single-phase face-centred cubic (fcc) solid solution [s:002]. By removing Mn, the volume fraction of void-initiating inclusions was reduced [s:012]. The material was processed by arc-melting, drop-casting, and cold-forging to create sheets with equiaxed grains [s:008]. [s:019] This specific composition and processing resulted in a material where strength, ductility, and toughness are enhanced significantly at cryogenic temperatures (77 K) [s:002]. [s:017]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Phase Stability:** The equiatomic CrCoNi composition forms a stable single-phase fcc structure, confirmed by X-ray diffraction and EBSD [s:007]. [s:008]
2.  **Deformation Mechanism:** At room temperature, deformation is carried by dislocation slip [s:015]. At 77 K, the mechanism shifts to include pronounced deformation nano-twinning [s:002]. [s:016]
3.  **Strain Hardening:** The onset of nano-twinning provides a steady source of strain hardening (exponent $n \approx 0.4$) [s:009]. [s:016] This hardening postpones plastic instability (necking), allowing for failure strains up to 90% [s:002]. [s:009]
4.  **Fracture Resistance:** The combination of high strength and high ductility results in fracture toughness ($K_{JIc}$) values reaching 275 MPa m$^{1/2}$ at 77 K [s:002]. [s:034]
5.  **Inclusion Control:** The removal of Mn reduces Cr-rich and Mn-rich oxide inclusions, which are the sites for microvoid coalescence [s:012]. [s:034]

## 5. Concrete Walkthrough / Core Equation
We verify the strain-hardening exponent $n$ derived from the constitutive law $\sigma = \kappa \epsilon^n$ [s:022]. The paper reports a strain-hardening exponent of $n=0.4$ at 77 K [s:009]. We calculate the stress ratio for a strain increase from $\epsilon_1 = 0.1$ to $\epsilon_2 = 0.2$ using this exponent. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from [s:009] and [s:022]
n = 0.4
epsilon_1 = 0.1
epsilon_2 = 0.2

# Constitutive law: sigma = kappa * epsilon^n
# We verify the ratio of stresses which eliminates kappa
# sigma_2 / sigma_1 = (epsilon_2 / epsilon_1)^n

stress_ratio_calc = (epsilon_2 / epsilon_1)**n

# Analytical check: 2^0.4
# 2^0.4 is approx 1.3195
expected_ratio = 1.31950791

# Verify the calculation matches the theoretical value for n=0.4
assert abs(stress_ratio_calc - expected_ratio) < 1e-6, "Hardening exponent calculation mismatch"
print(f"Stress ratio for strain 0.1->0.2 with n=0.4: {stress_ratio_calc:.6f}")
``` [d:toy_check]

## 6. Verification & Where It Breaks
The properties were verified using compact-tension C(T) specimens tested according to ASTM standard E1820 [s:023]. Fracture toughness was determined using J-integral R-curve analysis [s:011]. Valid fracture toughness $J_{Ic}$ was confirmed when J-field dominance requirements ($B, b_0 > 10 J_Q / \sigma_0$) were met [s:028]. The alloy's performance exceeds all other medium- and high-entropy alloys reported to date [s:017]. However, the grain size in the tested material was non-uniform (5–50 $\mu$m), which may have slightly lowered the yield strength compared to a uniform fine-grained structure [s:008]. [s:013] [s:019]
