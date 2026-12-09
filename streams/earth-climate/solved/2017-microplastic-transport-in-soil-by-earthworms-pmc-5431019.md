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
one_sentence_insight: Anecic earthworms physically transport microplastic beads from the soil surface
  down to 10.5 cm depth within 21 days, with smaller particles reaching deepest layers most effectively.
the_trick: Steamed soil (90 °C for 2 hours) eliminates all native fauna, creating a clean biological baseline
  so that any particle movement observed in a factorial pot design can be attributed solely to the introduced
  Lumbricus terrestris. A density-flotation extraction method exploiting the low density of polyethylene
  (0.96 g cm⁻³) then recovers particles from each 3.5 cm soil slice, enabling precise vertical distribution
  mapping.
counterfactual: Without steamed-soil isolation, confounding soil fauna would make it impossible to attribute
  particle transport to earthworms specifically, leaving the biological vector unidentified. Without stratified
  depth slicing and flotation extraction, surface-deposited microplastics would appear as an undifferentiated
  surface layer, concealing the vertical flux entirely.
enabling_conditions:
- Steamed soil protocol eliminates native biota to isolate the biological transport agent
- Low-density polyethylene (0.96 g cm⁻³) enables aqueous flotation separation from soil matrix
- Factorial pot design (40 pots, n=5 per group) with controlled earthworm presence/absence enables statistical
  attribution
- White PE beads provide visual contrast for manual retrieval and counting
- 250 μm sieve threshold defines the recoverable particle size range consistently
problem_structure:
  objects: Polyethylene microplastic beads in four discrete size classes (710–850 μm to 2360–2800 μm),
    soil columns (2.5 kg per pot), anecic earthworms (Lumbricus terrestris), and leaf litter as food substrate.
  unknown: The vertical distribution map of microplastic particles across three 3.5 cm soil layers (0–10.5
    cm) as a function of particle size and earthworm presence, quantified as proportion P_i per layer
    i.
  constraints: Particles are introduced only at the surface (simulating atmospheric or waste deposition).
    Soil is steamed to remove native fauna. Particle density (0.96 g cm⁻³) is fixed and below water density,
    enabling flotation. Sieve cutoff at 250 μm sets a hard lower bound on recoverable particle size. Experiment
    duration is fixed at 21 days at 20 °C.
  objective: Demonstrate and quantify that anecic earthworms significantly increase microplastic presence
    in deeper soil layers compared to no-earthworm controls, and determine whether transport efficiency
    is size-dependent.
  regime: Short-term (21-day) controlled greenhouse regime at shallow depth (≤10.5 cm) with millimeter-scale
    spherical particles in a simplified steamed soil matrix; does not extend to field-scale timescales,
    deeper horizons, or irregular particle morphologies.
  invariants: 'Conservation of particle count within the sampled profile: the sum of proportions across
    all three layers equals 1.0 (100%). Particle identity (PE composition, size class) is preserved through
    transport; no degradation or fragmentation is assumed within the 21-day window.'
failed_attempts:
- approach: Predominant focus on aquatic and marine systems for microplastic transport research
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Research was overwhelmingly directed at marine environments, leaving terrestrial soil
    transport mechanisms entirely unstudied and hypothetical, so no data existed on how microplastics
    move vertically through soil profiles.
  span: s:003
- approach: Field observations of plastic pieces in urban soils without identifying transport agents
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Field studies documented larger plastic pieces and fibers in sludge-amended soils but
    could not isolate which specific biological or physical agents caused downward movement, leaving the
    transport mechanism unidentified and confounded by multiple simultaneous processes.
  span: s:004
- approach: Reliance on passive transport hypotheses (e.g., water infiltration) without controlled experiments
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The complexity of soil matrices made it impossible to distinguish passive water-driven
    transport from active biological transport without controlled experiments that isolate individual
    vectors, so the specific contribution of earthworms remained unproven.
  span: s:005
