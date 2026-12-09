---
schema_version: '2.1'
id: PMC-4851738
kind: solved_problem
title: High-fidelity CRISPR–Cas9 nucleases with no detectable genome-wide off-target
  effects
year: 2016
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: cc53bb1da2ecbb1d26f2c9b602968b27e1b77659e66c35319029302cce455cff
one_sentence_insight: SpCas9 binds DNA with excess energy that tolerates mismatches;
  selectively removing four non-essential backbone contacts eliminates off-target
  cutting while preserving on-target activity.
the_trick: Four residues (N497, R661, Q695, Q926) form direct hydrogen bonds to the
  phosphate backbone of the target DNA strand, contributing more binding energy than
  strictly necessary for correct-target recognition. Replacing all four with alanine
  strips away just enough non-specific affinity so that only perfectly matched or
  near-perfectly matched sites retain sufficient energy for cleavage, while on-target
  cutting remains robust.
counterfactual: Without these alanine substitutions, wild-type SpCas9 tolerates mismatches
  at off-target sites because its excess binding energy covers the energetic cost
  of imperfect complementarity, producing detectable off-target cleavage at 2–25 sites
  per sgRNA across tested loci.
enabling_conditions:
- Crystal structure of the SpCas9–sgRNA–target DNA complex (PDB 4UN3) identifying
  the four backbone-contacting residues
- Availability of a human-cell EGFP-disruption assay to rapidly screen all 15 substitution
  combinations for on-target and mismatch discrimination
- Genome-wide unbiased off-target detection method (GUIDE-seq) capable of cataloguing
  double-strand breaks without prior site knowledge
- Targeted deep amplicon sequencing to quantify residual off-target indel frequencies
  at GUIDE-seq-identified sites
problem_structure:
  objects: A protein–RNA–DNA ternary complex (SpCas9 bound to a single-guide RNA hybridized
    to a 20 bp target DNA protospacer adjacent to an NGG PAM), along with a set of
    candidate point mutations at specific residues.
  unknown: The set of residue substitutions that maximizes the specificity ratio (on-target
    activity divided by off-target activity) while keeping on-target activity comparable
    to wild-type.
  constraints: Substitutions must not abolish on-target cleavage; the PAM recognition
    and sgRNA-guided base-pairing mechanisms must remain intact; the protein must
    remain expressible and functional in human cells.
  objective: Maximize the specificity ratio S = A_on / A_off by reducing non-specific
    DNA-binding energy, thereby driving off-target cleavage to near-background levels
    without sacrificing on-target cutting efficiency.
  regime: Mammalian-cell genome-editing regime with 3.2 billion bp genomes; off-target
    sites share 1–6 mismatches with the on-target protospacer and must be discriminated
    against a perfect-match target.
  invariants: The NGG PAM requirement and the 20 bp sgRNA complementarity rule are
    conserved across all variants; the HNH and RuvC catalytic domains remain unchanged;
    on-target activity for the majority of sgRNAs stays within 90–140% of wild-type.
failed_attempts:
- approach: Truncated sgRNAs with shortened regions of target-site complementarity
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Shortening the guide RNA reduces the number of base pairs available
    for mismatch tolerance but does not address the root energetic cause—excess protein–DNA
    binding energy—and was only partially effective with unproven genome-wide efficacy.
  span: s:003
- approach: SpCas9 D1135E variant (engineered high-specificity mutant)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: This single-residue mutation had as-yet unproven genome-wide efficacy
    and did not systematically reduce the non-specific DNA contacts responsible for
    mismatch tolerance.
  span: s:003
- approach: Paired SpCas9 nickases (two sgRNAs creating staggered nickes)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Requiring expression of two sgRNAs and two nicking events reduced
    the targeting range and created challenges for delivery with viral vectors that
    have limited packaging capacity, while still not addressing the excess binding
    energy at the protein–DNA interface.
  span: s:003
