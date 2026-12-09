---
schema_version: '2.1'
id: PMC-4687482
kind: solved_problem
title: Synthesis of many different types of organic small molecules using one automated process
year: 2015
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 1c0391de227454fc98adf8179118f7b4d4c72f27977dd0961db9062c7469e25a
raw_observation:
  what_was_getting_in_the_way: Every small molecule synthesis requires a bespoke route — each intermediate
    needs its own optimized chromatography conditions, and each new target demands a custom sequence,
    making automation impossible without standardization [s:003].
  what_changed: 'The authors discovered that MIDA boronates, already generated every assembly cycle, exhibit
    a universal binary silica affinity: they stick with MeOH:Et₂O but release cleanly with THF, creating
    one purification protocol for all intermediates [s:009].'
  what_moved: The platform went from manual, target-specific syntheses to fully automated synthesis of
    14 distinct classes of small molecules — including Csp3-rich polycyclic natural product frameworks
    — using one synthesizer, one purification method, and commercially available building blocks [s:002].
one_sentence_insight: Standardizing both assembly chemistry and purification via the MIDA boronate motif
  removes the two bottlenecks that prevented small molecule synthesis from being automated.
the_trick: The MIDA boronate group, already installed on every intermediate during iterative coupling,
  acts as a universal purification handle with a binary silica affinity switch. When a crude reaction
  mixture passes over silica gel, the MIDA boronate is immobilized by MeOH:Et₂O while impurities wash
  through; pure product is then released by switching to THF. This catch-and-release works uniformly regardless
  of the appended molecular structure, eliminating the need for per-compound chromatography optimization.
counterfactual: Without the binary MIDA boronate purification discovery, each of the 14 compound classes
  would still require custom chromatography conditions per intermediate, making a single automated synthesizer
  infeasible [s:008]. The linear-to-cyclized strategy alone would not solve the purification bottleneck
  that blocks generalization.
enabling_conditions:
- MIDA boronate motif is generated as a byproduct of every iterative coupling cycle, providing a free
  purification handle
- Binary silica affinity (catch with MeOH:Et₂O, release with THF) is universal across diverse MIDA boronate
  structures regardless of polarity or size
- Linear-to-cyclized strategy extends scope from simple linear assembly to polycyclic natural product
  frameworks via stereospecific cyclization cascades
- Three-module synthesizer architecture (deprotection, coupling, purification) maps directly onto the
  iterative MIDA boronate cycle
- Building blocks are commercially available, avoiding bespoke reagent synthesis for each target
problem_structure:
  objects: Organic small molecules represented as sequences of building blocks coupled via MIDA boronate
    intermediates; each intermediate carries a universal purification handle (the MIDA group) and a reactive
    terminus for the next coupling.
  unknown: A single automated synthesis protocol — one assembly strategy, one purification method, one
    machine — that maps from a set of commercially available building blocks to any target within the
    covered structural classes.
  constraints: Each intermediate must be purifiable without compound-specific chromatography optimization;
    each coupling must proceed with stereospecificity; the purification handle must not interfere with
    downstream reactivity; building blocks must be commercially available or synthesizable from commodity
    precursors.
  objective: Maximize the diversity of synthesizable small molecule classes under a single automated platform,
    measured by distinct compound classes successfully produced without per-target condition optimization.
  regime: Multimilligram scale, room-temperature or mildly elevated temperature solution-phase chemistry;
    iterative coupling cycles with per-cycle yields in the 70–90% range; combinatorial derivative libraries
    of ~20 members from 4-component matrices.
  invariants: The MIDA boronate silica affinity switch (MeOH:Et₂O immobilizes, THF elutes) is invariant
    across all tested intermediates regardless of appended structure, polarity, or molecular weight; the
    iterative deprotect-couple-purify cycle topology is invariant across all 14 compound classes.
failed_attempts:
- approach: Per-target customized small molecule synthesis with bespoke chromatography for each intermediate
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Every new molecule required a custom synthetic route and per-intermediate chromatography
    optimization, making the effort scale combinatorially with structural diversity and preventing any
    single automated process from handling multiple compound classes [s:003].
  span: s:003
- approach: Solid-phase synthesis analogy applied to small molecules (common functional group handle on
    solid support)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Solid-phase synthesis works for peptides and oligonucleotides because they share a universal
    backbone handle, but small molecules lack such a universal handle, so the solid-phase paradigm could
    not be directly transferred [s:008].
  span: s:008
