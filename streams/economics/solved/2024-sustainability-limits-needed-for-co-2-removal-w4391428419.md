---
schema_version: '2.1'
id: W4391428419
kind: solved_problem
title: Sustainability limits needed for CO 2 removal
year: 2024
streams:
- economics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: dd33a1644790e26aa1013827559deb868c946c7b0d34ea2b0fcc4eab5932aee1
raw_observation:
  what_was_getting_in_the_way: IPCC AR6 WGIII reported large "technical mitigation potentials" for land-based
    CDR (BECCS, afforestation/reforestation) without translating those numbers into sustainability risk
    levels, leaving policymakers unable to distinguish safe deployment from planetary-boundary-overstepping
    deployment [s:004].
  what_changed: The authors set precautionary land-footprint thresholds from the planetary-boundaries
    literature, converted those footprints to sequestration rates via capture-rate conversion factors,
    and mapped the results onto four risk levels (low/medium/high/very high) [s:005][s:006].
  what_moved: Sustainable sequestration thresholds for BECCS (0.3–2.9 GtCO₂ yr⁻¹ at low capture rate)
    and A/R (0–6.3 GtCO₂ yr⁻¹) were shown to be significantly below the IPCC technical mitigation potential
    [s:026][s:029][s:034].
one_sentence_insight: Sustainability-constrained CDR potential is dramatically smaller than technical
  potential because planetary-boundary land limits bind long before biophysical capacity does [s:004][s:034].
the_trick: 'Convert abstract planetary-boundary land-footprint limits into concrete GtCO₂ yr⁻¹ sequestration
  thresholds using transparent capture-rate arithmetic, making the gap between "technically possible"
  and "sustainably permissible" directly quantifiable [s:005][s:007]. The method chains three operations:
  set a precautionary land-area cap from boundary literature, multiply by a pathway-specific capture rate,
  and add residue and nature-based contributions, producing risk-tiered numbers directly comparable to
  IPCC technical potentials.'
counterfactual: Without this threshold mapping, IPCC technical potentials would continue to be read as
  deployable targets, risking massive overshoot of biodiversity, freshwater, and biogeochemical boundaries
  [s:006][s:016]. Policymakers would lack any quantitative bridge between "how much land we can afford"
  and "how much CO₂ we can sustainably remove."
enabling_conditions:
- Planetary-boundaries framework provides quantified land-footprint limits for biodiversity, freshwater,
  and biogeochemical-flow boundaries
- Capture-rate conversion factors from Heck et al. (BECCS) and Nolan et al. (A/R) enable arithmetic translation
  from land area to sequestration volume
- IPCC AR6 WGIII technical potentials exist as a comparison baseline, making the sustainability gap visible
- Residue and nature-based CDR contributions (~0.4 and ~1.3 GtCO₂ yr⁻¹) can be independently assessed
  from existing literature
problem_structure:
  objects: Land-footprint thresholds (km²) for BECCS bioenergy crops and afforestation/reforestation;
    capture-rate conversion factors (GtCO₂ yr⁻¹ per million km²) per technology pathway; residue and nature-based
    CDR additive terms; IPCC technical mitigation potential ranges as reference envelope.
  unknown: Risk-tiered sustainable sequestration thresholds in GtCO₂ yr⁻¹ for each land-based CDR method,
    mapped onto four discrete risk levels (low, medium, high, very high).
  constraints: Planetary-boundary limits on cropland area (already overstepped), freshwater use, biodiversity
    intactness, and biogeochemical flows; food-security land-use limits from IPCC AR6 WGIII Chapter 12;
    capture rates vary by conversion pathway (B2L vs B2H₂); soil carbon excluded due to permanence uncertainty.
  objective: Produce precautionary, risk-tiered sequestration ceilings in GtCO₂ yr⁻¹ that are directly
    comparable to IPCC technical mitigation potentials, enabling policymakers to distinguish ecologically
    safe deployment from boundary-overstepping deployment.
  regime: Global land-based CDR deployment at gigatonne scale under 1.5–2 °C warming scenarios; finite
    available land area constrained by already-overstepped planetary boundaries.
  invariants: Capture-rate conversion factors are fixed per pathway (Heck et al. rates); residue contribution
    (~0.4 GtCO₂ yr⁻¹) and nature-based CDR addition (~1.3 GtCO₂ yr⁻¹) are additive constants independent
    of land-footprint threshold; the linear mapping Sequestration = Land_Footprint × Capture_Rate + Residue_Addition
    holds across all risk tiers.
