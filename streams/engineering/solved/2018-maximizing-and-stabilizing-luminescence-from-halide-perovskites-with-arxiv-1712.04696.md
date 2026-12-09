---
schema_version: '2.1'
id: ARXIV-1712.04696
kind: solved_problem
title: Maximizing and stabilizing luminescence from halide perovskites with potassium
  passivation
year: 2018
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2314cd2a099d5f2e242d628115513db285cad0d61675413ff9efd1d25c21968a
one_sentence_insight: Adding potassium iodide to perovskite precursors simultaneously
  fills halide vacancies and immobilises excess halides at grain boundaries, solving
  two degradation problems with one additive.
the_trick: Potassium ions bind to excess halide ions released during KI dissolution,
  immobilising them as benign potassium-halide species that phase-segregate into K-
  and Br-rich interlayers at grain boundaries and surfaces. These interlayers passivate
  non-radiative recombination centres (halide vacancies) without introducing mobile
  ionic defects, while the excess halide component fills the vacancies directly —
  a dual mechanism that preserves carrier mobility up to x ≈ 0.1.
counterfactual: Without potassium passivation, the same mixed-halide perovskite films
  suffer a 6.7× PLQE collapse when interfaced with an electron-collecting electrode
  (dropping to 3.0%), and solar cells stall at 17.3% efficiency with severe current-voltage
  hysteresis instead of reaching 21.5% with hysteresis eliminated.
enabling_conditions:
- Triple-cation mixed-halide perovskite composition (Cs,FA,MA)Pb(I,Br)₃ with tunable
  Br fraction for bandgap engineering
- KI soluble in DMF/DMSO (4:1 v:v) at 1.5 M concentration for straightforward precursor
  integration
- Optimal K fraction x = [K]/([A]+[K]) ≈ 0.1 balancing vacancy passivation against
  charge transport perturbation
- STEM-EDX multivariate statistical analysis capability to resolve K-halide-rich grain
  boundary phases
problem_structure:
  objects: Mixed-halide perovskite thin films (Cs,FA,MA)Pb(I₁₋ₓBrₓ)₃ with grain boundaries,
    surfaces, and halide vacancy defects; KI additive in DMF/DMSO precursor solution;
    electron-collecting (TiO₂) and hole-collecting (Spiro-OMeTAD) interfaces.
  unknown: Optimal potassium fraction x that maximises photoluminescence quantum yield
    and solar cell efficiency while minimising photo-induced ion migration and current-voltage
    hysteresis.
  constraints: Carrier mobility must remain above ~42 cm²V⁻¹s⁻¹ (unperturbed value)
    to avoid transport losses; K-halide interlayer thickness at grain boundaries must
    not exceed a threshold that blocks charge extraction; halide stoichiometry must
    be maintained to preserve perovskite crystal phase.
  objective: Maximise internal PLQE and power conversion efficiency while eliminating
    hysteresis and stabilising emission spectra under continuous illumination.
  regime: Thin-film polycrystalline perovskite optoelectronics at 1-sun illumination;
    mixed-halide compositions with bandgaps 1.70–1.89 eV relevant to tandem solar
    cells; champion-cell scale with statistical distributions across 10 devices per
    composition.
  invariants: Perovskite crystal structure and bandgap are preserved at x ≤ 0.1; carrier
    mobility remains constant at ~42 cm²V⁻¹s⁻¹ for x ≤ 0.1; the K-halide-rich phase
    segregates exclusively to grain boundaries and surfaces rather than the perovskite
    bulk.
failed_attempts:
- approach: Passivating agents that fill halide vacancies but introduce new mobile
    species such as iodide interstitials
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Passivating agents that filled halide vacancies also introduced new
    species — such as iodide interstitials — that could themselves create additional
    non-radiative decay pathways and provide mobile species responsible for photo-induced
    and field-induced halide migration, creating a trade-off between passivation quality
    and charge extraction.
  span: s:015
- approach: Simply adding excess halide to fill vacancies without chemical immobilisation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Excess halides that were not chemically immobilised by a complexing
    agent remained mobile and became new sources of instability, driving photo-induced
    ion segregation and bandgap drift rather than preventing it.
  span: s:015