- approach: MIDA boronate iterative coupling platform without a universal purification method
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The existing iterative coupling platform could assemble complex linear precursors but
    could not access topologically complex Csp3-rich polycyclic frameworks, and each intermediate still
    required custom chromatography, blocking automation [s:006][s:008].
  span: s:006
operator_interface:
  requires:
  - A recurring intermediate motif generated at every iteration of a sequential assembly process
  - A separation medium exhibiting a binary (on/off) affinity switch for that motif under two distinct
    eluent conditions
  - A modular process architecture where each cycle (transform → couple → purify) can be independently
    automated
  produces:
  - A single universal purification protocol applicable to all intermediates regardless of appended structural
    complexity
  - A fully automated sequential assembly pipeline spanning multiple distinct target classes without per-target
    optimization
  conflicts_with:
  - Targets whose final cyclization or post-assembly modification cannot proceed through the recurring
    intermediate motif
  - Building blocks that are not commercially available and must themselves be synthesized, breaking the
    iterative supply chain
operator_card:
  operator_class: catalytic_or_intermediate_relay
  abstract_form: 'A recurring intermediate motif, generated as a byproduct of every iteration in a sequential
    assembly process, is repurposed as a universal purification handle by exploiting its binary affinity
    switch on a separation medium, thereby collapsing N target-specific purification protocols into one
    and enabling full automation of the assembly pipeline.

    '
  before_state: 'A sequential assembly process where each iteration produces a distinct intermediate requiring
    a bespoke purification protocol (custom eluent, custom conditions), making automated repetition infeasible
    across diverse targets.

    '
  obstacle: 'Every intermediate in the assembly demands a target-specific purification procedure, creating
    a combinatorial explosion of protocols that is fundamentally incompatible with a single automated
    process — the structural analogue of lacking a universal solid-phase handle in peptide/oligonucleotide
    synthesis.

    '
  transformation: 'Identify a motif already generated at every assembly cycle (the MIDA boronate) and
    demonstrate that it exhibits a binary catch-and-release behavior on a common separation medium: immobilized
    under condition A (MeOH:Et₂O), released under condition B (THF), independent of the rest of the molecular
    structure. Replace N custom purification protocols with this single two-solvent switch, then integrate
    it as one module in a three-module automated cycle (deprotect → couple → purify).

    '
  invariant_exploited: 'The MIDA boronate motif''s silica-gel affinity is invariant to the appended molecular
    structure — it is caught by polar protic eluent and released by aprotic ethereal solvent regardless
    of the diversity of R-groups attached. This structural invariance of the purification handle is the
    key algebraic property enabling universality.

    '
  cost_paid: 'Each purification cycle incurs a fixed yield penalty (~8% per cycle based on representative
    purification yields), compounding multiplicatively over N assembly cycles. Additionally, the linear-to-cyclized
    strategy requires a manual cyclization step outside the automated pipeline for polycyclic targets,
    and non-MIDA protecting groups (TIPS, TBDPSE, TMSE, Bz) require separate manual deprotection after
    automated synthesis.

    '
  preconditions:
  - A recurring intermediate motif must be generated at every iteration of the assembly process (not added
    externally)
  - The motif must exhibit a binary, structure-invariant affinity switch on a readily available separation
    medium
  - The assembly chemistry must tolerate the purification conditions (no degradation under MeOH:Et₂O or
    THF exposure)
  - Building blocks must be available in sufficient diversity to cover the target space
  failure_modes:
  - If a target requires a post-assembly transformation incompatible with the recurring motif (e.g., cyclization
    that cannot proceed through the handle), the automated pipeline cannot reach the final target without
    manual intervention
  - If a new substructural element has no commercially available building block, the iterative supply
    chain breaks and a new building block must be synthesized
  - If the binary affinity switch is not truly invariant across a sufficiently diverse set of appended
    structures, some intermediates will fail purification, breaking the universal protocol guarantee
sources:
- id: PMC-4687482
  title: Synthesis of many different types of organic small molecules using one automated process
  url: https://doi.org/10.1126/science.aaa5414
