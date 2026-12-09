---
schema_version: '2.1'
id: PMC-5805137
kind: solved_problem
title: Assembly of functionally integrated human forebrain spheroids
year: 2017
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: fada5fec58e3485fc195cefc46c8e97c8e3db7c537614934aa69edccdd72329f
raw_observation:
  what_was_getting_in_the_way: Human cortical interneurons are born in the ventral forebrain and must
    migrate long distances to the dorsal forebrain over months during fetal development, a process largely
    inaccessible for functional study in humans; directed differentiation and functional maturation of
    cortical interneurons from human pluripotent stem cells had been unreliable [s:003].
  what_changed: The authors generated two separate 3D spheroids — one dorsal (hCS, glutamatergic) and
    one ventral (hSS, GABAergic) — and physically fused them in a conical tube for three days, creating
    a single culture where interneurons could migrate from the subpallial compartment into the pallial
    compartment [s:004][s:021].
  what_moved: Interneurons migrated saltatorily from hSS into hCS with a pattern matching human fetal
    forebrain tissue at gestational weeks 18–20, and after migration they functionally integrated into
    glutamatergic microcircuits, upregulating activity-dependent genes (FOS, GRIP2, IGF1) and increasing
    dendritic branching complexity [s:009][s:013].
one_sentence_insight: By separately patterning dorsal and ventral forebrain spheroids from hPSCs and fusing
  them, you can recapitulate saltatory migration and functional integration of human cortical interneurons
  in a dish [s:002][s:014].
the_trick: Use subdomain-specific differentiation — SMAD inhibition for pallium, WNT/SHH modulation for
  subpallium — to create two modular spheroids that, when fused, recreate the spatial relationship between
  interneuron birthplace and cortical target. This enables migration and integration without rodent feeder
  layers, because the source (subpallium) and destination (pallium) are present simultaneously in a 3D
  environment with the correct molecular gradients [s:005][s:014].
counterfactual: Without separate subdomain patterning and physical assembly, interneurons and glutamatergic
  neurons would remain in isolated compartments, preventing the interregional cell-cell interactions necessary
  for saltatory migration and activity-dependent circuit integration [s:003][s:014].
enabling_conditions:
- Dual SMAD inhibition (dorsomorphin + SB-431542) for dorsal forebrain patterning and WNT/SHH modulation
  for ventral forebrain patterning from the same hPSC starting population [s:019]
- Physical fusion of hCS and hSS spheroids in a conical tube for three days, achieving >95% fusion rate
  [s:021]
- Viral labeling (Dlxi1/2b::eGFP lentivirus) of MGE derivatives 8–10 days before assembly to enable live
  tracking of interneuron migration [s:020][s:021]
- hCS at day 60 to match mid-gestation pallial developmental stage, providing a temporally appropriate
  target for migrating interneurons [s:008]
- CXCR4 signaling pathway intact for chemotaxis-guided saltatory migration, confirmed by AMD3100 antagonist
  sensitivity [s:010][s:030]
problem_structure:
  objects: 'Two independently patterned 3D spheroids derived from human pluripotent stem cells: a dorsal
    forebrain spheroid (hCS) containing glutamatergic projection neurons and a ventral forebrain spheroid
    (hSS) containing GABAergic interneurons, each with region-specific transcription factor codes (EMX1/TBR1
    vs NKX2-1/DLX1).'
  unknown: Whether human cortical interneurons can execute saltatory migration (leading process extension,
    soma swelling, nucleokinesis) from a subpallial source into a pallial target in vitro, and whether
    they achieve activity-dependent functional integration post-migration.
  constraints: Interneurons are born in the ventral forebrain and must traverse to the dorsal forebrain
    — a spatial separation that must be recreated in 3D. Migration requires a chemotactic gradient (CXCR4/CXCL12
    signaling) and physical proximity to the target region. The system must maintain subdomain identity
    (pallial vs subpallial transcriptional programs) through differentiation and fusion. No rodent feeder
    layers are permitted to avoid species-mismatch artifacts.
  objective: Demonstrate that fused hSS-hCS spheroids recapitulate the morphology, directionality, and
    molecular signature of human fetal interneuron migration (gestational weeks 18–20), and that migrated
    interneurons show activity-dependent maturation (upregulation of FOS, GRIP2, IGF1; increased dendritic
    complexity).
  regime: Mid-gestation human forebrain development (hCS at day 60 resembles mid-gestation pallium). In
    vitro 3D spheroid culture over 60–105 days of differentiation plus 4+ weeks post-fusion. Single-cell
    resolution via scRNA-seq (n=11,838 cells at day 105) and live confocal imaging at 15–20 min/frame
    over 8–12 hours [s:006][s:030].
  invariants: Subpallial identity markers (NKX2-1, DLX1, GAD1, GAD67) remain expressed in hSS-derived
    cells throughout differentiation. Glutamatergic identity markers (TBR1, FEZF2, CTIP2) remain expressed
    in hCS neurons. GABAergic neurons retain subtype identity (SST, PVALB) after migration. The saltatory
    migration pattern (leading process extension → soma swelling → nucleokinesis) is conserved between
    in vitro fused spheroids and human fetal tissue [s:005][s:006][s:009].