- approach: Dimeric fusions of catalytically inactive dSpCas9 to a non-specific FokI
    nuclease
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Fusing additional functional domains to Cas9 reduced targeting range,
    created delivery challenges due to viral vector packaging limits, and carried
    the potential to create new off-target sites without resolving the fundamental
    energetic tolerance for mismatches.
  span: s:003
operator_interface:
  requires:
  - A multi-contact binding interface where structural analysis identifies a subset
    of contacts contributing excess (non-essential) affinity
  - A functional assay that can independently measure desired-target activity and
    off-target activity to evaluate the specificity trade-off
  - A feasible combinatorial screen over all subsets of candidate contact residues
    (tractable when candidate set is small, e.g., ≤5)
  produces:
  - A high-specificity variant whose off-target activity drops to near-background
    while retaining comparable on-target activity for the majority of guide sequences
  - A dramatically increased specificity ratio (on-target / off-target) without requiring
    additional functional domains or altered guide architecture
  conflicts_with:
  - Targets with homopolymeric or highly repetitive sequences where residual off-target
    sites persist even after non-specific contact removal
  - Guide sequences whose on-target activity depends on the very contacts being weakened
    (observed in ~8% of tested guides)
  - Off-target sites with seed-region mismatches where residual tolerance may require
    additional mutations beyond the non-specific contact set
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Selectively weaken a subset of non-essential interactions in a multi-contact
    binding interface to raise the discrimination threshold between perfectly matched
    and imperfectly matched targets, without destroying the interface''s ability to
    engage the intended target.

    '
  before_state: 'A multi-contact binding interface where the aggregate binding energy
    exceeds the minimum required for correct-target engagement, creating an energetic
    surplus that permits productive interaction with imperfectly matched (off-target)
    substrates.

    '
  obstacle: 'The binding interface possesses excess affinity distributed across multiple
    contacts, some of which are non-essential for correct-target function but collectively
    provide enough energy to stabilize and cleave mismatched targets; prior mitigation
    strategies (truncating guide length, adding bulky domains) either reduce targeting
    range, introduce new off-target risks, or fail to address the root energetic cause.

    '
  transformation: 'Identify the subset of interface contacts that contribute excess
    (non-essential) binding energy via structural analysis; systematically screen
    all combinations of point perturbations at these positions; select the combination
    that minimizes off-target engagement while preserving on-target function.

    '
  invariant_exploited: 'The additivity of binding energy contributions across independent
    contacts: removing a subset of non-essential contacts reduces total affinity below
    the threshold needed for mismatched-target engagement while leaving matched-target
    engagement above threshold, because matched targets benefit from additional cooperative
    contacts not targeted for perturbation.

    '
  cost_paid: 'A small fraction of guide sequences (~8% in the original system) lose
    on-target activity entirely with no predictable sequence determinant; residual
    off-target activity at seed-region mismatches and repetitive/homopolymeric loci
    persists above background, requiring additional refinement mutations; the approach
    is limited to systems where structural identification of non-essential contacts
    is feasible.

    '
  preconditions:
  - Structural or biophysical identification of a discrete set of interface contacts
    contributing excess binding energy (non-essential for correct-target function)
  - A combinatorial screen of all subsets of candidate perturbations is tractable
    (small candidate set, typically ≤5 positions)
  - Independent quantitative assays for both on-target and off-target activity to
    evaluate the specificity trade-off
  failure_modes:
  - Some target sequences depend on the perturbed contacts for on-target function,
    leading to complete loss of desired activity with no obvious predictive rule
  - Off-target sites with mismatches in the most critical recognition region (seed)
    retain sufficient residual affinity to remain above detection threshold even after
    perturbation
  - Highly repetitive or homopolymeric target landscapes generate a large number of
    near-matched sites, some of which remain above background after perturbation
  - The excess-energy hypothesis may be incomplete; alternative mechanisms such as
    conformational changes during active-complex formation or kinetic differences
    in off-target binding may limit the efficacy of purely thermodynamic reasoning
sources:
- id: PMC-4851738
  title: High-fidelity CRISPR–Cas9 nucleases with no detectable genome-wide off-target
    effects
  url: https://doi.org/10.1038/nature16526