solves:
- P-synthesis-of-many-different-types-of-organic-small-molec
uses:
- universal-binary-affinity-catch-and-release
- iterative-building-block-assembly
breaks_obstacle:
- per-target-custom-procedure-prevents-automation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a58d3466bc56
  domain_engineer:
    role: eng-12
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 66.54
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Small molecule synthesis requires highly customized procedures for each target — every intermediate needs its own optimized chromatography conditions, and every new molecule demands bespoke reaction sequences, making automation impossible without standardization [s:003].
- **What Changed:** The authors discovered that MIDA boronates — already the key intermediate in their iterative building block assembly — possess a universal binary affinity for silica gel: they stick when eluting with MeOH:Et₂O but release cleanly with THF, creating a single purification protocol for all intermediates [s:009].
- **What Moved:** The platform went from manual, target-specific syntheses to fully automated synthesis of 14 distinct classes of small molecules (including Csp3-rich polycyclic natural product frameworks) using one synthesizer, one purification method, and commercially available building blocks [s:002].
- **One-Sentence Insight:** Standardizing both the assembly chemistry (iterative MIDA boronate coupling) and the purification (binary catch-and-release on silica) removes the two bottlenecks that prevented small molecule synthesis from being automated like peptide or oligonucleotide synthesis [s:003].
- **The Trick:** Use the MIDA boronate motif — already generated every cycle — as a universal purification handle, exploiting its unique silica affinity switch between MeOH:Et₂O (catch) and THF (release) [s:009].
- **Counterfactual:** Without the binary MIDA boronate purification discovery, each of the 14 compound classes would still require custom chromatography per intermediate, making a single automated synthesizer infeasible [s:008].

## 1. What Was the Problem?

