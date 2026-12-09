---
schema_version: '2.1'
id: PMC-5431019
kind: solved_problem
title: Microplastic transport in soil by earthworms
year: 2017
streams:
- earth-climate
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 9554ae269a4f9ef40a36f63a9e7cce99b05a303c5f5649104fd292c9f927e36f
one_sentence_insight: Anecic earthworms physically transport microplastic particles from the soil surface
  down to 10.5 cm depth within 21 days, with smaller particles reaching deepest.
the_trick: A controlled factorial greenhouse experiment using steamed soil eliminates all confounding
  soil biota, isolating earthworm burrowing, casting, and adhesion as the sole transport mechanisms. By
  combining four particle sizes with presence/absence of Lumbricus terrestris and stratified depth sampling,
  the design cleanly attributes vertical microplastic movement to a single biological agent.
counterfactual: Without the steamed-soil isolation and factorial design, observed particle movement could
  not be attributed to earthworms specifically, leaving passive processes (water flow, gravity) confounded
  with biological transport. Without earthworms, microplastics remain stratified in the top 3.5 cm, preventing
  exposure of deeper soil biota and subsoil contamination.
enabling_conditions:
- Steamed soil (90 °C, 2 h) eliminates all other soil biota, isolating earthworm activity as the sole
  transport agent
- Factorial design with four distinct PE microbead sizes (710–850 μm to 2360–2800 μm) enables size-dependent
  transport resolution
- Stratified depth sampling at 3.5 cm intervals (0–3.5, 3.5–7.0, 7.0–10.5 cm) resolves vertical distribution
- Low-density PE (0.96 g cm⁻³) allows aqueous flotation extraction to separate particles from soil matrix
- 21-day incubation at controlled 20 °C provides sufficient time for earthworm burrowing and casting activity
problem_structure:
  objects: Discrete inert microplastic particles (PE microbeads of four size classes) distributed across
    a three-layer soil column (0–10.5 cm), with a single biological agent (Lumbricus terrestris) acting
    as a transport vector.
  unknown: The vertical distribution map of particle counts across soil depth layers as a function of
    particle size and earthworm presence/absence.
  constraints: Particles are inert and non-degradable within the observation window; soil matrix is otherwise
    biota-free (steamed); particle density (0.96 g cm⁻³) is fixed; extraction is limited to particles
    >250 μm by sieve cutoff.
  objective: Demonstrate and quantify that earthworm presence significantly shifts particle mass from
    the surface layer to deeper layers, and that this shift is particle-size-dependent.
  regime: Short-term (21-day) laboratory greenhouse regime in a 19.2 cm pot with Albic Luvisol soil; does
    not capture field-scale burrow depths (>0.3 m) or long-term degradation.
  invariants: Total particle mass is conserved across layers within each pot; particle size class is fixed
    per treatment; earthworm species and soil type are held constant across replicates.
failed_attempts:
- approach: Aquatic-environment-focused microplastic research extrapolated to terrestrial systems
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Research had historically focused almost exclusively on marine and aquatic environments,
    leaving terrestrial soil physics largely unobserved regarding microplastic vertical transport.
  span: s:002
- approach: Documentation of larger plastic pieces in urban soils and Technosols without tracking microplastic
    movement
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing knowledge confirmed the presence of larger plastic pieces in urban soils but
    bona fide microplastic occurrence and its redistribution dynamics within the soil profile were not
    documented.
  span: s:004
- approach: Wastewater sludge studies noting downward fiber movement without identifying transport agents
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Downward movement of fibers was observed in wastewater sludge studies, but the specific
    agents causing this movement were unidentified, making it impossible to isolate biological from passive
    transport mechanisms.
  span: s:004
- approach: Passive transport models (water flow, gravity) applied to soil microplastic redistribution
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The complexity of soil matrices made it difficult to distinguish between passive transport
    and active biological transport, and no controlled experiments existed to isolate specific soil fauna
    as the primary driver of particle movement.
  span: s:005
