---
schema_version: '2.1'
id: ARXIV-1904.09194
kind: solved_problem
title: 'Champagne Bubbles : Isolation and Characterization of amphiphilic macromolecules
  responsible for the stability of the collar at the Champagne / air interface'
year: 2019
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: a2e7613a753d10bb88c782bdc629c92e3625893a2aec535d9341308d38d947c5
one_sentence_insight: The stable collar at the Champagne/air interface is formed by
  an adsorption layer of amphiphilic macromolecules—primarily polysaccharidic with
  a minor protein fraction—isolable by ultra-filtration and confirmed by ellipsometry.
the_trick: Stirred frontal ultra-filtration through a 10⁴ MWCO membrane under CO₂
  pressure splits base wine into a macromolecule-poor ultra-filtrate and a macromolecule-rich
  ultra-concentrate, then a dia-filtration wash removes small-molecule contaminants
  like lactic and tartaric acids. Reconstituting the purified concentrate back into
  the filtrate at original concentration and measuring negative Brewster ellipticity
  over time proves that only the macromolecular fraction forms a progressive interfacial
  adsorption layer.
counterfactual: Without the dia-filtration purification step, low-molecular-weight
  organic acids remain in the concentrate and confound the ellipsometry signal, making
  it impossible to attribute interfacial activity specifically to macromolecules rather
  than small-molecule background. Bulk protein measurements alone cannot distinguish
  which macromolecular species actually adsorb at the interface versus those merely
  present in solution.
enabling_conditions:
- Stirred frontal ultra-filtration with 10⁴ MWCO regenerated cellulose membrane under
  100 kPa CO₂ pressure to cleanly separate macromolecular from low-MW fractions
- Dia-filtration purification (5×50 mL distilled water) to remove confounding organic
  acids from the ultra-concentrate
- Brewster-angle ellipsometry (412 nm, 53°5 incidence) as a sensitive, label-free
  probe of interfacial layer formation kinetics
- Reconstitution protocol mixing purified UC back into UF at original concentration
  to preserve native matrix while isolating macromolecular contribution
- Ion-exchange fractionation (DEAE-Trisacryl M) to resolve distinct proteic and polysaccharidic
  sub-fractions for compositional analysis
problem_structure:
  objects: Amphiphilic macromolecules in a complex aqueous ethanol matrix (polysaccharides,
    glycoproteins, organic acids) at a gas/liquid interface, characterized by molecular
    weight distribution, surface activity, and spectroscopic signatures (NMR, GLC,
    elementary analysis).
  unknown: The specific chemical identity and structural class of macromolecular species
    responsible for forming a coherent, stable adsorption layer at the Champagne/air
    interface.
  constraints: The interfacial layer must form progressively (kinetic adsorption,
    not instantaneous equilibrium); the measurement must distinguish macromolecular
    adsorption from bulk solute effects; low-MW contaminants must be removed without
    denaturing or displacing the active species; the native ethanol/CO₂ matrix must
    be preserved during reconstitution.
  objective: Identify and characterize the amphiphilic macromolecular fraction that
    forms a detectable, stable interfacial adsorption layer, separating it from non-active
    macromolecules and small-molecule background.
  regime: Complex multiphase food-system regime at a gas/liquid interface with moderate
    ethanol content, dissolved CO₂, and a broad molecular-weight distribution of macromolecules
    (5–90 kDa) coexisting with small organic acids (<1 kDa).
  invariants: Total macromolecule concentration is conserved through the ultra-filtration/reconstitution
    cycle; the polysaccharidic backbone (mannose, galactose, arabinose) and minor
    protein fraction are intrinsic to the interfacially active species; negative Brewster
    ellipticity is a robust signature of adsorption layer presence regardless of purification
    stage.
failed_attempts:
- approach: Mosalux foam-level measurement correlated with bulk protein concentration
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Bulk protein concentration measured by Mosalux showed no satisfactory
    correlation with foam stability because total protein content does not distinguish
    which specific macromolecular species are interfacially active versus merely present
    in solution.
  span: s:002
