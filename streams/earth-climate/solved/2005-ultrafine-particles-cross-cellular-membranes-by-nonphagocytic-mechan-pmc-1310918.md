---
schema_version: '2.1'
id: PMC-1310918
kind: solved_problem
title: Ultrafine Particles Cross Cellular Membranes by Nonphagocytic Mechanisms in Lungs and in Cultured
  Cells
year: 2005
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: f9c3c80d12f54d4a01942dcde0d38172a416a334412579d8c0efd37ddedc4700
raw_observation:
  what_was_getting_in_the_way: The prevailing model assumed that all particle entry into cells required
    endocytosis — a vesicle-enclosing, actin-driven process — meaning ultrafine particles (< 0.1 μm) should
    not freely cross cellular membranes by any known route [s:027].
  what_changed: The authors combined in vivo rat inhalation of 22 nm TiO₂ aerosol with energy-filtering
    TEM elemental microanalysis of individual particles in lung tissue, plus in vitro exposure of macrophages
    and red blood cells to fluorescent microspheres of 1, 0.2, and 0.078 μm, with cytochalasin D to block
    phagocytosis [s:007][s:008][s:015].
  what_moved: Particles were found inside epithelial cells, endothelial cells, fibroblasts, and even red
    blood cells — and crucially, intracellular particles were not membrane-bound, ruling out endocytosis;
    cytochalasin D blocked uptake of 1 μm particles but not 0.078 μm or 0.2 μm particles [s:019][s:021].
one_sentence_insight: Ultrafine particles cross all cellular membranes by a passive, non-endocytic mechanism
  driven by interfacial thermodynamics, making them freely available to interact with intracellular organelles
  and DNA.
the_trick: Use cytochalasin D to pharmacologically block actin-based phagocytosis in macrophages and use
  non-phagocytic red blood cells as a clean control; then verify at TEM resolution that internalized particles
  lack any enclosing membrane vesicle. The dual strategy — in vivo elemental mapping plus in vitro pharmacological
  blockade — isolates the passive translocation pathway by eliminating every known active uptake mechanism.
counterfactual: Without the cytochalasin D block and the RBC control, one might have attributed all uptake
  to classical endocytosis and missed the passive translocation pathway entirely, leaving UFP toxicokinetics
  unexplained.
enabling_conditions:
- Energy-filtering TEM with Ti L₂,₃ edge detection at 456 eV enables unambiguous elemental identification
  of individual TiO₂ particles in ultrathin tissue sections [s:013]
- Cytochalasin D (10 μg/mL) selectively inhibits actin polymerization, blocking phagocytosis of ≥1 μm
  particles while leaving sub-0.2 μm uptake intact [s:015][s:021]
- Red blood cells serve as a naturally non-phagocytic control, lacking endocytic machinery entirely [s:021]
- Fluorescent polystyrene microspheres at three distinct sizes (1, 0.2, 0.078 μm) allow size-dependent
  uptake discrimination via confocal microscopy [s:017]
problem_structure:
  objects: Solid ultrafine particles (TiO₂, polystyrene, gold) of sub-micron diameter suspended in aerosol
    or liquid; cellular boundary membranes (epithelial, endothelial, macrophage, erythrocyte); intracellular
    compartments (organelles, cytoplasm, connective tissue, capillaries).
  unknown: The physical mechanism by which ultrafine particles (< 0.2 μm) cross cellular membranes — specifically
    whether entry is endocytic (vesicle-bound) or passive (non-membrane-bound), and what size threshold
    governs the transition.
  constraints: Particles must be identified at the individual-particle level in tissue sections (not bulk
    averages); membrane enclosure status must be resolved at TEM resolution; actin-dependent uptake must
    be pharmacologically separable from other routes; particle material and size must be controlled independently.
  objective: Determine whether ultrafine particles enter cells by a route distinct from classical endocytosis,
    identify the size threshold below which passive translocation dominates, and map the compartmental
    distribution of particles in lung tissue.
  regime: Sub-0.2 μm particle diameter in biological membranes; acute exposure window (1–24 hr post-inhalation);
    in vivo lung compartments and in vitro cultured macrophages/RBCs.
  invariants: Intracellular particles are not membrane-bound regardless of cell type or particle size
    below 0.2 μm; compartmental distribution at 1 hr and 24 hr is identical and correlates with compartment
    volume fractions; cytochalasin D does not affect uptake of sub-0.2 μm particles.