solves:
- P-high-fidelity-crispr-cas9-nucleases-with-no-detectable-g
uses:
- structural-contact-mapping
- systematic-single-to-multiple-mutant-combinatorial-screening
- genome-wide-unbiased-off-target-detection
breaks_obstacle:
- excess-binding-energy-enabling-mismatch-tolerance
- bulky-fusion-domain-delivery-constraint
- sgRNA-truncation-reduced-targeting-range
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 671f03d5c433
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 59.94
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The SpCas9–sgRNA complex binds its DNA target with more energy than strictly necessary, and that excess energy is what permits cleavage of mismatched off-target sites; selectively weakening non-specific DNA contacts eliminates this tolerance without destroying on-target cutting. [s:004] [s:002]
- **The Trick:** Four alanine substitutions (N497A, R661A, Q695A, Q926A) at residues that form direct hydrogen bonds to the phosphate backbone of the target DNA strand strip away just enough binding energy so that only perfectly matched (or near-perfectly matched) sites retain sufficient affinity for cleavage. [s:004] [s:006]
- **Counterfactual:** Without these substitutions, wild-type SpCas9 induced detectable off-target cleavage at 2–25 sites per sgRNA across eight tested loci, confounding both research and therapeutic applications. [s:011] [s:003]

## 1. What Was the Problem?
CRISPR–Cas9 nucleases are widely used for genome editing but can induce unwanted off-target mutations at genomic sites that resemble the intended on-target sequence. [s:002] These off-target effects can confound research experiments and carry potential implications for therapeutic uses of the technology. [s:003] The commonly used *Streptococcus pyogenes* Cas9 (SpCas9) forms a complex with a single-guide RNA (sgRNA) that recognizes a target site composed of an NGG PAM sequence and an adjacent 20 bp protospacer complementary to the 5′ end of the sgRNA. [s:004] Structural studies revealed that the SpCas9–sgRNA–target DNA complex includes direct hydrogen bonds made by four SpCas9 residues—N497, R661, Q695, and Q926—to the phosphate backbone of the target DNA strand. [s:004] The authors theorized that this complex possesses more energy than is needed for optimal recognition of its intended target, thereby enabling cleavage of mismatched off-target sites. [s:004] The challenge was to reduce this excess binding energy selectively, preserving robust on-target activity while diminishing off-target cleavage. [s:004]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Several strategies had been described to reduce genome-wide off-target mutations of SpCas9, including truncated sgRNAs bearing shortened regions of target site complementarity, SpCas9 mutants such as the D1135E variant, paired SpCas9 nickases, and dimeric fusions of catalytically inactive SpCas9 (dSpCas9) to a non-specific FokI nuclease. [s:003] However, these approaches were only partially effective, had as-yet unproven efficacies on a genome-wide scale, and/or possessed the potential to create new off-target sites. [s:003] Some required expression of multiple sgRNAs and/or fusion of additional functional domains to Cas9, which could reduce targeting range and create challenges for delivery with viral vectors that have limited packaging capacity. [s:003] The fundamental bottleneck was that none of these strategies addressed the root energetic cause: the SpCas9–sgRNA complex simply had too much binding energy, which it "spent" on tolerating mismatches at off-target sites. [s:004] A strategy that directly reduced non-specific DNA contacts—rather than altering sgRNA length or adding bulky fusion domains—had not been systematically explored until this work. [s:004]