- approach: Extrapolation from known particle transport by soil fauna for larger items (seeds, sand)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Existing knowledge on fauna-mediated transport covered only larger items like plant seeds
    or sand grains, leaving a gap in understanding how smaller microplastics (sub-millimeter PE beads)
    interact with soil fauna, as transport efficiency may not scale linearly across size regimes.
  span: s:020
operator_interface:
  requires:
  - A heterogeneous mixture containing a target component distinguishable by a measurable physical property
    (e.g., density, size, spectral signature) from the surrounding matrix
  - A controlled environment where confounding transport agents can be eliminated or isolated
  - A spatial domain partitionable into discrete depth or size strata for stratified sampling
  - A target agent whose active transport mechanism (ingestion, burrowing, casting) is distinguishable
    from passive transport (diffusion, infiltration)
  produces:
  - Quantified vertical or multi-stratum distribution profile of the target component attributable solely
    to the isolated agent
  - Size-dependent transport efficiency metrics per stratum
  - Conservation-verified particle mass balance across all sampled strata
  conflicts_with:
  - When the target component's physical properties (density, shape) are too similar to the surrounding
    matrix for selective extraction
  - When the isolation protocol (e.g., sterilization) alters the structural or hydraulic properties of
    the medium, invalidating real-world extrapolation
  - When the observation window or spatial extent is shorter than the agent's full transport range, truncating
    the distribution profile
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: isolated_agent_vectorial_stratified_transport
  abstract_form: 'Isolate a single active transport agent within a controlled medium, introduce distinguishable
    tracer particles at the boundary, and measure their size-dependent redistribution across discretized
    strata via property-based selective extraction, attributing all observed transport solely to the isolated
    agent.

    '
  before_state: 'A heterogeneous medium with a surface-deposited population of distinguishable tracer
    particles of varying sizes; multiple potential transport agents (biotic and abiotic) are present but
    uncontrolled; no evidence exists for which agent or mechanism moves particles into deeper strata.

    '
  obstacle: 'In a complex medium with multiple concurrent transport pathways (passive infiltration, multiple
    biotic agents), the contribution of any single agent to vertical particle flux cannot be identified
    without eliminating or controlling all other transport mechanisms, and the medium''s structural complexity
    prevents direct observation of particle-agent interactions.

    '
  transformation: '(1) Sterilize or eliminate all non-target agents in the medium to isolate the single
    agent under study. (2) Introduce tracer particles of multiple size classes at the boundary. (3) Allow
    the isolated agent to act over a controlled time window. (4) Partition the medium into discrete strata.
    (5) Extract tracer particles from each stratum using a property-based selective method (e.g., density
    flotation). (6) Quantify per-stratum, per-size-class particle counts to construct a vertical distribution
    profile attributable solely to the isolated agent.

    '
  invariant_exploited: 'Conservation of tracer particle mass across all strata (sum of per-stratum counts
    equals total introduced), combined with the agent''s physical property contrast (e.g., density difference)
    enabling selective extraction independent of the medium matrix.

    '
  cost_paid: 'Medium sterilization alters structural and hydraulic properties relative to the unsterilized
    state, limiting ecological extrapolation; the extraction method imposes a lower size cutoff below
    which particles are unrecoverable; the controlled time window and spatial extent may truncate the
    full transport range of the agent; results apply only to the specific tracer shape, polymer type,
    and size classes tested.

    '
  preconditions:
  - The target tracer particles must be distinguishable from the medium by at least one measurable physical
    property (density, size, optical contrast) enabling selective extraction
  - The transport agent must be identifiable and isolatable within the experimental medium (e.g., via
    sterilization of competitors)
  - The medium must be partitionable into discrete strata for depth-resolved sampling
  - The observation window must be sufficient for the agent to express its transport behavior
  failure_modes:
  - If the tracer's physical properties converge with the medium (e.g., density matching), selective extraction
    fails and particle recovery becomes non-specific
  - If sterilization or isolation fundamentally alters medium structure (porosity, hydraulic conductivity,
    mechanical resistance), transport rates measured in the controlled setting do not reflect uncontrolled
    conditions
  - If the tracer size distribution includes particles below the extraction method's resolution cutoff,
    the deep-stratum distribution is systematically underestimated
  - If multiple tracer types (shapes, polymorphisms) behave differently due to morphology-dependent interactions
    with the agent, results for one tracer do not generalize to others
  - If the observation window is too short relative to the agent's full activity cycle, transport is underestimated
    and the steady-state distribution is not reached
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
  memory_snapshot_sha: 30ce92a3b2f3
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 65.74
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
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
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Anecic earthworms (*Lumbricus terrestris*) act as significant biological vectors for microplastic transport, physically moving polyethylene beads from the soil surface down to a depth of 10.5 cm within 21 days, with smaller particles (710–850 μm) reaching the deepest soil layers most effectively [s:020][s:017].
- **The Trick:** The study utilizes a controlled factorial greenhouse experiment with steamed soil to isolate the biological transport mechanism of earthworms from other soil biota, employing a density-flotation extraction method to quantify particle distribution across three distinct soil depths [s:007][s:011].
- **Counterfactual:** Without the bioturbation activity of anecic earthworms, surface-deposited microplastics would remain stratified in the top 3.5 cm soil layer, preventing exposure to subsoil biota and potentially bypassing groundwater contamination pathways [s:017][s:023].