- approach: Ultra-filtration/ultra-concentrate comparison without purification or
    chemical identification
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Ultra-filtration studies demonstrated that macromolecule concentration
    was essential for foam stability but did not identify which specific macromolecules
    were interfacially active or whether low-molecular-weight contaminants interfered
    with measurements.
  span: s:002
operator_interface:
  requires:
  - A heterogeneous mixture containing both macromolecular and small-molecule solutes
    in a common solvent
  - A size-discriminating membrane with MWCO below the target macromolecule range
    but above contaminant MW
  - A surface-sensitive optical probe capable of detecting interfacial layer formation
    at a planar boundary
  produces:
  - A purified macromolecular fraction confirmed to form a coherent interfacial adsorption
    layer by sign-changing kinetic ellipsometric signal
  - Compositional identification (polymeric vs. small-molecule) of the interfacially
    active species via orthogonal spectroscopy
  conflicts_with:
  - When the active species is a small molecule below the membrane MWCO cutoff, size-based
    separation discards it and the reconstitution test yields a negative result
  - When interfacial activity depends on a reversible non-covalent complex that dissociates
    during dia-filtration wash steps, the purified fraction loses function
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a heterogeneous mixture by a size-selective filter into
    a concentrated and a depleted fraction, purify each by iterative wash-and-reconcentrate
    cycles, then recombine them to verify that only the concentrated fraction reproduces
    the original interfacial behavior, thereby isolating the causal sub-population
    responsible for the phenomenon.

    '
  before_state: 'A complex mixture in which multiple species of varying molecular
    size coexist in solution, and a macroscopic functional property (e.g., interfacial
    layer formation) is observed but cannot be attributed to any specific sub-population
    because bulk composition metrics correlate poorly with the property.

    '
  obstacle: 'Small-molecule contaminants co-migrate with or mask the macromolecular
    species during concentration, and bulk-average measurements (e.g., total protein
    content) fail to predict the interfacial property, so no direct attribution from
    bulk to function is possible.

    '
  transformation: '(1) Apply a size-selective partition to split the mixture into
    a macromolecule-enriched concentrate and a macromolecule-depleted filtrate. (2)
    Iteratively wash the concentrate to remove low-MW contaminants while retaining
    macromolecules. (3) Reconstitute the washed concentrate back into the depleted
    filtrate at original concentration. (4) Measure the target property on the reconstituted
    sample and on the depleted filtrate alone; the difference isolates the causal
    sub-population.

    '
  invariant_exploited: 'Size-exclusion selectivity: macromolecules are retained by
    the membrane while small molecules pass through, so the partition is invariant
    under changes in contaminant identity as long as contaminant MW is below the cutoff.
    The reconstitution step exploits additivity—if the property is restored, the retained
    fraction is both necessary and sufficient.

    '
  cost_paid: 'Approximately 37% of total macromolecular mass is lost during iterative
    wash purification; the procedure is destructive to native concentration and requires
    reconstitution to recover it; interfacial measurements remain sensitive to inhomogeneity
    in the adsorbed layer.

    '
  preconditions:
  - The functional property must be measurable on a reconstituted (concentrate + depleted
    filtrate) sample with sufficient signal-to-noise
  - A molecular-weight cutoff exists that cleanly separates the candidate active species
    from confounding small molecules
  - The active species must remain bound or associated through wash cycles (no dissociation-driven
    loss of function)
  failure_modes:
  - If the active species is a small molecule below the membrane cutoff, it is discarded
    in the filtrate and the reconstitution test falsely returns negative
  - If multiple species of similar size contribute synergistically, size-based partition
    cannot resolve which specific molecular identity is causal
  - If wash steps disrupt reversible non-covalent assemblies, the purified fraction
    loses interfacial activity and the reconstitution test underestimates the true
    active population
sources:
- id: ARXIV-1904.09194
  title: 'Champagne Bubbles : Isolation and Characterization of amphiphilic macromolecules
    responsible for the stability of the collar at the Champagne / air interface'
  url: https://arxiv.org/abs/1904.09194