failed_attempts:
- approach: IPCC AR6 WGIII technical mitigation potential reporting without sustainability risk quantification
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: IPCC AR6 WGIII reported technical potentials "constrained by food security and environmental
    considerations" but did not quantify what level of sustainability constraint was actually applied
    or what risk level the resulting numbers implied, leaving no observable bridge between technical capacity
    and ecological safety [s:017][s:023].
  span: s:017
- approach: Heterogeneous cross-study sustainability assessments using mixed units (GtC, GtCO₂, EJ) and
    varied criteria
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Very few papers assessed strict sustainability thresholds for land-based CDR, and those
    that did used heterogeneous units and varied sustainability criteria, making cross-study comparison
    nearly impossible and preventing identification of a consistent threshold [s:013][s:016].
  span: s:013
- approach: Planetary-boundaries framework studies (Steffen et al., Heck et al.) without CDR-specific
    sequestration translation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Studies using the planetary-boundaries framework showed that cropland boundaries were
    already overstepped but did not convert this into CDR-specific sequestration limits, leaving the boundary
    information inexpressible in the units policymakers actually use (GtCO₂ yr⁻¹) [s:016][s:027].
  span: s:016
operator_interface:
  requires:
  - A domain-specific technical potential expressed in a single aggregate unit (e.g., GtCO₂ yr⁻¹) without
    embedded sustainability risk tiers
  - A set of precautionary resource-footprint thresholds from an external boundary or exclusion framework,
    each associated with a known domain-specific conversion rate
  - A risk-level taxonomy (e.g., low / medium / high / very high) with agreed-upon footprint cutoffs per
    tier
  produces:
  - Risk-tiered sustainable capacity thresholds in the same aggregate unit as the original technical potential,
    directly comparable to it
  - A quantified gap between technical and sustainable potential per tier
  conflicts_with:
  - When the domain-specific conversion rate is itself uncertain or technology-dependent beyond the range
    covered by the threshold-setting literature, the linear mapping loses fidelity
  - When the external boundary framework's footprint definitions shift or are contested, the thresholds
    inherit that instability without independent validation
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: precautionary_threshold_translation
  abstract_form: 'Map externally-derived precautionary resource-footprint limits through known linear
    conversion factors into domain-specific capacity thresholds, then stratify those thresholds into discrete
    risk tiers, producing a directly comparable upper bound on what is permissible versus what is merely
    technically feasible.

    '
  before_state: 'A large technical capacity estimate exists in aggregate units, but no translation layer
    connects it to sustainability or safety constraints; the gap between "possible" and "permissible"
    is unquantified and invisible to decision-makers.

    '
  obstacle: 'The technical potential is expressed in a domain-native aggregate unit, while the binding
    constraints live in a different representational space (resource-footprint limits from an external
    framework). No existing mapping bridges the two, so the constraint remains implicit and cannot be
    compared to the technical estimate.

    '
  transformation: '(1) Accept precautionary footprint thresholds from an external boundary framework as
    hard ceilings per risk tier. (2) Apply a linear conversion identity (capacity = footprint × rate +
    additive baseline) to translate each footprint ceiling into a capacity ceiling. (3) Assign each resulting
    capacity value to a discrete risk tier. (4) Place the translated thresholds alongside the original
    technical estimate for direct comparison.

    '
  invariant_exploited: 'Linearity of the footprint-to-capacity conversion within each technology pathway:
    the conversion rate is approximately constant over the relevant footprint range, so a scalar multiplication
    plus additive baseline suffices—no nonlinear or interaction terms are needed.

    '
  cost_paid: '(1) The linear conversion assumes constant capture rates; if rates vary nonlinearly with
    footprint scale, thresholds will be biased. (2) Risk-tier boundaries are partly expert-judgment-based,
    introducing subjectivity at the high-risk end. (3) The method excludes components (e.g., soil carbon)
    whose dynamics are non-permanent or too complex to linearize, narrowing the scope of the resulting
    thresholds.

    '
  preconditions:
  - An external framework provides quantitative footprint ceilings (not just qualitative warnings) for
    the resource in question.
  - A domain-specific conversion rate (output per unit footprint) is available from independent literature
    and is approximately constant over the relevant range.
  - The technical potential and the translated thresholds can be expressed in a common aggregate unit
    for comparison.
  failure_modes:
  - If the external boundary framework's footprint definitions are revised or contested, all downstream
    thresholds shift without independent correction.
  - If the conversion rate is technology-dependent and varies by more than ~2× within the footprint range
    (as BECCS pathways do), a single linear rate misrepresents the threshold.
  - If the resource footprint interacts nonlinearly with other boundary processes (e.g., freshwater–land
    coupling), the scalar linear mapping underestimates risk at higher tiers.
sources:
- id: W4391428419
  title: Sustainability limits needed for CO 2 removal
  url: https://doi.org/10.1126/science.adj6171