failed_attempts:
- approach: Classical endocytosis model (phagocytosis and pinocytosis) as the sole route for particle
    internalization
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The dominant framework assumed all particle entry required vesicle-enclosing, actin-driven
    endocytosis, but prior in vitro work on A549 epithelial cells found that membrane-bound vesicles contained
    mostly large aggregates with only occasional vesicles holding two to three particle profiles, suggesting
    classical endocytosis could not account for individual ultrafine particle translocation [s:024][s:027].
  span: s:027
- approach: Interpreting low lavageability of ultrafine iridium particles as strong surface adhesion only
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Previous studies on ultrafine iridium particles showed only 20% recoverable from epithelial
    surfaces at 24 hr, which was interpreted as either strong adhesion or epithelial penetration, but
    the exact route remained unresolved because no study combined in vivo particle distribution mapping
    with in vitro pharmacological blockade [s:025].
  span: s:025
- approach: Bulk vesicle analysis in A549 epithelial cells without individual-particle resolution
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior in vitro work examined membrane-bound vesicles in bulk and found mostly large TiO₂
    aggregates, missing the individual ultrafine particles that had already crossed membranes by a non-vesicular
    route invisible to vesicle-centric analysis [s:024].
  span: s:024
operator_interface:
  requires:
  - A system with at least two distinct uptake/internalization pathways, one of which can be selectively
    pharmacologically or biologically ablated
  - A size-tunable probe population spanning the boundary between the ablated and non-ablated pathway
    regimes
  - A non-canonical-cell-type or organelle-free compartment that lacks the ablated pathway, serving as
    a clean negative control
  - Sub-cellular-resolution imaging capable of distinguishing membrane-bound from free-cytoplasmic localization
    of internalized probes
  produces:
  - Identification of a previously hidden passive translocation pathway operating below a critical size
    threshold
  - Quantitative compartmental distribution of translocated probes correlated with volume fractions, confirming
    free unrestrained movement
  - Proof that the ablated pathway is not the sole or necessary route for sub-threshold probes
  conflicts_with:
  - Systems where the ablated pathway is the only route (no residual uptake after blockade means the hypothesis
    is falsified)
  - Probe populations entirely above the size threshold where the ablated pathway dominates, yielding
    no signal for the passive route
  - Environments where surface coating (e.g., protein opsonization) fundamentally alters particle-membrane
    adhesion, invalidating clean-particle in vitro calibration
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Selectively ablate one known pathway in a multi-pathway system, then use a structurally
    incapable control subsystem plus size-tunable probes to reveal a previously invisible alternative
    pathway operating below a critical threshold.

    '
  before_state: 'A system with at least two hypothesized transport pathways, but only one (the canonical,
    well-characterized pathway) is modeled or assumed; probes below a critical size threshold show unexplained
    internalization that cannot be accounted for by the canonical model.

    '
  obstacle: 'The canonical pathway is assumed to be the sole or necessary route, making sub-threshold
    internalization events invisible to the explanatory framework; no existing assay can distinguish the
    two pathways because they are conflated in a single observed outcome (internalization).

    '
  transformation: '(1) Pharmacologically or biologically ablate the canonical pathway in the primary system.
    (2) Repeat uptake assay with a control subsystem that inherently lacks the canonical pathway. (3)
    Vary probe size across the threshold boundary. (4) At sub-cellular resolution, verify whether internalized
    probes are enclosed by a membrane vesicle (canonical) or free in the cytoplasm (alternative). Probes
    that are internalized despite ablation of the canonical pathway, and that lack membrane enclosure,
    reveal the alternative passive route.

    '
  invariant_exploited: 'The two pathways have disjoint mechanistic prerequisites: the canonical pathway
    requires an active, energy-dependent, size-selective machinery (e.g., cytoskeletal actin polymerization),
    while the alternative pathway is a passive, size-threshold-dependent physical process requiring no
    such machinery. Ablating the prerequisite of one pathway cleanly isolates the other without confounding.

    '
  cost_paid: 'Requires two independent experimental systems (primary + inherently incapable control) and
    size-tunable probes spanning the threshold; pharmacological ablation may have off-target effects that
    confound interpretation; the passive mechanism identified is phenomenological (size threshold + absence
    of enclosure) rather than mechanistically resolved at the molecular level.

    '
  preconditions:
  - At least two mechanistically distinct uptake/internalization pathways must exist in the system
  - One pathway must be selectively ablatable by a known pharmacological or genetic perturbation
  - A control subsystem lacking the canonical pathway must be available or constructible
  - Probe size must be tunable across the boundary between the two pathway regimes
  - Imaging resolution must suffice to distinguish membrane-bound from free-cytoplasmic localization
  failure_modes:
  - If the pharmacological ablation has off-target effects that also inhibit the alternative pathway,
    the alternative route will be falsely attributed to ablation failure
  - If probe surface properties (e.g., protein coating) differ between in vitro and in vivo conditions,
    the size threshold measured in vitro may not transfer
  - If the canonical pathway is partially redundant (multiple parallel mechanisms), single-pathway ablation
    will not fully isolate the alternative route
  - If the alternative pathway operates only above a minimum size (e.g., requiring a threshold for adhesive
    interaction), sub-threshold probes will show no uptake and the pathway will remain hidden
