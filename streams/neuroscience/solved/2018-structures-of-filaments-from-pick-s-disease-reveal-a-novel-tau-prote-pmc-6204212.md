---
schema_version: '2.1'
id: PMC-6204212
kind: solved_problem
title: Structures of filaments from Pick’s disease reveal a novel tau protein fold
year: 2018
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 9153ab67bbe7e39be92e57f0ce4bfbc1e60f42fbf4f4ce98271dfc6bf66051b1
raw_observation:
  what_was_getting_in_the_way: Tau filaments from Pick's disease are helical assemblies with variable
    twist and width, and a disordered fuzzy coat of N- and C-terminal regions obscured the ordered core,
    making conventional single-particle cryo-EM reconstruction impossible [s:003].
  what_changed: The authors treated filaments with pronase to strip the fuzzy coat and applied helical
    reconstruction in RELION 2.1 with optimized helical parameters, resolving the narrow Pick filament
    core to 3.2 Å and building a de novo atomic model of residues K254–F378 [s:004][s:015][s:027].
  what_moved: The resolved structure revealed a completely novel tau fold — a single protofilament with
    nine β-strands (β1–β9) in four cross-β packing stacks, fundamentally different from the C-shaped protofilament
    of Alzheimer's disease filaments — establishing that disease-specific tau conformers exist analogous
    to prion strains [s:004][s:005][s:013][s:014].
one_sentence_insight: Pick's disease tau filaments adopt a single, distinct molecular fold composed exclusively
  of 3R tau, proving that disease-specific tau conformers exist analogous to prion strains.
the_trick: Pronase treatment stripped the disordered fuzzy coat to expose the ordered filament core, and
  helical reconstruction in RELION with optimization of helical twist (−0.75°) and rise (4.78 Å) resolved
  individual β-strand spacing along the helical axis. De novo model building was anchored on unmistakable
  density landmarks — the β-spiral conformation of the 332PGGG335 motif and large aromatic side chains
  of Y310 and F346 — which made strand assignment unambiguous.
counterfactual: Without helical reconstruction capable of resolving individual β-strand spacing along
  a variable-twist helix, the novel fold would have remained invisible beneath the fuzzy coat. The existence
  of disease-specific tau conformers — central to understanding tauopathy diversity — would not have been
  established.
enabling_conditions:
- Pronase treatment (0.4 mg/ml, 5 min, 21°C) to strip the disordered N- and C-terminal fuzzy coat and
  expose the ordered filament core [s:015]
- Helical reconstruction in RELION 2.1 with iterative 3D classification and regularization to handle variable
  helical twist and discard suboptimal segments [s:021][s:022][s:023]
- Distinctive structural landmarks (332PGGG335 β-spiral, Y310 and F346 aromatic side chains) enabling
  unambiguous de novo model building [s:025][s:027]
- Exclusive 3R tau composition of Pick's disease filaments, simplifying the sequence space to a single
  isoform [s:002][s:010]
problem_structure:
  objects: Helical tau protein filaments extracted from brain tissue, composed of 3R tau isoforms (lacking
    exon 2 repeat), forming a single protofilament with nine β-strands arranged in four cross-β packing
    stacks.
  unknown: The atomic-resolution three-dimensional fold of Pick's disease tau filaments — specifically
    the residue-level arrangement of β-strands, their cross-β packing topology, and whether this fold
    matches or differs from Alzheimer's disease tau filaments.
  constraints: Filaments are helical with variable twist (projected width 50–150 Å for narrow filaments,
    crossover distance ~1000 Å), surrounded by a disordered fuzzy coat of N- and C-terminal regions. Only
    3R tau isoforms are present, restricting sequence space. The helical symmetry must be imposed during
    reconstruction, and the twist and rise parameters must be determined from the data.
  objective: Resolve the atomic structure of Pick's disease tau filaments to determine their molecular
    fold and establish whether distinct tauopathies harbor distinct tau conformers analogous to prion
    strains.
  regime: Cryo-EM single-particle and helical reconstruction regime at near-atomic resolution (3.2 Å),
    operating on helical biological assemblies with variable twist extracted from human post-mortem brain
    tissue.
  invariants: The cross-β pairing topology (β1↔β8, β2↔β7, β3↔β6, β4↔β5, with β9 as unpaired appendage)
    is invariant across all narrow Pick filaments. The exclusive 3R tau composition is invariant across
    all nine Pick's disease cases tested. The helical parameters (twist −0.75°, rise 4.78 Å) are invariant
    for the narrow filament class.