failed_attempts:
- approach: Whole-brain organoids or spheroids resembling broader brain regions without modular subdomain
    patterning
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Previous methods lacked modularity — you could not combine separately patterned regions
    to study specific interregional interactions, making it impossible to isolate the spatial relationship
    between interneuron birthplace and cortical target [s:014].
  span: s:014
- approach: Adherent 2D cultures and earlier 3D methods for interneuron culture
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: These approaches did not capture saltatory migration — a cyclical movement involving
    leading process extension, soma swelling, and nuclear translocation — because they lacked the 3D spatial
    gradient and physical proximity to a target region required for this mode of movement [s:009].
  span: s:009
- approach: Seeding human interneurons onto rodent cortical cultures or brain slices
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: This introduced species-mismatch artifacts and prevented study of human-specific developmental
    dynamics, confounding whether observed migration patterns were genuinely human or artifacts of the
    rodent substrate [s:014].
  span: s:014
- approach: Directed differentiation of cortical interneurons from hPSCs without subdomain-specific assembly
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Directed differentiation of cortical interneurons from hPSCs had been unreliable, and
    no system existed that could simultaneously present both the source (subpallium) and destination (pallium)
    in a 3D environment, making the critical spatial and temporal conditions for migration unobservable
    [s:003][s:004].
  span: s:003