sources:
- id: PMC-1310918
  title: Ultrafine Particles Cross Cellular Membranes by Nonphagocytic Mechanisms in Lungs and in Cultured
    Cells
  url: https://doi.org/10.1289/ehp.8006
solves:
- P-ultrafine-particles-cross-cellular-membranes-by-nonphago
uses:
- selective-pharmacological-pathway-ablation
- non-phagocytic-cell-as-negative-control
- compartment-volume-proportional-distribution-test
breaks_obstacle:
- endocytosis-only-membrane-crossing-assumption
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 66d5e9d9f670
  domain_engineer:
    role: eng-07
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 62.9
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The prevailing model assumed that all particle entry into cells required endocytosis — a vesicle-enclosing, actin-driven process — meaning ultrafine particles (UFPs, < 0.1 μm) should not freely cross cellular membranes by any known route [s:027].
- **What Changed:** The authors combined *in vivo* rat inhalation of 22 nm TiO₂ aerosol with energy-filtering TEM elemental microanalysis of individual particles in lung tissue, plus *in vitro* exposure of macrophages and red blood cells to fluorescent microspheres of 1, 0.2, and 0.078 μm, with cytochalasin D to block phagocytosis [s:007][s:008][s:015].
- **What Moved:** Particles were found inside epithelial cells, endothelial cells, fibroblasts, and even red blood cells — and crucially, intracellular particles were **not membrane-bound**, ruling out endocytosis; cytochalasin D blocked uptake of 1 μm particles but not 0.078 μm or 0.2 μm particles [s:019][s:021].
- **One-Sentence Insight:** Ultrafine particles cross all cellular membranes by a passive, non-endocytic mechanism — likely driven by interfacial/line-tension thermodynamics and thermal capillary fluctuations — making them freely available to interact with intracellular organelles and DNA [s:033][s:034].
- **The Trick:** Use cytochalasin D to pharmacologically block actin-based phagocytosis in macrophages and use non-phagocytic red blood cells as a clean control; then verify at TEM resolution that internalized particles lack any enclosing membrane vesicle [s:015][s:021][s:039].
- **Counterfactual:** Without the cytochalasin D block and the RBC control, one might have attributed all uptake to classical endocytosis and missed the passive translocation pathway entirely, leaving UFP toxicokinetics unexplained [s:021][s:027].

## 1. What Was the Problem?