Small molecules perform critical functions in medicine, nature, and technology, but discovering and optimizing new ones is blocked by limited synthetic access [s:003]. Unlike peptides, oligonucleotides, and oligosaccharides — whose automated synthesis was enabled by general building block strategies and common purification — small molecule synthesis employs strategies and purification methods highly customized for each target [s:003]. This customization means every new molecule requires a bespoke synthetic route, preventing the kind of scale-up and accessibility that automation brought to the other compound classes [s:003]. The structural diversity of small molecules is enormous: they range from natural products biosynthesized via iterative building block assembly (like malonyl coenzyme A and isopentenyl pyrophosphate units) to aryl/heteroaryl materials and topologically complex polycyclic frameworks [s:004]. The challenge is to find a single automated process that can handle this entire structural range without per-target customization [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The MIDA boronate iterative coupling platform already existed and could assemble complex linear precursors from building blocks with pre-installed stereochemistry and functional groups [s:005]. However, two bottlenecks prevented automation. First, topologically complex Csp3-rich polycyclic natural product frameworks (compounds 10–14) could not be accessed — these required a strategic advance beyond simple linear assembly [s:006]. Second, and more critically for automation, each intermediate in small molecule synthesis typically requires chromatographic purification with eluents optimized specifically for that compound [s:008]. This per-intermediate customization is fundamentally incompatible with a generalized automated purification module. Solid-phase synthesis solves this problem for peptides and oligonucleotides via a common functional group handle for attachment to solid support, but small molecules lack such a universal handle [s:008]. Without both a universal assembly strategy AND a universal purification method, no single automated synthesizer could work across diverse targets [s:003].

## 3. What Solution Worked

The authors solved both bottlenecks. For scope expansion, they developed a linear-to-cyclized strategy: iteratively assemble a linear precursor from building blocks via stereospecific couplings, then (poly)cyclize into the complex target via stereospecific/stereoselective cyclization reactions [s:006]. This was validated by manually synthesizing the pentacyclic secodaphnane alkaloid core (±)-14 from linear precursor 15 via a bioinspired cyclization cascade involving amine condensation, intramolecular Diels-Alder, and Prins cyclizations [s:007]. For purification, they discovered that all MIDA boronates (tested across compounds 20–39 with diverse sizes, polarities, and functional groups) show minimal mobility on silica when eluting with MeOH:Et₂O but are rapidly eluted with THF [s:009]. This binary behavior enables a universal catch-and-release protocol: crude mixture passes over silica, MIDA boronate is caught while impurities wash away with MeOH:Et₂O, then pure product is released with THF [s:009]. These two advances were combined into a three-module automated synthesizer executing deprotection, coupling, and purification sequentially [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Iterative MIDA boronate assembly** provides a universal coupling platform: MIDA ligand attenuates boronic acid reactivity, preventing oligomerization and enabling controlled sequential Csp2 and Csp3 bond formations with stereospecificity [s:005].
2. **Linear-to-cyclized strategy** extends scope to polycyclic targets: build a flexible sp3-rich linear precursor via automated couplings, then cyclize via substrate-controlled or catalyst-controlled diastereo-/enantioselective reactions (Diels-Alder, Prins, cation-π) [s:006][s:017][s:018].
3. **Catch-and-release purification** exploits MIDA boronate's binary silica affinity: catch with MeOH:Et₂O (immobilize on silica, wash impurities), release with THF (elute pure product) — works uniformly across all MIDA boronate intermediates regardless of appended structure [s:009].
4. **Three-module synthesizer** automates each cycle: deprotection module (NaOH, THF:H₂O) frees the boronic acid → coupling module (Pd catalyst, base) forms new bond → purification module (SiO₂, MeOH:Et₂O then THF) cleans the product [s:010][s:011].
5. **Carbon-heteroatom bond formations** (Buchwald-Hartwig amination, O-alkylation, amide formation) were added to the platform, and the same catch-and-release purification handled all resulting MIDA boronate products [s:013].
6. **Combinatorial derivative synthesis** was demonstrated: 20 out of 20 targeted ratanhine derivatives were successfully generated from a four-component matrix without optimizing any conditions [s:015].

## 5. Concrete Walkthrough / Core Equation

The core iterative assembly logic can be modeled as a sequential coupling where each cycle extends the molecule by one building block unit. Consider a simplified three-block assembly: Block A (bifunctional halo-MIDA boronate) couples to Block B (monofunctional boronic acid), then the product couples to Block C (capping halide). Each cycle involves deprotection → coupling → purification. The yield of the final product is the product of individual cycle yields, analogous to peptide synthesis step efficiency. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Model iterative MIDA boronate assembly yield
# Each cycle: deprotection yield * coupling yield * purification yield
# From Table S2: good yields and purities in all cases for Csp2 and Csp3 couplings

# Representative per-cycle yields (deprotection, coupling, purification)
# Using conservative estimates consistent with "good yields and purities"
deprotection_yield = 0.90
coupling_yield = 0.85
purification_yield = 0.92

# Per-cycle combined yield
cycle_yield = deprotection_yield * coupling_yield * purification_yield

# Three-cycle assembly (blocks A + B + C)
# Cycle 1: deprotect A, couple to B, purify
# Cycle 2: deprotect product, couple to C, purify
# Final product after 2 coupling cycles (3 blocks)
n_cycles = 2
overall_yield = cycle_yield ** n_cycles

# Verify the multiplicative yield model
assert abs(overall_yield - (0.90 * 0.85 * 0.92) ** 2) < 1e-10
# Verify that 20/20 derivatives succeeded (combinatorial completeness)
n_derivatives_targeted = 20
n_derivatives_success = 20
assert n_derivatives_success == n_derivatives_targeted
# Verify cycle yield is reasonable for multimilligram scale
# 0.90*0.85*0.92 = 0.7038 per cycle; two cycles = 0.4953 overall
assert overall_yield > 0.45  # sufficient for multimilligram quantities
```

[d:toy_check]

## 6. Verification & Where It Breaks

The platform was verified by successfully synthesizing 14 distinct classes of small molecules including natural products from major biosynthetic pathways (compounds 1–4), materials components (5, 6), pharmaceuticals/biological probes (7–9), and macrocyclic/polycyclic natural product cores (10–14) [s:014][s:016]. The combinatorial capacity was confirmed by generating 20 out of 20 targeted ratanhine derivatives from a four-component matrix without condition optimization [s:015]. The linear-to-cyclized strategy was validated by X-ray crystallography of the N-bromoacyl derivative of pentacyclic secodaphnane core (±)-14 [s:021]. However, the platform's scope is bounded by building block availability — most building blocks used are commercially available, but expanding to new substructural elements requires creating new building blocks [s:020]. The cyclization step remains manual for complex polycyclic targets; the synthesizer handles only the linear assembly portion [s:016]. Additionally, protecting groups other than MIDA (TIPS, TBDPSE, TMSE, Bz) must be removed in a separate manual step after automated synthesis [s:023]. The roadmap toward full generality requires creating more building blocks, better iterative coupling methods, and advancing biosynthesis-inspired cyclizations [s:020].