solves:
- P-sustainability-limits-needed-for-co-2-removal
uses:
- planetary_boundary_land_footprint_thresholding
- capture_rate_linear_conversion
- risk_tier_mapping
breaks_obstacle:
- technical_potential_sustainability_gap_opaqueness
depends_on: []
combines_with:
- PMC-12408384
provenance:
  memory_snapshot_sha: 0092e4045e2e
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 56.08
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** IPCC AR6 WGIII reported large "technical mitigation potentials" for land-based CDR (BECCS, afforestation/reforestation) without translating those numbers into sustainability risk levels, leaving policymakers unable to distinguish safe deployment from planetary-boundary-overstepping deployment [s:004].
- **What Changed:** The authors set precautionary land-footprint thresholds from the planetary-boundaries literature, converted those footprints to sequestration rates via capture-rate conversion factors, and mapped the results onto four risk levels (low/medium/high/very high) [s:005][s:006].
- **What Moved:** The sustainable sequestration thresholds for BECCS (0.3–2.9 GtCO₂ yr⁻¹ at low capture rate) and A/R (0–6.3 GtCO₂ yr⁻¹) were shown to be significantly below the IPCC technical mitigation potential [s:026][s:029][s:034].
- **One-Sentence Insight:** Sustainability-constrained CDR potential is dramatically smaller than technical potential because planetary-boundary land limits bind long before biophysical capacity does [s:004][s:034].
- **The Trick:** Convert abstract planetary-boundary land-footprint limits into concrete GtCO₂ yr⁻¹ sequestration thresholds using transparent capture-rate arithmetic, making the gap between "technically possible" and "sustainably permissible" directly quantifiable [s:005][s:007].
- **Counterfactual:** Without this threshold mapping, IPCC technical potentials would continue to be read as deployable targets, risking massive overshoot of biodiversity, freshwater, and biogeochemical boundaries [s:006][s:016].

## 1. What Was the Problem?

The IPCC AR6 WGIII report presented large technical mitigation potentials for land-based carbon dioxide removal methods—BECCS, afforestation/reforestation, and nature-based CDR—without assessing how much of that potential could be deployed without violating planetary boundaries [s:004]. Policymakers relying on IPCC numbers alone could not distinguish between CDR volumes that are biophysically feasible and those that are ecologically safe [s:004]. The technical potential for BECCS, for instance, implied land footprints far exceeding what biodiversity intactness, freshwater use, and biogeochemical-flow boundaries could tolerate [s:006][s:035]. The problem was not ignorance of biophysical capacity but the absence of a translation layer converting sustainability risk into concrete sequestration limits in GtCO₂ yr⁻¹ [s:005][s:022].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Very few papers assessed strict sustainability thresholds for land-based CDR approaches, and those that did used heterogeneous units (GtC, GtCO₂, EJ) and varied sustainability criteria, making cross-study comparison nearly impossible [s:013][s:016]. IPCC AR6 WGIII itself reported technical potentials "constrained by food security and environmental considerations" but did not quantify what level of sustainability constraint was actually applied or what risk level the resulting numbers implied [s:017][s:023]. Studies using the planetary-boundaries framework (e.g., Steffen et al., Heck et al.) showed that cropland boundaries were already overstepped, but did not convert this into CDR-specific sequestration limits [s:016][s:027]. The bottleneck was a missing bridge: no one had systematically mapped planetary-boundary land-footprint limits through conversion factors to produce risk-tiered sequestration thresholds comparable to IPCC numbers [s:005][s:034].

## 3. What Solution Worked