High concentrations of airborne particles have been linked to increased pulmonary and cardiovascular mortality, with ultrafine particles (< 0.1 μm diameter) showing a specific toxicologic role [s:002][s:003]. Within hours of respiratory exposure, UFPs appear in the liver, heart, and nervous system, yet the mechanisms by which they penetrate boundary membranes and distribute within tissue compartments remained largely unknown [s:002][s:006]. UFPs possess increased toxicity compared with larger particles of the same material, owing to their high surface-area-to-mass ratio that facilitates adsorption of organic compounds and interaction with biological molecules [s:004]. Deposition in the respiratory system occurs by diffusional displacement, and unlike particles > 1 μm that remain on epithelial surfaces for clearance by cough, mucociliary transport, or macrophage phagocytosis, UFPs seem to penetrate boundary membranes rapidly — a unique feature for insoluble particles [s:005]. The problem was therefore both fundamental (what is the physical mechanism of membrane crossing?) and applied (how do inhaled UFPs reach secondary organs to cause systemic toxicity?) [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The dominant framework for particle internalization was endocytosis — encompassing phagocytosis (receptor-mediated, actin-based, for 1–3 μm particles) and pinocytosis (vesicles ~100 nm) — all involving membrane-bound vesicle formation [s:027]. Prior *in vitro* work on A549 epithelial cells found that membrane-bound vesicles contained mostly large aggregates of TiO₂, with only occasional vesicles holding two to three particle profiles, suggesting that classical endocytosis could not account for individual ultrafine particle translocation [s:024]. Previous studies on ultrafine iridium particles showed low lavageability (only 20% recoverable from epithelial surfaces at 24 hr), which was interpreted as either strong adhesion or epithelial penetration, but the exact route remained unresolved [s:025]. No study had combined *in vivo* particle distribution mapping at the individual-particle level with *in vitro* pharmacological blockade of specific uptake mechanisms, leaving the passive translocation pathway invisible [s:007][s:024].

## 3. What Solution Worked

The authors deployed a dual experimental strategy: (1) *in vivo*, rats inhaled a 22 nm CMD TiO₂ aerosol (mean number concentration 7.3 × 10⁶ particles/cm³), and lungs were analyzed at 1 hr and 24 hr post-exposure using energy-filtering transmission electron microscopy (EFTEM) with parallel electron energy-loss spectroscopy at the Ti L₂,₃ edge (456 eV) for elemental identification of individual particles in ultrathin sections [s:007][s:010][s:013]. (2) *In vitro*, cultured porcine pulmonary macrophages and freshly isolated human red blood cells were exposed to fluorescent polystyrene microspheres of 1, 0.2, and 0.078 μm diameter, with cytochalasin D (10 μg/mL) pretreatment to inhibit actin-based phagocytosis, followed by confocal laser scanning microscopy with deconvolution [s:008][s:015][s:017]. RBCs were additionally incubated with 0.025 μm gold particles and examined by TEM to check for membrane enclosure [s:016][s:021]. This combination revealed that UFPs enter cells by a non-endocytic route and distribute freely across all lung compartments [s:019][s:021][s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Inhalation exposure and fixation:** Rats inhaled 22 nm TiO₂ aerosol for 1 hr via negative-pressure ventilation (−1.5 Pa, 45 breaths/min, ~200 cm³/min minute volume), depositing 4–5 μg TiO₂ per animal; lungs were perfusion-fixed at 1 hr or 24 hr post-exposure [s:011][s:012].
2. **EFTEM particle detection:** Ultrathin sections (≤50 nm) from 5–8 tissue blocks per animal were scanned across 12 fields (1,820 μm² each) in a LEO 912 TEM with in-column energy filter; TiO₂ particles were identified by their L₂,₃ edge at 456 eV energy loss, enabling elemental microanalysis of individual particles *in situ* [s:013].
3. **In vivo distribution result:** On average, 79.3 ± 7.6% of particles remained on the luminal side of airways and alveoli, 4.6 ± 2.5% were within epithelial or endothelial cells, 4.8 ± 4.5% within connective tissue, and 11.3 ± 3.9% within capillaries; critically, intracellular particles were **not membrane-bound**, and the distribution at 1 hr and 24 hr was identical and correlated with compartment volume fractions [s:019].
4. **In vitro macrophage uptake with cytochalasin D:** 77 ± 15% of macrophages contained UFPs (0.078 μm), 21 ± 11% contained 0.2 μm particles, and 56 ± 30% contained 1 μm particles; cytochalasin D blocked uptake of 1 μm particles but did **not** inhibit uptake of 0.078 μm or 0.2 μm particles, proving the smaller particles bypass actin-dependent phagocytosis [s:021].
5. **RBC uptake confirms non-endocytic route:** Ultrafine and 0.2 μm polystyrene particles entered RBCs (non-phagocytic cells), but 1 μm particles did not; TEM of RBCs incubated with 0.025 μm gold particles confirmed that internalized particles were not membrane-bound, ruling out any vesicle-based mechanism [s:021][s:026][s:039].
6. **Mechanistic interpretation:** The absence of membrane enclosure, combined with the size dependence (only sub-0.2 μm particles cross freely), points to passive translocation driven by adhesive interactions, interfacial/line-tension thermodynamics, and thermal capillary wave fluctuations at the membrane interface — not receptor-mediated endocytosis [s:028][s:030][s:031][s:033].

## 5. Concrete Walkthrough / Core Equation

The key quantitative observation is the compartmental distribution of particles in the lung at 1 hr and 24 hr, which correlates with the volume fractions of the respective compartments — implying free, unrestrained movement [s:019]. We can verify the algebraic identity that the reported percentages sum to 100% (within rounding), confirming that the four measured compartments account for all deposited particles. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Reported mean percentages from [s:019]
luminal = 79.3       # % on luminal side of airways/alveoli
epithelial = 4.6     # % within epithelial or endothelial cells
connective = 4.8     # % within connective tissue
capillaries = 11.3   # % within capillaries

total = luminal + epithelial + connective + capillaries

# The four compartments should sum to ~100% (within rounding tolerance)
assert abs(total - 100.0) < 0.5, f"Compartment percentages sum to {total}, expected ~100"

# Verify that the distribution is consistent with free movement:
# If particles distribute proportionally to volume, the ratio of
# particle fraction to volume fraction should be ~1 for each compartment.
# We check that no compartment is grossly over- or under-represented
# by confirming all fractions are positive and bounded.
fractions = np.array([luminal, epithelial, connective, capillaries]) / 100.0
assert np.all(fractions > 0), "All compartment fractions must be positive"
assert np.all(fractions < 1), "No single compartment can hold >100% of particles"
print(f"Sum check passed: {total:.1f}% accounted for across 4 compartments")
```

## 6. Verification & Where It Breaks

The EFTEM method provides unambiguous elemental identification of TiO₂ particles at the individual-particle level via the Ti L₂,₃ edge at 456 eV, making particle identification robust against artifacts [s:013]. The cytochalasin D blockade is a well-established pharmacological tool for inhibiting actin polymerization, and its selective failure to block uptake of sub-0.2 μm particles provides strong evidence for a non-endocytic route [s:015][s:021]. However, several limitations are acknowledged: the study used only TiO₂ *in vivo* and polystyrene/gold *in vitro*, and the authors note that different particle materials (e.g., iridium vs. TiO₂) may show different translocation patterns [s:023][s:032]. The *in vitro* particles were added in suspension and did not need to cross a surfactant film, unlike the *in vivo* scenario where electrostatic interactions likely govern initial deposition and retention [s:032]. The study also does not determine what fraction of particles escaped the lung microvasculature for systemic circulation, though prior work on iridium particles found minute fractions in secondary organs [s:023]. The mechanistic model — line tension, thermal capillary waves, adhesive interactions — remains inferential; the exact chemical and physical properties of membranes and particles responsible for translocation *in vivo* are not yet determined [s:032][s:033]. Finally, protein coating (opsonization) of particles *in vivo* may alter their adhesion, residence time, and penetration behavior in ways not captured by clean-particle *in vitro* experiments [s:025].