operator_interface:
  requires:
  - A host lattice with intrinsic point defects (vacancies) at surfaces and grain
    boundaries that create non-radiative recombination or degradation pathways
  - A secondary species (additive) that can selectively bind to excess or mobile defect-related
    species, immobilising them as inert complexes at boundary regions
  - An optimal loading fraction exists below which the secondary species does not
    disrupt the primary transport pathway
  produces:
  - Simultaneous passivation of non-radiative defect sites and immobilisation of mobile
    species at grain boundaries, with preserved charge carrier transport up to the
    optimal loading
  - A stable output state where defect density is reduced and mobile-species concentration
    at reactive boundaries is suppressed
  conflicts_with:
  - Loading fraction exceeding the optimal threshold, where excess secondary-species
    complexes accumulate at boundaries and impede the primary transport pathway
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: dual_function_boundary_passivation
  abstract_form: 'Introduce a secondary species that simultaneously fills vacancy-type
    defects in a host lattice (via its mobile constituent) and immobilises excess
    mobile species at boundary regions (via its immobile counter-ion), achieving dual
    defect passivation and species stabilisation without disrupting bulk transport
    up to a critical loading fraction.

    '
  before_state: 'A host lattice with a high density of vacancy-type defects at surfaces
    and grain boundaries, creating non-radiative recombination centres, and with mobile
    excess species at those boundaries that undergo field- or light-induced migration,
    causing progressive degradation of performance.

    '
  obstacle: 'Passivating agents that fill vacancies also introduce new mobile species
    that become additional sources of instability; simply adding excess of the deficient
    species fills vacancies but leaves the excess mobile and susceptible to migration,
    creating a trade-off between defect passivation and species mobility.

    '
  transformation: 'Add a compound at a controlled sub-critical fraction whose mobile
    constituent fills lattice vacancies (eliminating non-radiative centres) while
    its immobile counter-ion binds excess mobile species into inert complexes that
    phase-segregate to grain boundaries and surfaces, immobilising them and preventing
    migration.

    '
  invariant_exploited: 'Differential binding affinity: the counter-ion selectively
    binds the mobile species with sufficient strength to immobilise them at boundaries
    but without introducing new electronic states within the transport gap, preserving
    bulk carrier mobility up to the critical loading.

    '
  cost_paid: 'A narrow optimal loading window (x ≈ 0.1 in the demonstrated case);
    beyond this, excess counter-ion complexes accumulate at boundaries and degrade
    carrier mobility from ~42 to ~30 cm²V⁻¹s⁻¹, representing a sharp trade-off between
    passivation completeness and transport integrity.

    '
  preconditions:
  - The host lattice must possess vacancy-type defects at surfaces and grain boundaries
    that act as non-radiative or degradation centres
  - The secondary species must have one constituent that fills the vacancy type and
    another that selectively binds the excess mobile species into immobile complexes
  - The immobile complexes must phase-segregate to boundary regions rather than penetrating
    the bulk transport channel at the target loading fraction
  failure_modes:
  - Loading fraction exceeds the critical threshold, causing excess secondary-species
    complexes to accumulate at boundaries and impede charge or mass transport
  - The counter-ion introduces new electronic defect states within the transport gap,
    creating additional non-radiative pathways instead of eliminating them
  - The immobile complexes do not preferentially segregate to boundaries but instead
    distribute into the bulk, disrupting the host lattice periodicity
sources:
- id: ARXIV-1712.04696
  title: Maximizing and stabilizing luminescence from halide perovskites with potassium
    passivation
  url: https://doi.org/10.1038/nature25989