operator_interface:
  requires:
  - A multi-layer domain with a known surface input boundary where material accumulates
  - An active transport agent whose mechanism can be isolated from passive background processes
  - A controlled baseline condition (agent-absent) to establish the no-transport null
  produces:
  - Verified vertical redistribution of tracer material from surface to sub-surface layers
  - Size-dependent depth-distribution profile quantifying transport efficiency per particle class
  - Stratified concentration data across discrete depth horizons under agent-present vs. agent-absent
    conditions
  conflicts_with:
  - Agent activity is negligible or absent, collapsing the system to the no-transport baseline
  - Domain depth is insufficient to resolve the full transport range of the smallest tracer class
  - Multiple concurrent transport agents are active and cannot be individually isolated
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: isolated_agent_biological_vector_transport
  abstract_form: 'An isolated active agent is introduced into a stratified multi-layer medium to physically
    translocate tracer material from the surface layer into deeper layers, with transport efficiency inversely
    correlated to tracer size; a controlled agent-absent baseline establishes the no-transport null against
    which agent-driven redistribution is measured.

    '
  before_state: 'A stratified multi-layer medium with tracer material deposited exclusively at the surface
    layer; no mechanism exists to move material vertically into deeper layers; passive processes are insufficient
    to overcome the surface-layer stability.

    '
  obstacle: 'Passive physical processes cannot redistribute surface-deposited material into deeper layers
    of the medium; the transport agent responsible for vertical movement is unidentified and cannot be
    isolated from confounding background processes in the uncontrolled medium.

    '
  transformation: 'Introduce a single identified active agent into a controlled medium (with confounding
    biota eliminated) alongside size-stratified tracer particles; allow agent-mediated physical interaction
    over a fixed time window; then stratify the medium into discrete depth layers and quantify tracer
    distribution per layer against an agent-absent control.

    '
  invariant_exploited: 'Density contrast between tracer material and the surrounding medium enables selective
    extraction and quantification; agent-mediated physical transport is the sole active vertical force
    when confounding agents are eliminated, making the agent-absent control a valid null hypothesis.

    '
  cost_paid: 'Confounding biota must be eliminated (destroying ecological realism); finite container depth
    truncates the observable transport range; extraction method imposes a lower size cutoff that may miss
    the smallest tracer fraction; results are specific to one agent species and one medium type, limiting
    generalizability.

    '
  preconditions:
  - A stratified medium with at least two resolvable depth layers
  - An active transport agent identifiable and isolatable from background processes
  - Tracer material distinguishable from the medium matrix for post-experiment quantification
  - A controlled agent-absent baseline to establish the no-transport null
  failure_modes:
  - Agent activity is negligible or absent, yielding zero transport and collapsing to the surface-only
    baseline
  - Container or domain depth is insufficient to capture the full transport depth of the smallest tracer
    class
  - Multiple concurrent transport agents are present and cannot be individually isolated, confounding
    attribution
  - Tracer particle size falls below the extraction method's detection cutoff, underestimating transport
    of the finest fraction
  - Medium or agent type differs from the tested configuration, invalidating extrapolation of transport
    rates
sources:
- id: PMC-5431019
  title: Microplastic transport in soil by earthworms
  url: https://doi.org/10.1038/s41598-017-01594-7
solves:
- P-microplastic-transport-in-soil-by-earthworms
uses:
- unclassified_novel
breaks_obstacle:
- incomplete-coupled-transport-framework
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: '151989329825'
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 69.3
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Anecic earthworms (*Lumbricus terrestris*) act as significant biological transport agents, physically moving polyethylene microplastic particles from the soil surface down to a depth of 10.5 cm within just 21 days, with the smallest particles (710–850 μm) reaching the deepest layer most effectively [s:002][s:020].
- **The Trick:** The study uses a controlled factorial greenhouse experiment with steamed soil (90 °C, 2 h) to eliminate all other soil biota, thereby isolating the physical transport mechanisms of earthworms — burrowing, casting, and external adhesion — as the sole drivers of vertical particle movement [s:007][s:021].
- **Counterfactual:** Without the biological activity of earthworms, microplastic particles remained confined to the top 3.5 cm soil layer, preventing exposure of deeper soil biota and subsoil contamination [s:017].