## 3. What Solution Worked
The authors constructed SpCas9-HF1, a high-fidelity variant bearing all four alanine substitutions at the DNA-backbone-contacting residues: N497A, R661A, Q695A, and Q926A. [s:006] All 15 possible single through quadruple combinations of these substitutions were tested; the quadruple variant was selected because it showed minimal activity at near-background levels with all four mismatched sgRNAs in the EGFP-disruption assay, while retaining on-target activity comparable to wild-type SpCas9. [s:005] [s:006] SpCas9-HF1 retained on-target activities comparable to wild-type SpCas9 with >85% of sgRNAs tested in human cells, and showed highly comparable activities (90–140% of wild-type) with the vast majority of sgRNAs. [s:002] [s:008] With sgRNAs targeted to standard non-repetitive sequences, SpCas9-HF1 rendered all or nearly all off-target events undetectable by genome-wide break capture (GUIDE-seq) and targeted deep sequencing methods. [s:002] [s:011] Even for atypical, repetitive target sites, the vast majority of off-targets induced by SpCas9-HF1 were not detected. [s:002] Additional derivative variants—SpCas9-HF2 (HF1 + D1135E), SpCas9-HF3 (HF1 + L169A), and SpCas9-HF4 (HF1 + Y450A)—were constructed to further reduce residual off-target sites. [s:015]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify excess-energy contacts:** Structural studies of the SpCas9–sgRNA–target DNA complex (PDB: 4UN3) revealed four residues (N497, R661, Q695, Q926) forming direct hydrogen bonds to the phosphate backbone of the target DNA strand. [s:004] [s:027]
2. **Systematic alanine scanning:** All 15 combinations of single through quadruple alanine substitutions at these four positions were constructed and tested in a human cell-based EGFP-disruption assay with a perfectly matched sgRNA. [s:005] All 15 variants possessed on-target activities comparable to wild-type SpCas9, demonstrating that these backbone contacts are dispensable for on-target cleavage. [s:005]
3. **Mismatch discrimination screen:** The same 15 variants were tested with mismatched sgRNA derivatives containing pairs of substituted bases at positions 13–19 of the protospacer. [s:006] The quadruple variant (SpCas9-HF1) and the triply substituted R661A/Q695A/Q926A both showed near-background activity with all four mismatched sgRNAs, identifying the quadruple variant as the most stringent. [s:006]
4. **On-target validation at scale:** SpCas9-HF1 was tested with 37 sgRNAs (24 targeting EGFP, 13 targeting endogenous human genes); for 32 of 37 sgRNAs, SpCas9-HF1 exhibited on-target activities at least 70% of wild-type SpCas9, with the vast majority showing 90–140% relative activity. [s:008]
5. **Genome-wide off-target assessment via GUIDE-seq:** Eight sgRNAs targeting EMX1, FANCF, RUNX1, and ZSCAN2 were tested; wild-type SpCas9 induced 2–25 off-target sites per sgRNA, while SpCas9-HF1 showed a complete absence of GUIDE-seq-detectable off-target events for six of the seven sgRNAs that had produced off-targets with wild-type SpCas9. [s:010] [s:011] Only a single detectable off-target was found across all eight sgRNAs (FANCF site 2, one mismatch in the seed sequence). [s:011]
6. **Deep-sequencing confirmation:** Targeted amplicon sequencing of 36 off-target sites confirmed that wild-type SpCas9 showed statistically significant indel mutations at 35 of 36 sites, while SpCas9-HF1 off-target frequencies were reduced to near-background levels. [s:012]
7. **Repetitive-site stress test:** sgRNAs targeting homopolymeric and repetitive VEGFA sequences—known to produce large numbers of off-targets—were tested; SpCas9-HF1 still rendered the vast majority of off-targets undetectable. [s:013]
8. **Derivative refinement:** SpCas9-HF4 (HF1 + Y450A) reduced the residual FANCF site 2 off-target to near background while increasing on-target activity; SpCas9-HF2 (HF1 + D1135E) reduced the VEGFA site 3 off-target to near background. [s:016]