operator_interface:
  requires:
  - Two or more independently patterned source modules, each committed to a distinct regional identity
    via subdomain-specific signaling
  - Physical proximity or contact condition enabling fusion between modules (>95% fusion rate achievable)
  - A trackable marker system (e.g., fluorescent reporter) on the migrating population to resolve individual
    cell trajectories
  - Sufficient differentiation time (≥60 days) for each module to reach target cell-type maturity before
    assembly
  produces:
  - A fused composite in which cells from one module migrate unidirectionally into the other, recapitulating
    in vivo saltatory migration morphology
  - Activity-dependent transcriptional and morphological maturation of migrated cells, confirmed by upregulation
    of immediate-early genes and increased dendritic complexity
  - A disease-modeling platform where patient-specific mutations can be tested for cell-autonomous migration
    and integration defects
  conflicts_with:
  - Systems requiring microglia, vascular cells, or blood-brain-barrier components (absent from spheroid
    assembly)
  - Assays requiring late-gestation or postnatal circuit maturation beyond mid-gestation developmental
    window
  - High-throughput screening pipelines incompatible with 60–90 day pre-assembly differentiation timeline
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: modular_spatial_reassembly_for_interregional_interaction
  abstract_form: 'Generate two or more independently patterned functional modules, each committed to a
    distinct regional identity via subdomain-specific signaling, then physically fuse them to recreate
    a spatial interface that enables directed migration and activity-dependent integration of cells from
    one module into the other.

    '
  before_state: 'Two or more cell populations exist in separate compartments, each with a distinct regional
    identity established by subdomain-specific differentiation protocols. The populations are functionally
    immature in their target context because the interregional spatial relationship (source-to-target
    geometry) required for directed migration and activity-dependent maturation is absent.

    '
  obstacle: 'The phenomenon of interest (long-range interregional cell migration and subsequent functional
    integration) requires simultaneous presence of both a source population and a target population in
    correct spatial proximity, but each population must first be independently patterned to its correct
    regional identity — a process that cannot be achieved by co-differentiation in a single compartment
    without identity mixing or fate ambiguity.

    '
  transformation: '(1) Pattern each module independently using subdomain-specific signaling pathways (e.g.,
    SMAD inhibition for one identity, WNT/SHH modulation for another) to commit cells to distinct regional
    fates. (2) Verify module identity via marker expression and transcriptomic profiling. (3) Physically
    bring the two modules into contact and allow fusion over a defined window. (4) Track and quantify
    unidirectional migration of cells from one module into the other, and measure activity-dependent maturation
    (transcriptional and morphological) of migrated cells.

    '
  invariant_exploited: 'Regional cell identity is maintained as a stable attractor state under subdomain-specific
    signaling; once committed, cells retain their fate through fusion and migration. The directional migration
    program is an intrinsic property of the source population that is activated by contact with the target
    module''s extracellular environment, not by external chemotactic gradients alone.

    '
  cost_paid: 'Extended differentiation timeline (60–90 days per module before assembly); loss of microglia,
    vascular, and BBB components absent from spheroid culture; imaging limited to 8–12 hour windows per
    session; fusion is stochastic though highly efficient (>95%); long-term (>8 week) circuit stability
    not guaranteed.

    '
  preconditions:
  - Each module must be independently patternable to a distinct regional identity via known subdomain-specific
    signaling pathways
  - Cell populations must express or be transducibly tagged with a trackable marker enabling single-cell
    trajectory resolution
  - The two modules must be physically compatible for fusion (same culture medium, compatible ECM, similar
    size scale)
  - The target module must provide a permissive extracellular environment that activates the intrinsic
    migration program of the source module
  failure_modes:
  - If subdomain patterning is incomplete or ambiguous, cells in the source module may not express the
    correct migration program, yielding no directed movement
  - If fusion fails or is asymmetric, the spatial interface is insufficient to activate unidirectional
    migration
  - If the target module is too immature (insufficient glutamatergic activity), migrated cells fail to
    undergo activity-dependent maturation
  - Absence of microglia and vascular components means neuroimmune and metabolic interactions are not
    recapitulated, potentially underestimating integration defects in disease models
  - Extended culture duration (>8 weeks) may lead to spheroid necrosis in the core, degrading the migration
    assay window
sources:
- id: PMC-5805137
  title: Assembly of functionally integrated human forebrain spheroids
  url: https://doi.org/10.1038/nature22330
solves:
- P-assembly-of-functionally-integrated-human-forebrain-sphe
uses:
- subdomain-specific-modular-assembly
breaks_obstacle:
- inaccessibility-of-long-range-interregional-cell-migration-for-functional-study
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 157717517ef8
  domain_engineer:
    role: eng-15
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 57.78
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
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
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Human cortical interneurons are born in the ventral forebrain (subpallium) and must migrate long distances to the dorsal forebrain (pallium) over months during fetal development, a process largely inaccessible for functional study in humans; directed differentiation and functional maturation of cortical interneurons from human pluripotent stem cells had been unreliable [s:003].
- **What Changed:** The authors generated two separate 3D spheroids — one resembling the dorsal forebrain (hCS, containing glutamatergic neurons) and one resembling the ventral forebrain (hSS, containing GABAergic neurons) — and physically fused them together in a conical tube for three days, creating a single culture where interneurons could migrate from the subpallial compartment into the pallial compartment [s:004][s:021].
- **What Moved:** Interneurons migrated saltatorily from hSS into hCS with a pattern matching human fetal forebrain tissue at gestational weeks 18–20, and after migration they functionally integrated into glutamatergic microcircuits, upregulating activity-dependent genes (FOS, GRIP2, IGF1) and increasing dendritic branching complexity [s:009][s:013].
- **One-Sentence Insight:** By separately patterning dorsal and ventral forebrain spheroids from hPSCs and fusing them, you can recapitulate the saltatory migration and functional integration of human cortical interneurons in a dish — a developmental process previously only observable in fetal tissue [s:002][s:014].
- **The Trick:** Use subdomain-specific differentiation (SMAD inhibition for pallium; WNT/SHH modulation for subpallium) to create two modular spheroids that, when fused, recreate the spatial relationship between interneuron birthplace and cortical target, enabling migration and integration without rodent feeder layers [s:005][s:014].
- **Counterfactual:** Without separate subdomain patterning and physical assembly, interneurons and glutamatergic neurons would remain in isolated compartments, preventing the interregional cell-cell interactions necessary for saltatory migration and activity-dependent circuit integration [s:003][s:014].