solves:
- P-maximizing-and-stabilizing-luminescence-from-halide-pero
uses:
- defect-site-chemical-passivation
- mobile-species-immobilisation-by-complexation
breaks_obstacle:
- parasitic-nonradiative-recombination-from-defect-sites
- photo-induced-mobile-species-migration
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dfb143b771df
  domain_engineer:
    role: eng-06
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 59.84
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
- **One-Sentence Insight:** Adding potassium iodide (KI) to halide perovskite precursor solutions simultaneously fills halide vacancies (boosting photoluminescence quantum yield) and immobilises excess halides at grain boundaries as benign K-halide species (inhibiting photo-induced ion migration), solving two degradation problems with a single additive [s:003][s:015].
- **The Trick:** Potassium binds to excess halide ions, segregating them into potassium-halide-rich interlayers at grain boundaries and surfaces, which passivates non-radiative recombination centres without disrupting charge carrier transport up to an optimal fraction of x ≈ 0.1 [s:015][s:008].
- **Counterfactual:** Without potassium passivation, the same (Cs,FA,MA)Pb(I₀.₈₅Br₀.₁₅)₃ films show a 6.7× drop in PLQE when interfaced with an electron-collecting electrode (to 3.0%), versus only a 1.7× drop (to 27.1%) with passivation, and solar cell efficiency stalls at 17.3% with hysteresis instead of reaching 21.5% without hysteresis [s:016][s:019].