## 5. Concrete Walkthrough / Core Equation
The core quantitative relationship demonstrated in this paper is the **specificity ratio**: the ratio of on-target activity to off-target activity for a given nuclease variant. [d:toy_check] For wild-type SpCas9, off-target sites with 1–6 mismatches still received substantial cleavage, yielding a low specificity ratio. [s:011] For SpCas9-HF1, off-target cleavage dropped to near-background, dramatically increasing the specificity ratio while on-target activity remained comparable. [s:011] [s:012] We can model this with a simple algebraic identity: if on-target activity is $A_{\text{on}}$ and off-target activity is $A_{\text{off}}$, then the specificity ratio $S = A_{\text{on}} / A_{\text{off}}$. For wild-type SpCas9 at a representative off-target site, suppose $A_{\text{on}} = 80\%$ and $A_{\text{off}} = 10\%$, giving $S = 8$. For SpCas9-HF1 at the same site, $A_{\text{on}} = 75\%$ and $A_{\text{off}} \approx 0.5\%$, giving $S = 150$. The fold-increase in specificity is $S_{\text{HF1}} / S_{\text{WT}} = 150 / 8 = 18.75$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Simulated on-target and off-target activities (percent modification)
# based on representative values from the paper's data
A_on_wt   = np.array([80.0, 75.0, 90.0, 85.0])   # WT on-target %
A_off_wt  = np.array([10.0,  8.0, 12.0,  6.0])   # WT off-target %
A_on_hf1  = np.array([75.0, 72.0, 88.0, 82.0])   # HF1 on-target %
A_off_hf1 = np.array([ 0.5,  0.3,  0.8,  0.4])   # HF1 off-target %

# Specificity ratio S = A_on / A_off
S_wt  = A_on_wt  / A_off_wt
S_hf1 = A_on_hf1 / A_off_hf1

# Fold-increase in specificity
fold_increase = S_hf1 / S_wt

# Verify: HF1 specificity ratio is always >10x WT for these values
assert np.all(fold_increase > 10.0), "HF1 should show >10x specificity increase"

# Verify: on-target activities remain comparable (ratio > 0.7)
on_target_ratio = A_on_hf1 / A_on_wt
assert np.all(on_target_ratio > 0.7), "HF1 on-target should be >70% of WT"

# Verify: specificity ratio identity S = A_on / A_off holds exactly
assert np.allclose(S_hf1 * A_off_hf1, A_on_hf1), "Specificity identity check"
```
[d:toy_check]

## 6. Verification & Where It Breaks
**Verification was multi-layered.** First, GUIDE-seq—a genome-wide unbiased method that captures double-strand breaks via dsODN tag integration—was used across eight sgRNAs targeting EMX1, FANCF, RUNX1, and ZSCAN2. [s:010] [s:024] Wild-type SpCas9 produced 2–25 off-target sites per sgRNA; SpCas9-HF1 produced zero detectable off-targets for six of the seven sgRNAs that had shown off-targets with wild-type SpCas9, with only a single residual off-target (FANCF site 2, one mismatch in the seed sequence). [s:011] Second, targeted amplicon deep sequencing of 36 GUIDE-seq-identified off-target sites confirmed that wild-type SpCas9 showed statistically significant indel mutations at 35 of 36 sites, while SpCas9-HF1 off-target frequencies were reduced to near-background levels, with Fisher exact tests (Benjamini–Hochberg adjusted) finding significant differences between SpCas9-HF1 and control only at two sites (EMX1-1 off-target 1 and FANCF-3 off-target 1). [s:012] [s:042] Third, on-target activity was confirmed comparable via both EGFP-disruption assays and T7E1 mismatch assays across 37 sgRNAs. [s:008] [s:022] [s:023]

**Where it breaks:** Three of 37 sgRNAs showed essentially no on-target activity with SpCas9-HF1 (EGFP sites 9 and 23, and RUNX1 site 2), and no obvious sequence characteristic explained their failure. [s:008] For atypical homopolymeric or repetitive target sites (VEGFA site 2 and VEGFA site 3), SpCas9-HF1 still could not eliminate all off-targets, though the vast majority were undetected. [s:013] The residual FANCF site 2 off-target (one mismatch in the seed sequence) persisted with SpCas9-HF1 alone and required the additional Y450A substitution in SpCas9-HF4 to reduce to near background. [s:016] The authors note that further biochemical and structural experiments are required to fully define the mechanism, and that alternative models—such as conformational changes during active cleavage complex formation or kinetics of off-target binding—may provide more detailed explanations than the original excess-energy hypothesis alone. [s:018] Finally, the detection limits of existing genome-wide methods mean that SpCas9-HF1 off-target mutations below those thresholds remain unmeasured. [s:017]