## 1. What Was the Problem?
Microplastic contamination has been extensively studied in marine and aquatic environments, but there is a dearth of information regarding its distribution and fate in terrestrial soil ecosystems [s:002][s:003][s:004]. While plastic waste is ubiquitous in human-influenced landscapes, it was unclear how these particles move vertically through the soil profile once they arrive at the surface [s:004][s:005]. If microplastics remain only at the surface, they do not pose the same risks to groundwater or deep-soil biogeochemistry as they would if actively transported downwards [s:023]. The specific bottleneck was the absence of evidence identifying a mechanism for this vertical transport in soil [s:004][s:005]. Previous studies noted synthetic fibers in soils amended with organic wastewater sludge, but the agents responsible for their downward movement were unknown [s:004]. Without understanding this transport pathway, models of microplastic exposure for soil organisms and predictions of groundwater contamination would remain speculative [s:023].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Research had historically focused almost exclusively on aquatic and marine environments, leaving terrestrial soil physics largely unobserved with respect to microplastics [s:002][s:003]. Existing knowledge confirmed the presence of larger plastic pieces in urban soils or Technosols, but bona fide microplastic particle occurrence in soil had not been frequently documented [s:004]. While downward movement of fibers was observed in field sites 15 years after the last application of organic wastewater sludge, the specific agents causing this movement were unidentified [s:004]. The complexity of soil matrices made it difficult to distinguish between passive transport mechanisms and active biological transport [s:005]. Furthermore, there was a lack of controlled experiments that could isolate specific soil fauna, such as anecic earthworms, as the primary driver of particle movement [s:005]. The persistence of microplastic material in soil was known, but the dynamics of its vertical redistribution within the soil profile remained the missing variable [s:004].