## 1. What Was the Problem?

The human cerebral cortex requires precise assembly of glutamatergic neurons (generated in the dorsal forebrain/pallium) and GABAergic interneurons (born in the ventral forebrain/subpallium) [s:003]. During fetal development, interneurons migrate long distances over several months to integrate into cortical circuits, where they undergo activity-dependent maturation [s:003]. Perturbations of this migration and integration process are thought to contribute to neuropsychiatric disorders including epilepsy and autism spectrum disorders [s:003]. However, these critical developmental processes occur mostly in mid-to-late gestation, making them largely inaccessible for functional studies in human tissue [s:003]. Prior to this work, directed differentiation of cortical interneurons from human pluripotent stem cells had been challenging, and no reliable, personalized model existed to study interneuron migration and integration in humans [s:003]. The bottleneck was not just generating GABAergic neurons in vitro, but creating a system where they could migrate toward and functionally integrate with glutamatergic neurons — a spatial and temporal challenge requiring both subdomain-specific patterning and physical assembly [s:004][s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous methods for generating cortical neurons from hPSCs produced either whole-brain organoids or spheroids resembling broader brain regions, but these approaches lacked modularity — you could not combine separately patterned regions to study specific interregional interactions [s:014]. Adherent 2D cultures and earlier 3D methods did not capture the saltatory migration of interneurons, a cyclical movement involving leading process extension, soma swelling, and nuclear translocation (nucleokinesis) that is characteristic of interneuron migration in vivo [s:009]. Some approaches seeded human interneurons onto rodent cortical cultures or brain slices, but this introduced species-mismatch artifacts and prevented study of human-specific developmental dynamics [s:014]. The fundamental problem was that interneuron migration requires a spatial gradient and physical proximity to a target region — you need both the source (subpallium) and the destination (pallium) present simultaneously in a 3D environment [s:004][s:008]. Without separate, independently patterned spheroids that could be physically assembled, the spatial relationship between interneuron birthplace and cortical target could not be recreated in vitro [s:014].

## 3. What Solution Worked

The authors developed a two-spheroid assembly strategy: they generated human cortical spheroids (hCS) containing glutamatergic neurons by dual SMAD inhibition, and human subpallium spheroids (hSS) containing GABAergic neurons by exposing early spheroids to WNT and SHH pathway modulators plus FGF2 and EGF [s:005][s:019]. At day 25 of hSS differentiation, NKX2-1 was strongly induced with high FOXG1 and downregulated EMX1, confirming subpallial fate [s:005]. By day 60, hSS showed strong GABA and GAD67 expression in neurons [s:005]. Single-cell transcriptomics at day 105 confirmed distinct subdomains: hCS contained glutamatergic neurons expressing cortical layer markers (TBR1, FEZF2, CTIP2), while hSS contained GABAergic cells expressing DLX1, GAD1, SLC32A1, and interneuron subtype markers (SST, PVALB) [s:006]. To model migration, the authors placed hCS and hSS adjacent to each other in a conical tube for three days, allowing fusion [s:008][s:021]. They used viral labeling (Dlxi1/2b::eGFP lentivirus) to track interneuron movement, observing progressive unidirectional migration from hSS into hCS over multiple weeks [s:008]. Interneurons moved in a saltatory pattern with leading process extension and nucleokinesis, matching the morphology observed in human fetal forebrain tissue at gestational weeks 18 and 20 [s:009]. After migration, interneurons showed increased dendritic complexity and upregulated activity-dependent genes, indicating functional integration into the glutamatergic network [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Subdomain-specific differentiation:** hPSCs were lifted with dispase and cultured in suspension with dual SMAD inhibitors (dorsomorphin 5 μM, SB-431542 10 μM) and ROCK inhibitor (Y-27632 10 μM) for neural induction [s:019]. For hCS, growth factors EGF and FGF2 (20 ng/ml each) were added from day 6 to day 24 [s:019]. For hSS, additional WNT and SHH pathway modulators were added during the first 23 days [s:019].

2. **Verification of subdomain identity:** At day 25, hSS showed strong NKX2-1 induction, high FOXG1, and downregulated EMX1 (pallial marker), confirming subpallial fate [s:005]. By day 60, hSS neurons expressed GABA and GAD67 [s:005]. Single-cell RNA-seq at day 105 (n=11,838 cells) confirmed hCS contained glutamatergic neurons with cortical layer markers and hSS contained GABAergic neurons with interneuron subtype markers [s:006].

3. **Functional validation of hSS:** Seven days of allopregnanolone (GABAA receptor agonist) exposure combined with three days of retinoic acid significantly increased spontaneous calcium spike frequency in hSS without altering subpallial fate or GABAergic subtype identity [s:007]. Array tomography confirmed presynaptic protein synapsin-1 and vesicular GABA transporter VGAT expression [s:007]. Whole-cell patch clamping showed ~75% of hSS neurons generated action potentials and ~60% exhibited spontaneous inhibitory postsynaptic currents [s:007].

4. **Spheroid assembly and fusion:** hCS (day 60, resembling mid-gestation pallium) and hSS were placed adjacent in a 1.5 ml microcentrifuge tube for three days [s:008][s:021]. More than 95% of spheroid pairs fused during this period [s:021]. Viral labeling with Dlxi1/2b::eGFP lentivirus (infecting MGE derivatives) was performed 8–10 days before assembly [s:020][s:021].

5. **Live imaging of migration:** Fused hSS-hCS were imaged for 8–12 hours at 15–20 min/frame using confocal microscopy (Leica SP8) at depths of 50–150 μm [s:030]. Dlxi1/2b::eGFP+ cells showed progressive unidirectional movement from hSS into hCS [s:008]. Interneurons moved saltatorily: leading process extension, soma swelling, and nuclear translocation (nucleokinesis) [s:009]. The ratio of leading process length to soma diameter in hSS-derived interneurons was almost double that in mouse interneurons [s:009].

6. **Validation against human fetal tissue:** Dlxi1/2b::eGFP-labeled cells in human forebrain tissue (gestational weeks 18 and 20) co-expressed GABA and NKX2-1 and displayed similar morphology and saltatory migration patterns as cells in fused hSS-hCS [s:009].

7. **Pharmacological manipulation:** CXCR4 receptor antagonist AMD3100 (100 nM) significantly reduced saltation frequency, saltation length, and speed when mobile, and changed path directness [s:010][s:030]. This confirmed the biological relevance of the migration observed.

8. **Disease modeling — Timothy syndrome:** hSS and hCS were generated from hiPSCs of 3 Timothy syndrome patients carrying the CACNA1C p.G406R mutation [s:011]. Calcium imaging showed increased residual calcium following depolarization in TS neurons compared to controls [s:011]. TS interneurons displayed abnormal migratory saltations — they moved more frequently but less efficiently [s:015]. This migration defect was rescued by pharmacological manipulation of L-type calcium channels [s:015].

9. **Transcriptional changes after migration:** Single-cell RNA-seq of Dlxi1/2b::eGFP+ cells at 4 weeks post-assembly showed that migrated cells (clusters B and C) downregulated the subpallial marker PBX3 and upregulated genes associated with interneuron migration (ERBB4, NNAT, MALAT1, SOX11, NXPH1) and activity-dependent maturation (FOS, GRIP2, IGF1, RASD1, TCF4) [s:013]. Migrated cells also increased dendritic branching complexity compared to cells remaining in hSS [s:013].

## 5. Concrete Walkthrough / Core Equation

Let's verify a simple algebraic identity from the calcium imaging quantification method described in the paper. The authors calculate residual calcium following high-KCl depolarization using the formula: (C – A)/(B – A), where A is baseline calcium, B is peak calcium elevation, and C is the plateau calcium level [s:035]. This ratio quantifies the fraction of peak calcium that remains elevated at plateau — a measure of calcium channel gain-of-function in Timothy syndrome neurons.

```python
# [d:toy_check]
import numpy as np

# Simulate calcium trace: baseline, peak, plateau
A = 1.0  # baseline calcium level
B = 5.0  # peak calcium elevation
C = 3.5  # plateau calcium level (residual)

# Calculate residual calcium ratio as per paper formula
residual_ratio = (C - A) / (B - A)

# Verify the formula gives expected result
# For normal neurons: C close to A, so ratio near 0
# For TS neurons: C elevated, so ratio higher
assert np.isclose(residual_ratio, 0.625), f"Expected 0.625, got {residual_ratio}"

# Test edge case: no residual calcium (C = A)
C_normal = 1.0
ratio_normal = (C_normal - A) / (B - A)
assert np.isclose(ratio_normal, 0.0), f"Expected 0.0, got {ratio_normal}"

# Test edge case: plateau equals peak (C = B)
C_full = 5.0
ratio_full = (C_full - A) / (B - A)
assert np.isclose(ratio_full, 1.0), f"Expected 1.0, got {ratio_full}"

print(f"Residual calcium ratio: {residual_ratio:.3f}")
print("Formula verification passed: (C - A)/(B - A) correctly quantifies residual calcium")
```

This formula is exact and deterministic — it simply measures what fraction of the calcium transient remains at plateau relative to the full peak amplitude [s:035]. In Timothy syndrome neurons with gain-of-function CACNA1C mutations, the plateau calcium level C is elevated, yielding a higher residual ratio compared to control neurons [s:011].

## 6. Verification & Where It Breaks

**Verification of migration fidelity:** The authors validated that interneuron migration in fused hSS-hCS recapitulates human fetal development by comparing Dlxi1/2b::eGFP+ cell morphology and saltatory movement patterns in vitro versus human forebrain tissue at gestational weeks 18 and 20 [s:009]. Both showed similar leading process extension, soma swelling, and nucleokinesis [s:009]. The migration was specific to fused hSS-hCS — minimal movement occurred from hCS into hSS or from hSS into hSS in fused pairs, confirming unidirectional interneuron migration [s:008].

**Functional integration evidence:** After migration, interneurons showed transcriptional changes consistent with activity-dependent maturation: upregulation of FOS (immediate early gene), GRIP2 (AMPA receptor trafficking regulator), and IGF1 [s:013]. Dendritic branching complexity increased in migrated cells compared to cells remaining in hSS [s:013]. Array tomography of hSS showed presynaptic synapsin-1 and vesicular GABA transporter VGAT expression, indicating synaptogenesis capacity [s:007].

**Disease modeling validation:** Timothy syndrome interneurons displayed a cell-autonomous migration defect — they moved more frequently but less efficiently — and this defect was rescued by pharmacological manipulation of L-type calcium channels [s:015]. This rescue confirms the defect is mediated by CACNA1C gain-of-function rather than secondary effects [s:015].

**Where it breaks:** The system models mid-gestation development (hCS at day 60 resembles mid-gestation pallium) [s:008], so late-gestation circuit maturation and critical-period plasticity are not captured [s:003]. The spheroids contain astrocytes but lack microglia and vascular cells, so neuroimmune interactions and blood-brain barrier dynamics are absent [s:006][s:014]. Single-cell transcriptomics at day 105 showed distinct subdomains but did not track long-term (>8 weeks) circuit stability or synaptic refinement [s:006][s:013]. The migration assay captures 8–12 hours of imaging [s:030], but interneuron migration in vivo occurs over days to weeks, so long-range navigation and target selection are not fully modeled [s:030]. Finally, while the system enables personalized disease modeling, it requires 60–90 days of differentiation before assembly [s:021], limiting rapid high-throughput screening [s:014].