failed_attempts:
- approach: Conventional single-particle cryo-EM reconstruction assuming identical particle views
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Pick's disease filaments are helical assemblies with variable twist and width (projected
    width varying from ~50 to 150 Å for narrow filaments), which violates the fundamental assumption of
    conventional single-particle cryo-EM that all particles share identical views, making reconstruction
    impossible [s:003].
  span: s:003
- approach: Cryo-EM imaging without pronase treatment to remove the disordered fuzzy coat
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The disordered N- and C-terminal regions of tau formed a fuzzy coat surrounding the filament
    cores, obscuring the ordered structure and rendering the β-strand core inaccessible to any reconstruction
    method [s:003][s:015].
  span: s:003
- approach: Assumption that tau filaments across all tauopathies share a common structural fold
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior to this work, the field assumed a common tau fold across diseases, but the Pick's
    disease structure turned out to be fundamentally different from the Alzheimer's disease C-shaped protofilament,
    meaning the shared-fold assumption would have led to incorrect structural assignment or failure to
    recognize the novel topology [s:004][s:013].
  span: s:002
operator_interface:
  requires:
  - A self-assembling filamentous polymer with a helical axis and a disordered envelope surrounding an
    ordered core
  - A selective chemical or enzymatic treatment that removes the disordered envelope without degrading
    the ordered core
  - Sufficient sample quantity to acquire many helical segments spanning variable twist and rise parameters
  produces:
  - A high-resolution 3D density map of the ordered core with resolved secondary-structure elements and
    side-chain densities
  - A de novo atomic model whose fold topology is distinguishable from previously known folds of the same
    polymer
  - Structural basis for isoform-specific assembly compatibility or incompatibility
  conflicts_with:
  - Filaments lacking helical symmetry or exhibiting extreme polymorphism beyond the reconstruction algorithm's
    parameter search range
  - Ordered core that cannot be selectively exposed without covalent degradation of the structural scaffold
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'Impose a continuous helical symmetry constraint on a heterogeneous ensemble of filament
    segments, selectively remove a disordered envelope that obscures the ordered core, and reconstruct
    a high-resolution 3D density map by exploiting the periodic rotational-translational invariance of
    the remaining ordered structure.

    '
  before_state: 'A heterogeneous ensemble of helical filament segments, each with variable twist and rise,
    surrounded by a disordered envelope that obscures the ordered core; conventional single-particle reconstruction
    fails because the ensemble lacks a common orientational assignment.

    '
  obstacle: 'The disordered envelope adds high-entropy, low-contrast signal that buries the ordered core,
    and the helical variability (twist and width polymorphism) violates the identical-particle assumption
    of standard single-particle reconstruction, making both the signal-to-noise ratio and the alignment
    problem intractable simultaneously.

    '
  transformation: '(1) Selective enzymatic digestion removes the disordered envelope, annihilating its
    contribution to the scattering signal while preserving the ordered core intact. (2) Helical reconstruction
    imposes a continuous screw-axis symmetry (parameterized by twist angle and rise per subunit) as a
    constraint that reduces the 3D reconstruction to a 2D Fourier-Bessel problem along the helical axis,
    effectively projecting out all degrees of freedom inconsistent with the helical symmetry. (3) Iterative
    3D classification with progressively relaxed regularization discards segments deviating from consensus
    helical parameters, further purifying the reconstruction.

    '
  invariant_exploited: 'Continuous helical symmetry: the ordered core is invariant under a screw motion
    (rotation by twist angle combined with translation by rise), so the 3D density can be reconstructed
    from a single filament segment by exploiting this rotational-translational invariance, reducing the
    effective sampling problem from many random views to one periodic axis.

    '
  cost_paid: '(1) Enzymatic digestion risks over-digestion that degrades the ordered core or under-digestion
    that leaves residual envelope density; the treatment window must be empirically calibrated. (2) Helical
    reconstruction assumes a single helical symmetry; segments with polymorphic twist or rise are discarded,
    reducing usable particle count. (3) The final resolution is limited by the degree of helical parameter
    homogeneity achievable after classification — wide polymorphism caps resolution regardless of data
    quantity.

    '
  preconditions:
  - The target structure must possess a well-defined helical axis with approximately constant twist and
    rise across segments
  - A disordered envelope must be chemically or enzymatically separable from the ordered core without
    covalent damage to the core
  - The ordered core must be large enough and rigid enough to survive envelope removal and withstand cryo-EM
    electron dose
  failure_modes:
  - Extreme helical polymorphism (twist or rise varying beyond the algorithm's search range) causes reconstruction
    to average incompatible segments, yielding a blurred or uninterpretable map
  - The disordered envelope is structurally integral to the ordered core (no selective removal possible),
    so envelope removal destroys the target
  - The ordered core lacks sufficient secondary-structure regularity (e.g., too few resolved side-chain
    densities) for de novo model building, leaving only a low-resolution density blob
sources:
- id: PMC-6204212
  title: Structures of filaments from Pick’s disease reveal a novel tau protein fold
  url: https://doi.org/10.1038/s41586-018-0454-y
solves:
- P-structures-of-filaments-from-pick-s-disease-reveal-a-nov
uses:
- selective-digestion-of-disordered-envelope
- helical-symmetry-constrained-reconstruction
breaks_obstacle:
- disordered-envelope-obscures-ordered-core
- structural-heterogeneity-defeats-single-particle-alignment
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 18a17cc1d17f
  domain_engineer:
    role: eng-15
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 58.32
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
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
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Tau filaments from different tauopathies were assumed to share a common structural fold, but the disordered fuzzy coat of N- and C-terminal regions obscured the ordered core, and the helical variability of Pick filaments (projected width varying from approximately 50 to 150 Å for narrow filaments) made conventional single-particle cryo-EM reconstruction difficult [s:003].
- **What Changed:** The authors used helical reconstruction in RELION on pronase-treated filaments extracted from Pick's disease frontal cortex, resolving the narrow Pick filament (NPF) core to 3.2 Å resolution and building a de novo atomic model of residues K254–F378 of 3R tau [s:004][s:027].
- **What Moved:** The resolved structure revealed a completely novel tau fold — a single protofilament with nine β-strands (β1–β9) in four cross-β packing stacks, fundamentally different from the C-shaped protofilament of Alzheimer's disease PHFs and SFs [s:004][s:005].
- **One-Sentence Insight:** Tau filaments in Pick's disease adopt a single, distinct molecular fold composed exclusively of 3R tau, establishing that disease-specific tau conformers exist analogous to prion strains [s:013][s:014].
- **The Trick:** Helical reconstruction in RELION with optimization of helical twist (−0.75°) and rise (4.78 Å), combined with manual de novo model building anchored on the distinctive β-spiral conformation of the 332PGGG335 motif and large aromatic side chains of Y310 and F346 [s:022][s:024][s:027].
- **Counterfactual:** Without helical reconstruction and the ability to resolve individual β-strand spacing along the helical axis, the novel fold would have remained invisible, and the existence of disease-specific tau conformers — central to understanding tauopathy diversity — would not have been established [s:004][s:014].

## 1. What Was the Problem?

The ordered assembly of tau protein into abnormal filamentous inclusions underlies many human neurodegenerative diseases, and the abundance of tau inclusions strongly correlates with disease symptoms [s:002]. Six tau isoforms are expressed in normal adult human brain — three with four microtubule-binding repeats (4R tau) and three lacking the second repeat (3R tau) — and different diseases can feature filaments composed of 3R tau, 4R tau, or both [s:002]. Tau assemblies appear to spread through specific neural networks, with short filaments having the greatest seeding activity [s:002]. The critical unknown was whether tau filaments from different diseases adopt distinct molecular conformations — akin to prion strains — that give rise to different neuropathological phenotypes [s:002]. Prior to this work, the structures of tau filaments from Alzheimer's disease had been reported, but the underlying structures of Pick's disease filaments, which are composed exclusively of 3R tau and distributed in distinct neuroanatomical patterns, were completely unknown [s:002][s:004]. The problem was to determine the atomic structure of Pick's disease tau filaments and establish whether they share the Alzheimer's fold or adopt a novel conformation [s:004][s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The primary bottleneck was structural: tau filaments from Pick's disease are helical assemblies with variable twist and width, making them unsuitable for conventional single-particle cryo-EM approaches that assume identical particle views [s:003]. Narrow Pick filaments have a helical twist with a cross-over distance of approximately 1000 Å and a projected width varying from approximately 50 to 150 Å, while wide filaments vary from approximately 50 to 300 Å [s:003]. Additionally, a fuzzy coat composed of the disordered N- and C-terminal regions of tau surrounded the filament cores, obscuring the ordered structure [s:003]. Without removing this disordered coat and applying helical-specific reconstruction algorithms that can handle variable twist, the ordered core would remain inaccessible [s:003][s:015]. The authors addressed the fuzzy coat problem by treating filaments with 0.4 mg/ml pronase for 5 minutes at 21°C before plunge-freezing [s:015]. For the helical reconstruction challenge, they used RELION 2.1 with helical symmetry imposition, manual picking of NPF and WPF segments as separate datasets, and iterative 3D classification with regularization to discard suboptimal segments while preserving high-resolution information [s:021][s:022][s:023].

## 3. What Solution Worked

The solution combined three critical elements: (1) pronase treatment to strip the disordered fuzzy coat, revealing the ordered filament core [s:015]; (2) helical reconstruction in RELION 2.1 with optimization of helical parameters, yielding a 3.2 Å resolution map of NPFs from 16,097 final particle images [s:022][s:023][s:040]; and (3) de novo atomic model building in COOT anchored on distinctive structural landmarks — the β-spiral conformation of 332PGGG335 and large aromatic side chains of Y310 and F346 — followed by real-space and Fourier-space refinement in PHENIX and REFMAC [s:027]. The resulting atomic model consists of residues K254–F378 of 3R tau, with nine β-strands arranged into four cross-β packing stacks connected by turns and arcs [s:005]. The WPF structure, resolved to 8 Å, was shown to consist of two NPF protofilaments associated at their distal tips through van der Waals interactions mediated by solvent-exposed C322, G323, and S324 [s:004][s:007]. The model was validated with a MolProbity score of 2.15, Clashscore of 5.96, and 95.65% Ramachandran-favored residues [s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Sarkosyl-insoluble tau filaments were extracted from frontal and temporal cortex of a Pick's disease patient (patient 4) with a 7-year history of behavioural-variant frontotemporal dementia, confirmed neuropathologically by abundant Pick bodies composed of 3R tau filaments without S262 phosphorylation [s:003][s:015].
2. Pronase treatment (0.4 mg/ml, 5 min, 21°C) removed the disordered N- and C-terminal fuzzy coat, exposing the ordered filament core for cryo-EM imaging [s:015].
3. Filaments were plunge-frozen and imaged on a 300 kV FEI Titan Krios with a Gatan K2-Summit detector, accumulating 55 electrons/Å² total dose at 1.15 Å pixel size, with defocus ranging from −1.7 to −2.8 μm [s:020].
4. Helical reconstruction in RELION 2.1 was performed: NPF segments were extracted (box size 270 pixels), initial helical twist of −0.73° and rise of 4.7 Å were estimated from crossover distances, and iterative 3D classification with regularization (T=2, then T=4, then T=10) progressively refined the reconstruction [s:022].
5. Optimization of helical parameters converged to −0.75° twist and 4.78 Å rise, with refinements at multiples of 4.78 Å all leading to β-strand separation but no repeating patterns along the helical axis beyond successive β-strand rungs [s:024].
6. The final NPF map (3.2 Å resolution, B-factor −57 Å²) enabled de novo model building: the assignment was unambiguous due to clear densities of three PGGG motifs and large aromatic side chains of Y310 and F346 [s:025][s:027].
7. The atomic model revealed residues K254–F378 of 3R tau forming nine β-strands (β1–β9) in four cross-β packing stacks: β1 against β8, β2 against β7, β3 against β6, and β4 against β5, with β9 packing against the opposite side of β8 [s:005].
8. The 3R-specificity was explained structurally: the site occupied by T263 cannot accommodate the bulkier K294 side-chain of 4R tau, the omega-like turn at 270PGGG273 cannot accommodate V300 of 4R tau, and C291 of 4R tau forms weaker interactions than I260 of 3R tau [s:009].
9. Seeded aggregation assays confirmed that Pick's disease brain extracts efficiently seeded recombinant full-length 3R tau but not 4R tau, validating the structural incompatibility [s:009][s:019].
10. Immunoblot analysis of eight additional Pick's disease cases confirmed that all samples showed only 3R tau bands (60 and 64 kDa) detected by anti-R1, -R3, and -R4 antibodies but not anti-R2, and immunogold EM showed repeat-specific antibodies did not decorate filaments, confirming R1, R3, and R4 epitopes are buried in the ordered core [s:010][s:035].

## 5. Concrete Walkthrough / Core Equation

The Pick fold's cross-β packing arrangement can be verified as a specific hairpin-like pairing pattern. The nine β-strands pair as: β1↔β8, β2↔β7, β3↔β6, β4↔β5, with β9 packing against β8's opposite side [s:005]. This is a palindromic pairing scheme where strand *i* pairs with strand *(9−i)* for *i* = 1–4, leaving β9 as an unpaired appendage. We can verify this pairing algebraically as a fixed involution on the set {1,…,8} with a fixed appendage at position 9.

```python
# [d:toy_check]
import numpy as np

# Define the cross-beta pairing from Pick fold: beta_i pairs with beta_(9-i) for i=1..4
# beta9 is an appendage packing against beta8's opposite side
strand_pairing = {1: 8, 2: 7, 3: 6, 4: 5, 5: 4, 6: 3, 7: 2, 8: 1}

# Verify involution: pairing is symmetric (if i pairs with j, then j pairs with i)
for i, j in strand_pairing.items():
    assert strand_pairing[j] == i, f"Pairing not symmetric for strand {i}"

# Verify no strand pairs with itself (no self-loops)
for i, j in strand_pairing.items():
    assert i != j, f"Strand {i} pairs with itself"

# Verify beta9 is unpaired (appendage)
paired_strands = set(strand_pairing.keys())
assert 9 not in paired_strands, "beta9 should be unpaired appendage"

# Verify exactly 4 cross-beta stacks (pairs)
n_pairs = len(strand_pairing) // 2
assert n_pairs == 4, f"Expected 4 cross-beta stacks, got {n_pairs}"

# Verify the hairpin ordering: consecutive strands pair with reversed strands
# (beta1-beta8, beta2-beta7, beta3-beta6, beta4-beta5)
hairpin_pairs = [(1,8), (2,7), (3,6), (4,5)]
for a, b in hairpin_pairs:
    assert strand_pairing[a] == b, f"Hairpin pair ({a},{b}) not in mapping"

print("All assertions passed: Pick fold cross-beta pairing verified.")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The structure was verified through multiple independent lines of evidence. The 3.2 Å resolution NPF map showed well-resolved side-chain densities and clearly separated β-strands along the helical axis [s:004]. Model validation yielded a MolProbity score of 2.15, Clashscore of 5.96, and 95.65% of residues in Ramachandran-favored regions with 0% disallowed [s:040]. The 3R-specificity was confirmed by seeded aggregation assays showing that Pick's disease brain extracts seeded recombinant 3R tau but not 4R tau across three independent experiments [s:009][s:019]. Immunoblot analysis of nine Pick's disease patients confirmed exclusive presence of 3R tau (60 and 64 kDa bands detected by anti-R1, -R3, -R4 but not anti-R2 antibodies) [s:010][s:034]. Immunogold EM showed that repeat-specific antibodies (BR136, Anti-4R, BR135, TauC4) did not decorate filaments, confirming these epitopes are buried in the ordered core, while N- and C-terminal antibodies (BR133, BR134) did decorate filaments [s:010][s:035]. The WPF structure at 8 Å resolution confirmed two NPF protofilaments associated at their distal tips, stable under reducing conditions (100 mM DTT for 20 h), ruling out disulfide bonds and confirming van der Waals interactions at the C322–G323–S324 interface [s:007][s:031]. The structure's applicability is limited to 3R tau filaments from Pick's disease; it does not explain 4R tauopathies such as progressive supranuclear palsy, which likely adopt different folds [s:013]. The tight turn at G261 prevents phosphorylation of S262 in the Pick fold, whereas S262 is outside the ordered core in Alzheimer's disease filaments — raising the open question of whether S262 phosphorylation may protect against Pick's disease [s:011].