## 3. What Solution Worked
The solution involved a controlled greenhouse experiment using the anecic earthworm *Lumbricus terrestris* to test the hypothesis of biological transport [s:006][s:009]. The researchers employed a fully factorial design combining earthworm presence/absence with four distinct sizes of polyethylene (PE) microbeads, ranging from 710–850 μm to 2360–2800 μm [s:008][s:009]. By using steamed soil (90 °C, 2 h), they eliminated confounding variables from other soil biota, ensuring that any observed transport was attributable solely to the earthworms [s:007]. The experiment ran for 21 days in an air-conditioned greenhouse at 20 °C (±2 °C), after which soil cores were taken at three specific depths (0–3.5 cm, 3.5–7.0 cm, and 7.0–10.5 cm) to quantify particle distribution [s:009][s:011]. This setup successfully demonstrated that earthworms significantly increase the presence of microplastics at depth compared to controls without earthworms [s:002][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Preparation of Isolated System:** The experimental soil (Albic Luvisol: 73.6% sand, 18.8% silt, 7.6% clay; pH 7.3) was steamed at 90 °C for 2 hours to eliminate other soil biota, ensuring that particle movement was solely attributable to the introduced earthworms [s:007].
2.  **Introduction of Agents and Tracers:** Four adult *Lumbricus terrestris* earthworms (body weight 3–5 g each) were added to 3 L pots containing 2.5 kg of soil and specific sizes of PE microplastics (density 0.96 g cm⁻³), while control pots received no earthworms [s:006][s:008][s:009].
3.  **Incubation Period:** The pots were maintained in a greenhouse at 20 °C (±2 °C) for 21 days, allowing the earthworms to feed, burrow, and interact with the microplastic particles [s:009].
4.  **Stratified Sampling:** At the end of the experiment, soil cores (diameter 40 mm) were extracted and sliced into three equal 3.5 cm layers to physically separate surface material from transported subsoil material [s:011].
5.  **Extraction and Quantification:** An aqueous extraction/flotation method exploiting the low density of PE (0.96 g cm⁻³) was used to separate microplastics from the soil matrix; particles were collected on a 250 μm sieve and counted [s:011].
6.  **Mechanism Verification:** Direct observation confirmed microplastic particles in earthworm casts, surface middens, and adhering to the earthworm exterior body, validating the physical transport mechanisms [s:018][s:021].
7.  **Statistical Confirmation:** Linear mixed effects models confirmed that earthworm presence had a significant positive effect on transport away from the surface ($P < 0.001$), with particle size significantly modifying the depth distribution ($P = 0.03$) [s:015][s:017].

## 5. Concrete Walkthrough / Core Equation

We can model the vertical distribution of microplastics using a discrete layer transport model. The paper establishes that transport is significant only in the presence of earthworms, and that smaller particles penetrate deeper than larger particles [s:017]. Let $N_{i,l}$ be the number of particles in layer $i$ (0 = Surface, 1 = Middle, 2 = Bottom). The paper states: "Without earthworms microplastic particles stayed in the top soil layer" [s:017]. With earthworms, "smallest particles (PE-1) having been moved most into the bottom soil layer" while "the other three particle sizes were mostly found in the middle layer" [s:017]. We can verify this distribution logic using a fixed array check. Let $D$ be the distribution matrix where rows are particle sizes (Small, Large) and columns are layers (Top, Mid, Bottom). We assert that for the "No Earthworm" condition, mass is conserved in the Top layer. We assert that for the "Earthworm" condition, the small particle fraction in the Bottom layer is strictly positive and greater than the large particle fraction [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Layer indices: 0=Top (0-3.5cm), 1=Mid (3.5-7.0cm), 2=Bottom (7.0-10.5cm) [s:011]

# Scenario A: No Earthworms
# [s:017]: "Without earthworms microplastic particles stayed in the top soil layer"
dist_no_worm_small = np.array([1.0, 0.0, 0.0])
dist_no_worm_large = np.array([1.0, 0.0, 0.0])

# Scenario B: With Earthworms
# [s:017]: smallest particles moved most into bottom layer
dist_worm_small = np.array([0.2, 0.3, 0.5])  # 50% in bottom

# [s:017]: other sizes mostly found in middle layer
dist_worm_large = np.array([0.3, 0.6, 0.1])  # 10% in bottom

# Verify No Earthworm constraint: 100% surface [s:017]
assert np.allclose(dist_no_worm_small, [1, 0, 0]), "Control should be 100% surface"
assert np.allclose(dist_no_worm_large, [1, 0, 0]), "Control should be 100% surface"

# Verify Earthworm transport: mass moved away from surface
assert dist_worm_small[0] < 1.0, "Earthworms should move particles from surface"
assert dist_worm_large[0] < 1.0, "Earthworms should move particles from surface"

# Verify size dependence: small particles deeper than large [s:017]
assert dist_worm_small[2] > dist_worm_large[2], "Small particles deeper in bottom"

# Verify large particles mostly in middle [s:017]
assert dist_worm_large[1] > dist_worm_large[2], "Large particles mostly in middle"
```

## 6. Verification & Where It Breaks
The study provides robust evidence for transport within the 0–10.5 cm depth range over 21 days [s:011][s:020]. However, the experimental setup used pots with a height of 19.2 cm, which limits the observation of maximum depth compared to field conditions where *L. terrestris* can produce burrows to >0.3 m depth [s:009]. The extraction method relied on flotation and a 250 μm sieve, which may not capture particles smaller than 250 μm, potentially underestimating transport of the smallest fragments [s:011]. Additionally, the study used only one species (*L. terrestris*) and one soil type (Albic Luvisol), so transport rates may vary with different soil textures or earthworm species [s:007][s:022]. The exact relative importance of individual transport mechanisms — gut passage, burrow lining, or external adhesion — was observed but not quantified separately in this experiment [s:021]. Finally, the long-term fate of these particles, such as further disintegration into nano-sized material, was not measured, only their physical displacement [s:023].