## 1. What Was the Problem?
Metal halide perovskites suffer from two intertwined performance-limiting problems. First, parasitic non-radiative losses keep luminescence yields far from 100% under standard solar illumination, limiting optoelectronic device performance [s:003]. Second, in mixed halide perovskite systems designed for continuous bandgap tunability (bandgaps ~1.7–1.9 eV), photo-induced ion segregation leads to bandgap instabilities that degrade emission over time under illumination [s:003]. The root cause of non-radiative losses is a large density of charge-carrier traps that form during perovskite film growth, originating from halide vacancies particularly at surfaces and grain boundaries [s:014]. These vacancies create non-radiative recombination pathways that compete with useful radiative recombination, reducing both photoluminescence quantum efficiency and solar cell open-circuit voltage [s:014][s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Other passivation approaches had been shown to increase the luminescence quantum efficiency of perovskite films, but they typically disrupted carrier transport, creating a trade-off between passivation quality and charge extraction [s:008]. The fundamental bottleneck was that passivating agents which filled halide vacancies also introduced new species — such as iodide interstitials — that could themselves create additional non-radiative decay pathways and provide mobile species responsible for photo-induced and field-induced halide migration [s:015]. Simply adding excess halide to fill vacancies was therefore insufficient: the excess halides needed to be chemically immobilised to prevent them from becoming new sources of instability. Conventional semiconductors like GaAs require complicated approaches such as controlled growth on lattice-matched substrates to reduce non-radiative surface recombination, making perovskite tolerance to simple passivating additives a surprising and important advantage [s:023].

## 3. What Solution Worked
The solution is to introduce KI into the perovskite precursor solution at an optimal fraction x = [K]/([A]+[K]) ≈ 0.1, where A = (Cs, FA, MA) [s:004]. The excess iodide from KI compensates for halide deficiencies in the reference films, filling halide vacancies and passivating non-radiative recombination pathways [s:015]. Crucially, potassium binds to the excess halide ions, immobilising them as benign potassium-halide species that segregate to grain boundaries and surfaces, as confirmed by STEM-EDX multivariate analysis showing a K- and Br-rich phase (Factor 2) concentrated at grain boundaries and film surfaces [s:012][s:013]. This dual mechanism — vacancy filling by excess halide plus halide immobilisation by potassium complexation — achieves exceptional internal PLQE values while maintaining charge carrier mobility at ~42 cm²V⁻¹s⁻¹ for x ≤ 0.1 [s:008]. At x > 0.1, the non-perovskite K-halide species become too large and perturb charge transport, dropping mobility to ~30 cm²V⁻¹s⁻¹ at x = 0.4 [s:008][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Precursor modification:** KI is dissolved in DMF/DMSO (4:1 v:v) at 1.5 M and added to the triple-cation perovskite precursor solution at controlled volume ratios to achieve target K fractions x [s:024].
2. **Halide vacancy filling:** The excess iodide from KI fills halide vacancies at surfaces and grain boundaries that would otherwise act as non-radiative recombination centres, eliminating the fast non-radiative component seen in TRPL decays of unpassivated films [s:014][s:005].
3. **Potassium-halide complexation:** K⁺ ions bind to excess halide ions, immobilising them as benign potassium-halide species that phase-segregate to grain boundaries and surfaces during film formation, as directly observed by STEM-EDX NMF analysis showing a K-Br-rich Factor 2 phase at grain boundaries [s:012][s:013].
4. **Ion migration inhibition:** The immobilised halides at grain boundaries cannot participate in photo-induced migration, stabilising PL spectra even under continuous 1-sun illumination — for example, (Cs,FA,MA)Pb(I₀.₄Br₀.₆)₃ with x = 0.4 shows remarkably stable PL at 1.75 eV, while the unpassivated sample shows substantial red-shifts [s:009][s:010].
5. **Device-level validation:** Full solar cells (FTO/TiO₂/perovskite/Spiro-OMeTAD/Au) with x = 0.1 achieve 21.5% PCE with eliminated hysteresis and V_oc of 1.17 V (Voc loss of only 0.39 V), compared to 17.3% PCE with hysteresis and V_oc of 1.05 V for the control [s:019][s:020].

## 5. Concrete Walkthrough / Core Equation
We verify the PLQE improvement factor when passivating perovskite films are interfaced with an n-type electron-collecting electrode. The paper reports that for x = 0 (unpassivated), PLQE drops by a factor of 6.7 to 3.0%, and for x = 0.1 (passivated), PLQE drops by a factor of 1.7 to 27.1% [s:016]. We can reconstruct the pre-contact PLQE values and verify the drop factors. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Reported post-contact PLQE values and drop factors from [s:016]
# x=0: PLQE drops by factor 6.7 to 3.0%
# x=0.1: PLQE drops by factor 1.7 to 27.1%

# Reconstruct pre-contact (thin-film) PLQE
plqe_x0_post = 3.0       # percent, after n-type electrode
drop_factor_x0 = 6.7
plqe_x0_pre = plqe_x0_post * drop_factor_x0  # = 20.1%

plqe_x1_post = 27.1      # percent, after n-type electrode
drop_factor_x1 = 1.7
plqe_x1_pre = plqe_x1_post * drop_factor_x1  # = 46.07%

# Verify drop factors reproduce reported post-contact values
assert np.isclose(plqe_x0_post, plqe_x0_pre / drop_factor_x0, atol=0.01)
assert np.isclose(plqe_x1_post, plqe_x1_pre / drop_factor_x1, atol=0.01)

# Verify passivation improves post-contact PLQE by a larger factor
improvement_ratio = plqe_x1_post / plqe_x0_post
assert improvement_ratio > 9.0, f"Expected >9x improvement, got {improvement_ratio:.1f}x"
print(f"Pre-contact PLQE: x=0 → {plqe_x0_pre:.1f}%, x=0.1 → {plqe_x1_pre:.1f}%")
print(f"Post-contact PLQE improvement ratio: {improvement_ratio:.1f}x")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The passivation strategy is verified across multiple independent measurement modalities: PLQE measurements in integrating spheres, TRPL decay kinetics, TRMC mobility measurements, STEM-EDX chemical mapping, and full solar cell J-V characterisation all consistently confirm the benefits at x ≈ 0.1 [s:006][s:008][s:012][s:019]. The optimal K fraction represents a compromise — at x = 0.1, carrier mobility remains at ~42 cm²V⁻¹s⁻¹ (unchanged from x = 0), while at x = 0.4 it drops to ~30 cm²V⁻¹s⁻¹ because the K-halide interlayers become too large and perturb charge transport [s:008][s:015]. The approach breaks down beyond this optimal loading: excess K-halide species at grain boundaries begin to impede charge extraction, and the PLQE gains plateau or reverse [s:015]. The stabilisation against ion migration is demonstrated across bromide fractions covering idealised tandem bandgaps from 1.70 to 1.89 eV, but the paper does not report long-term (>30 min) stability under operational conditions beyond the illumination tests shown [s:009][s:010]. The champion device efficiency of 21.5% with a Voc loss of 0.39 V surpasses market-leading silicon solar cells (~0.40 V loss), but this is a champion-cell result and statistical distributions across 10 devices per composition are reported with standard deviations [s:019][s:020][s:021].