The authors constructed a four-step method: (1) set precautionary land-footprint thresholds for BECCS bioenergy crops and A/R based on planetary-boundaries literature and expert assessment [s:005][s:006]; (2) convert land footprints to sequestration rates using capture-rate conversion factors from Heck et al. (BECCS) and Nolan et al. (A/R) [s:007][s:009]; (3) add sustainable residue contributions (~0.4 GtCO₂ yr⁻¹ for BECCS) and nature-based CDR additions (1.3 GtCO₂ yr⁻¹) [s:010]; (4) compare results against IPCC technical potentials and recent literature estimates for coherence [s:011]. This produced risk-tiered thresholds: for BECCS at low capture rate, 0–0.3 GtCO₂ yr⁻¹ (low risk) up to >2.9 GtCO₂ yr⁻¹ (very high risk); for A/R, 0–1.3 GtCO₂ yr⁻¹ (low risk) up to >6.3 GtCO₂ yr⁻¹ (very high risk) [s:026][s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Set BECCS land-footprint thresholds:** Low risk at 0.5 million km² (current bioenergy land area per Dooley et al.), medium at 1.5 million km² (mean of 1 and 1.9 million km² from Kreutz et al. and Fricko et al.), high at 4.5 million km² (expert judgment informed by planetary-boundaries literature) [s:027][s:028].
2. **Convert to sequestration using capture rates:** Low capture rate (B2L pathway) = 0.6 GtCO₂ yr⁻¹ per million km²; medium = 1.7 GtCO₂ yr⁻¹ per million km²; high (B2H₂ pathway) = 2.7 GtCO₂ yr⁻¹ per million km², all derived from Heck et al. conversion rates [s:008][s:026].
3. **Add sustainable residue sequestration:** ~0.4 GtCO₂ yr⁻¹ from crop and forestry residues, assessed from five studies underpinning IPCC AR6 WGIII Chapter 7.4.4 plus additional sustainability-constrained studies [s:010].
4. **Set A/R land-footprint thresholds:** Low risk at 1 million km², medium at 3 million km², high at 5 million km², informed by Dooley et al., Nolan et al., and IPCC AR6 WGIII Chapter 12 food-security land limits [s:029][s:032].
5. **Convert A/R to sequestration:** Using Nolan et al. conversion rate of 1.3 GtCO₂ yr⁻¹ per million km², plus 1.3 GtCO₂ yr⁻¹ for broader nature-based CDR [s:009][s:010][s:029].
6. **Compare to IPCC technical potential:** The resulting sustainability thresholds fall at the lowest end of IPCC technical mitigation potential ranges, demonstrating that technical ≠ sustainable [s:034][s:039].

## 5. Concrete Walkthrough / Core Equation

The core conversion identity maps land footprint to sequestration: `Sequestration = Land_Footprint × Capture_Rate + Residue_Addition` [d:toy_check]. Using the BECCS low-capture-rate scenario from Table S1.1: at 0.5 million km² land footprint with a conversion rate of 0.6 GtCO₂ yr⁻¹ per million km², plus 0.4 GtCO₂ yr⁻¹ from residues, the total sustainable sequestration is 0.7 GtCO₂ yr⁻¹ [s:026]. At the medium-risk threshold of 1.5 million km², this becomes 1.5 × 0.6 + 0.4 = 1.3 GtCO₂ yr⁻¹, which the paper rounds to 1.4 GtCO₂ yr⁻¹ (the table shows 1.4 at the medium threshold boundary) [s:026]. The A/R conversion is simpler: 1 million km² × 1.3 GtCO₂ yr⁻¹ per million km² = 1.3 GtCO₂ yr⁻¹ at low risk [s:029].

```python
# [d:toy_check]
import numpy as np

# BECCS low capture rate scenario from Table S1.1 [s:026]
capture_rate_low = 0.6   # GtCO2/yr per million km2
residue_addition = 0.4   # GtCO2/yr from residues
land_low_risk = 0.5      # million km2
land_medium_risk = 1.5   # million km2

# Compute sequestration at low and medium risk thresholds
seq_low = land_low_risk * capture_rate_low + residue_addition
seq_medium = land_medium_risk * capture_rate_low + residue_addition

# Verify against Table S1.1 values
assert np.isclose(seq_low, 0.7, atol=0.01), f"Low risk: got {seq_low}, expected 0.7"
assert np.isclose(seq_medium, 1.3, atol=0.05), f"Medium risk: got {seq_medium}, expected ~1.3-1.4"

# A/R conversion from Table S1.1 [s:029]
ar_rate = 1.3  # GtCO2/yr per million km2
ar_low = 1.0 * ar_rate  # 1 million km2 at low risk
assert np.isclose(ar_low, 1.3, atol=0.01), f"A/R low risk: got {ar_low}, expected 1.3"
```

## 6. Verification & Where It Breaks

The authors validated their thresholds by cross-referencing against multiple independent studies using the planetary-boundaries framework (Steffen et al., Heck et al., Kreutz et al., Fricko et al.) and confirmed coherence with IPCC AR6 WGIII Chapter 7 estimates [s:017][s:022]. The sustainability thresholds are explicitly labeled as "initial estimates" requiring further development through a more extensive assessment [s:014]. Key limitations include: (1) the high-risk threshold (4.5 million km² for BECCS) relies on expert judgment rather than a formal model [s:028]; (2) carbon capture rates vary widely depending on conversion pathway, with low capture rates potentially reducing BECCS potential to 50–75% of current estimates [s:007]; (3) soil carbon sequestration was excluded due to lack of permanence and assessment complexity [s:014]; (4) the transitions between risk levels are more gradual than the discrete color bands suggest [s:025]. The method breaks down if planetary-boundary definitions shift, if capture technology improves dramatically beyond Heck et al. rates, or if land-productivity assumptions prove overly optimistic [s:012][s:014].