solves:
- P-champagne-bubbles-isolation-and-characterization-of-amph
uses:
- size_exclusion_membrane_separation
- diafiltration_wash_purification
- reconstitution_closure_test
- brewster_angle_ellipsometric_detection
- ion_exchange_fractionation
breaks_obstacle:
- bulk_composition_correlation_failure
- low_mw_contaminant_interference
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 69.85
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The stable collar at the Champagne/air interface is formed by an adsorption layer of amphiphilic macromolecules—primarily polysaccharidic with a minor protein fraction—that can be isolated by ultra-filtration and confirmed by ellipsometry as a progressive interfacial film [s:002][s:009][s:013].
- **The Trick:** Use stirred frontal ultra-filtration with a 10⁴ MWCO membrane under CO₂ pressure to separate macromolecule-rich ultra-concentrate (UC) from macromolecule-poor ultra-filtrate (UF), then reconstitute UC into UF at original concentration to demonstrate that only the macromolecular fraction forms an interfacial adsorption layer detectable by negative Brewster ellipticity [s:003][s:009].
- **Counterfactual:** Without the purification step (dia-filtration), small molecules like lactic and tartaric acid contaminate the concentrate and obscure the true interfacial-active species; the raw UC1 still forms an adsorption layer but contains confounding low-MW solutes [s:008][s:009].