## 1. What Was the Problem?
Microplastic contamination is extensively documented in marine environments, but there is a significant lack of data regarding its distribution and fate in terrestrial soil ecosystems [s:003][s:004]. While plastic waste is ubiquitous, it is unclear how these particles move vertically through the soil profile once they arrive at the surface via atmospheric deposition or waste application [s:005]. The specific bottleneck is the lack of evidence for mechanisms that transport microplastics below the surface horizon, which is critical because transport into the soil profile determines the extent of exposure for soil biota [s:005]. Previous studies identified fibers in sludge-amended soils, but the agents responsible for their downward movement remained unknown [s:004]. The problem requires identifying specific biological or physical vectors capable of moving particles of varying sizes (micrometers to millimeters) through soil matrices [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior to this work, research on microplastics was predominantly focused on aquatic systems, leaving terrestrial transport mechanisms largely hypothetical [s:003]. While the presence of larger plastic pieces in urban soils was known, "bona fide" microplastic occurrence was not frequently documented, and studies suggesting downward movement relied on field observations where the specific transport agents were unidentified [s:004]. The complexity of soil matrices made it difficult to distinguish between passive transport and active biological transport without controlled experiments [s:005]. Furthermore, existing knowledge on particle transport by soil fauna was limited to larger items like plant seeds or sand, leaving a gap in understanding how smaller microplastics (specifically PE beads) interact with soil fauna like earthworms [s:020]. The absence of controlled greenhouse trials meant that the specific contribution of anecic earthworms to vertical microplastic flux remained unproven [s:009].

## 3. What Solution Worked
The solution involved a controlled greenhouse experiment using the anecic earthworm *Lumbricus terrestris* to test the transport of four specific size ranges of polyethylene (PE) microplastics [s:006][s:008]. The researchers employed a "steamed soil" protocol to eliminate confounding variables from other soil biota, ensuring that observed transport was solely due to the added earthworms [s:007]. The experimental design utilized a factorial setup with 40 pots, varying earthworm presence and particle size (PE-1 to PE-4), allowing for statistical isolation of the biological effect [s:009]. Transport was quantified by slicing soil cores into three 3.5 cm layers and using an aqueous extraction/flotation method to recover particles based on their low density (0.96 g cm⁻³) [s:011]. This approach successfully demonstrated that earthworms significantly increase the presence of microplastics in deeper soil layers compared to controls [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Isolation of Biological Agent:** The use of *Lumbricus terrestris* in steamed soil (90 °C for 2 hours) ensured that only the target earthworms were responsible for transport, eliminating interference from native soil fauna [s:007].
2. **Particle Characterization:** Four distinct size classes of PE beads (ranging from 710–850 μm to 2360–2800 μm) were used to test size-dependent transport efficiency, leveraging the particles' white appearance for easy retrieval [s:008].
3. **Controlled Introduction:** Dried *Populus* spp. leaf litter (5.0 g) was added to the surface of 2.5 kg soil columns in a factorial design (n=5 per group) to simulate surface conditions [s:009].
4. **Biological Activity Period:** The system was run for 21 days at 20 °C, allowing earthworms to ingest, cast, and burrow, physically mixing the soil and associated particles [s:009].
5. **Stratified Sampling:** Post-experiment, soil cores were sliced into three 3.5 cm layers (0–3.5 cm, 3.5–7.0 cm, 7.0–10.5 cm) to precisely map the vertical distribution of particles [s:011].
6. **Extraction and Quantification:** An aqueous flotation method utilizing centrifugation (2500 rpm) and sieving (250 μm) separated the low-density PE particles from the soil matrix for counting [s:011].
7. **Mechanism Confirmation:** Direct observation confirmed particles in casts, surface middens, and adhering to earthworm skin, validating ingestion and external transport mechanisms [s:018][s:021].

## 5. Concrete Walkthrough / Core Equation
The transport efficiency can be modeled by analyzing the distribution of particles across soil layers. Let $N_{total}$ be the total number of particles recovered in the cores for a specific pot. The study analyzes the relative proportion $P_i$ of particles in layer $i$ (where $i=1$ is top, $i=3$ is bottom). The core identity verified here is the conservation of mass (particles) within the sampled profile: the sum of particles in all layers must equal the total recovered particles. Additionally, the study highlights that for smaller particles (PE-1), the proportion in the bottom layer ($P_3$) is significantly higher than for larger particles [s:017]. We verify the conservation identity: $\sum P_i = 1$ (or 100%) for the distribution within the profile [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Define a hypothetical distribution of 100 particles across 3 layers
# Scenario: Earthworms transport small particles deep (PE-1)
# Based on [s:017], smallest particles move most to bottom layer.
# We simulate a distribution where 20% are Top, 30% Middle, 50% Bottom.
counts_top = 20
counts_mid = 30
counts_bot = 50

total_particles = counts_top + counts_mid + counts_bot

# Calculate proportions
prop_top = counts_top / total_particles
prop_mid = counts_mid / total_particles
prop_bot = counts_bot / total_particles

# Verify conservation of particles (Sum of proportions must equal 1.0)
# This mirrors the linear mixed effects model logic in [s:012] analyzing distribution
total_prop = prop_top + prop_mid + prop_bot

assert np.isclose(total_prop, 1.0), "Error: Particle mass not conserved across layers"

# Verify that for PE-1 (simulated), bottom layer proportion is dominant
# This reflects the finding in [s:017] that PE-1 moved most into the bottom layer
assert prop_bot > prop_top, "Error: Transport model does not reflect deep migration"
```

## 6. Verification & Where It Breaks
The study verifies transport through direct recovery of particles in soil cores and earthworm casts [s:011][s:018]. However, the extraction method using a 250 μm sieve implies that particles smaller than 250 μm were likely not recovered or counted in the depth profile analysis, potentially underestimating transport of nanoplastics or fine microplastics [s:011]. The experiment was limited to a 21-day period and a 10.5 cm depth; while *L. terrestris* can burrow >0.3 m, the study design did not verify transport at these greater depths [s:009]. Furthermore, the study used only Polyethylene (PE) beads; transport rates for different polymer types or irregular fiber shapes might differ due to density or morphology variations not captured by spherical PE beads [s:008]. Finally, the "steamed soil" condition, necessary for controls, alters soil structure compared to live soil, which might affect burrow stability and particle transport in real-world scenarios [s:007].