## 1. What Was the Problem?
Defects in the stability of the collar—the ring of fine bubbles crowning a glass of Champagne—are not well understood and account for a significant proportion of bottle returns [s:002]. The stability of bubbles is usually ascribed to the presence of an adsorption layer formed at the gas/liquid interface and its properties [s:002]. Early studies using the “Mosalux” measurement pointed to a link between protein concentration and foam level, but no satisfactory correlation between protein content and foam stability was established [s:002]. Later measurements with ultrafiltrates or ultra-concentrates demonstrated that macromolecule concentration was an essential parameter in foam stability, but the specific chemical nature of the responsible macromolecules remained unidentified [s:002]. The goal was to isolate and characterize the amphiphilic macromolecules responsible for interfacial layer formation so that foaming properties could be controlled more effectively [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work correlated bulk protein content with foam level via Mosalux measurements but failed to establish a satisfactory correlation between protein content and foam stability [s:002]. This suggests that bulk protein concentration alone is insufficient to predict interfacial behavior—what matters is not total protein but the presence of specific macromolecular species capable of forming a coherent adsorption layer at the air/liquid interface [s:002][s:009]. Ultra-filtration studies showed macromolecule concentration was essential, yet did not identify which macromolecules were interfacially active or whether low-molecular-weight contaminants (organic acids) interfered with measurements [s:002][s:008]. The bottleneck was the lack of a purification protocol that could separate interfacially active macromolecules from small-molecule background while preserving their native interfacial behavior for direct measurement [s:003][s:009].

## 3. What Solution Worked
The authors developed a two-step protocol: first, stirred frontal ultra-filtration on a 10⁴ MWCO regenerated cellulose membrane under 100 kPa CO₂ pressure to split champagne base wine into ultra-filtrate (UF, poor in macromolecules) and ultra-concentrate (UC, rich in macromolecules) [s:003]. Second, a dia-filtration purification step (5×50 mL distilled water) to remove low-MW contaminants like organic acids from UC, yielding purified UC2 [s:007][s:009]. Ellipsometry at Brewster conditions (412 nm, incidence angle 53°5) on reconstituted samples (UC1 and UC2 mixed back into UF at original concentration) showed kinetic decrease and negative ellipticity—indicative of progressive adsorption layer formation—while UF alone showed positive ellipticity near +0.001, indicating no adsorption layer [s:005][s:009]. NMR confirmed the macromolecular fraction was primarily polysaccharidic with a minor protein component, and GLC identified mannose, galactose, and arabinose as constituent sugars [s:009][s:010][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Champagne base wine was subjected to stirred frontal ultra-filtration through a 10⁴ MWCO membrane under 100 kPa CO₂ pressure, separating it into UF (macromolecule-poor) and UC (macromolecule-rich) fractions [s:003].
2. UC1 (raw) was freeze-dried from 7.5 mL ultra-concentrate, giving an initial concentration of 0.220 g/L; UC2 (purified via 5×50 mL dia-filtration) gave an initial concentration of 0.139 g/L [s:007].
3. ¹H NMR of UC1 showed polysaccharidic fraction plus organic acids (lactic, tartaric); UC2 showed polysaccharidic fraction (spectral zone 6–3 ppm) with minor protein fraction (spectral zone 2,1–0,5 ppm), confirming removal of low-MW acids [s:008][s:009].
4. Ellipsometry on reconstituted samples (UC1 or UC2 back in UF at original concentration) showed negative Brewster ellipticity decreasing over time—sign of adsorption layer formation—while UF alone had positive ellipticity close to +0.001 (no layer) [s:009].
5. Fractionation by DEAE-Trisacryl M ion-exchange chromatography separated three fractions: Fraction 1 (proteic, MW slightly lower than 10 kDa), Fraction 2 (polysaccharidic with minor protein, MW between 90 kDa and 9 kDa), and Fraction 6 (proteic with aromatic components, MW between 5 kDa and 6 kDa) [s:006][s:012].
6. Elementary analysis confirmed glycosyl/polysaccharidic structure: %C ≈ 43%, %H ≈ 6.7%, %N ≈ 5%, protein content ~30–35% by N×6.25 [s:010].

## 5. Concrete Walkthrough / Core Equation
Consider a toy system where the macromolecule concentration in champagne is $c_0 = 0.220$ g/L [s:007]. After ultra-filtration, macromolecules are recovered in UC (7.5 mL ultra-concentrate). The reconstitution step mixes UC back into UF at original concentration, restoring $c_0$ [s:003]. Ellipsometry measures Brewster ellipticity $\Delta\psi_B(t)$; for an adsorbing layer, $\Delta\psi_B$ decreases over time toward a negative plateau [s:009]. We model this as exponential relaxation: $\Delta\psi_B(t) = \Delta\psi_\infty + (\Delta\psi_0 - \Delta\psi_\infty)e^{-t/\tau}$, where $\Delta\psi_0 = +0.001$ (no layer initially, matching UF baseline) and $\Delta\psi_\infty < 0$ (adsorbed layer) [s:009]. For a toy check with $\tau = 100$ s, $\Delta\psi_0 = 0.001$, $\Delta\psi_\infty = -0.001$:

```python
# [d:toy_check]
import numpy as np

def ellipticity(t, psi0, psi_inf, tau):
    return psi_inf + (psi0 - psi_inf) * np.exp(-t / tau)

psi0 = 0.001      # initial: no adsorption layer, matches UF baseline [s:009]
psi_inf = -0.001  # final: adsorption layer formed (negative ellipticity) [s:009]
tau = 100.0       # characteristic adsorption time (toy value)

# At t=0, should equal psi0
assert np.isclose(ellipticity(0, psi0, psi_inf, tau), psi0)
# At t=inf, should approach psi_inf
assert np.isclose(ellipticity(1e6, psi0, psi_inf, tau), psi_inf)
# At t=tau, should be at midpoint
midpoint = psi_inf + (psi0 - psi_inf) * np.exp(-1)
assert np.isclose(ellipticity(tau, psi0, psi_inf, tau), midpoint)
# Verify sign change: crosses zero between t=0 and t=inf
assert ellipticity(0, psi0, psi_inf, tau) > 0
assert ellipticity(1e6, psi0, psi_inf, tau) < 0
```

## 6. Verification & Where It Breaks
The ellipsometry data directly confirmed adsorption layer formation for reconstituted UC1 and UC2 samples, with both fractions presenting the same behavior as whole champagne and the difference between them not significant [s:009]. However, fluctuations of the ellipticity signal showed that the interfacial layer is inhomogeneous [s:009]. The purification step reduced macromolecule yield from 0.220 g/L to 0.139 g/L, meaning approximately 37% of material was lost during dia-filtration [s:007]. The study confirmed polysaccharidic nature with minor protein fraction but did not fully resolve which specific polysaccharide-protein complexes are interfacially active [s:013][s:014]. Carbon NMR showed a signal at 170 ppm characteristic of carboxylic acid, suggesting uronic acids may be present but were not quantifiable by standard sugar analysis due to requiring harsher hydrolysis conditions or prior carboxyl reduction [s:011]. The fractionation yielded three distinct fractions but 90% of sample mass was in the first two fractions, limiting detailed characterization of minor components [s:012].
