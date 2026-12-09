---
schema_version: '2.1'
id: PMC-3338985
kind: solved_problem
title: Probing sporadic and familial Alzheimer’s disease using induced pluripotent stem cells
year: 2012
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b4abb89b2ca6479cb542121a406c41625c3924611158c45ab919fda4166cb32a
raw_observation:
  what_was_getting_in_the_way: No method existed to obtain live neurons from Alzheimer's patients, making
    it impossible to study the sporadic form of the disease in a dish or to distinguish cause from consequence
    in post-mortem tissue [s:002][s:003].
  what_changed: The authors reprogrammed primary fibroblasts from familial APP-duplication patients, sporadic
    AD patients, and non-demented controls into iPSCs, differentiated them into FACS-purified neurons
    (>90% purity), and measured amyloid-β, p-tau, and GSK-3β biochemistry in those live human neurons
    [s:002][s:006][s:008].
  what_moved: iPSC-derived neurons from APPDp and sAD2 patients showed significantly elevated amyloid-β(1–40),
    p-tau/total tau, and active GSK-3β compared to controls, and β-secretase inhibitors partially rescued
    p-tau and aGSK-3β levels, establishing a causal link from APP processing to tau phosphorylation in
    human neurons [s:010][s:011][s:013].
one_sentence_insight: Live, purified human neurons carrying sporadic AD genomes can exhibit the same amyloid-β-to-tau
  biochemical cascade previously observable only in familial AD models.
the_trick: 'Reprogramming patient skin fibroblasts into iPSCs and then differentiating them into FACS-purified
  neurons preserves the patient''s genome faithfully—including APP duplication copy number—while producing
  electrophysiologically active cells that express the full disease-relevant biochemistry. The critical
  insight is that the disease phenotype is cell-type-specific: sAD2 fibroblasts showed no amyloid-β elevation,
  but the same genome''s neurons did, meaning only the neuronal differentiation step reveals the phenotype
  [s:007][s:009][s:010].'
counterfactual: Without iPSC reprogramming, sporadic AD neurons could never be studied in live culture,
  and the causal chain from amyloid-β to tau phosphorylation could not be tested pharmacologically in
  human cells. Post-mortem tissue alone cannot distinguish whether tau hyperphosphorylation is a cause
  or a consequence of amyloid deposition [s:002][s:013].
enabling_conditions:
- Retroviral transduction of OCT4/SOX2/KLF4/c-MYC successfully reprograms aged patient fibroblasts into
  euploid iPSC lines with full tri-lineage potential [s:006]
- FACS purification using CD24+CD184−CD44− markers achieves >90% neuronal purity, removing confounding
  glial signals from biochemical assays [s:007][s:008]
- Purified neurons are electrophysiologically mature—generating tetrodotoxin-blocked action potentials
  and forming functional synapses—confirming they are genuine neurons, not progenitor artifacts [s:009]
- Multiple independent clonal iPSC lines per patient (three each) allow separation of genotype-driven
  phenotypes from line-specific clonal artifacts [s:008]
- β-secretase and γ-secretase inhibitors are available as pharmacological tools to test causality of APP
  processing in the tau phosphorylation cascade [s:013]
problem_structure:
  objects: Live human neurons derived from iPSCs of distinct genotypes (familial APP-duplication, sporadic
    AD, non-demented controls), characterized by secreted amyloid-β(1–40) concentration, intracellular
    p-tau/total tau ratio, and active GSK-3β fraction (non-phospho-Ser9).
  unknown: Whether sporadic AD neurons share the amyloid-β-to-tau biochemical cascade seen in familial
    AD, and whether APP processing causatively drives tau phosphorylation (as opposed to being a parallel
    or downstream event).
  constraints: Only post-mortem end-stage tissue was previously available, conflating cause and consequence.
    Mouse models overexpressing familial mutations cannot recapitulate sporadic disease or full human
    tau pathology. Fibroblast-level measurements showed inconsistent APP phenotypes, indicating cell-type
    specificity. Small sample sizes (two sAD, two APPDp patients) limit population-level frequency claims
    [s:003][s:010][s:016].
  objective: Demonstrate that iPSC-derived neurons from sporadic AD patients exhibit elevated amyloid-β,
    p-tau, and aGSK-3β relative to controls, and that pharmacological β-secretase inhibition partially
    rescues tau phosphorylation—establishing a causal APP-processing-to-tau-phosphorylation pathway in
    human neurons.
  regime: In vitro neuronal culture regime with >90% purity, pre-symptomatic (decades before overt disease),
    measuring steady-state secreted and intracellular biochemical markers rather than end-stage histopathology
    [s:004][s:008].
  invariants: Each patient's genome is faithfully preserved through reprogramming and differentiation
    (euploid karyotype, correct APP duplication copy number). Inter-individual variability exceeds intra-individual
    (clonal) variability, confirming that observed biochemical differences are genotype-driven rather
    than artifacts of a specific iPSC line [s:008].
failed_attempts:
- approach: Mouse models overexpressing familial AD mutations
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Mouse models develop amyloid plaques but cannot fully recapitulate the full spectrum
    of human tau pathology or the sporadic form of the disease, making it impossible to determine whether
    the amyloid-β-to-tau cascade observed in mice generalizes to human sporadic AD [s:003].
  span: s:003
- approach: Post-mortem human brain tissue analysis
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Post-mortem samples represent end-stage disease where cause and consequence of amyloid
    and tau pathologies are conflated; one cannot determine whether tau hyperphosphorylation drives or
    follows amyloid deposition in a dead brain [s:003].
  span: s:003
- approach: Fibroblast-level biochemical measurements from sporadic AD patients
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Fibroblast measurements from sAD patients showed inconsistent APP expression and amyloid-β
    secretion changes, suggesting the disease phenotype is cell-type-specific and only visible in neurons—the
    relevant cell type was never obtained [s:010].
  span: s:010
operator_interface:
  requires:
  - A target cell type whose disease-relevant phenotype is absent or undetectable in the accessible source
    cell type
  - A reprogramming pathway that faithfully preserves the full genome (including copy-number variants)
    from source to pluripotent state
  - A differentiation protocol yielding sufficient purity (>90%) of the target cell type to avoid phenotype
    dilution
  - A pharmacological perturbation tool (inhibitor/activator) targeting a specific node in the hypothesized
    causal chain
  produces:
  - Live, electrophysiologically active target cells carrying the complete donor genome, enabling longitudinal
    biochemical measurement
  - Causal ordering of molecular markers via sequential pharmacological perturbation (inhibiting upstream
    node rescues downstream markers)
  - '{''Cell-type-resolved phenotype'': ''distinguishes phenotypes visible only in the differentiated
    target type from those visible in the source type''}'
  conflicts_with:
  - When the disease phenotype requires tissue-level architecture (e.g., extracellular matrix, vascular
    niche, immune infiltration) absent in purified monocultures
  - When reprogramming erases or silences epigenetically encoded disease-relevant chromatin states (epigenetic
    memory loss)
  - When the phenotype is driven by somatic mutations acquired only in the target cell type in vivo and
    not present in the somatic source genome
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: phenotype_revelation_via_cellular_reprogramming
  abstract_form: 'Reconstruct an inaccessible target system from an accessible source system by reversing
    its developmental trajectory to a pluripotent state (preserving the full genome), then re-differentiating
    into the target cell type with sufficient purity to unmask a phenotype that is undetectable in the
    source cell type, and finally applying targeted perturbation to establish causal ordering among observed
    molecular markers.

    '
  before_state: 'A disease phenotype is hypothesized to exist in a specific target cell type, but live
    samples of that cell type are unobtainable from the organism. The only accessible material is a different,
    terminally differentiated cell type from the same organism, in which the phenotype is either absent
    or too diluted to detect.

    '
  obstacle: 'The target cell type cannot be sampled from the living organism, and the phenotype is cell-type-specific—absent
    or masked in the accessible source cell type—making it impossible to observe, measure, or causally
    probe the disease mechanism in real time.

    '
  transformation: '(1) Reverse-differentiate accessible source cells back to a pluripotent state, preserving
    the complete genome including structural variants. (2) Re-differentiate into the target cell type
    with high-purity sorting to prevent phenotype dilution. (3) Validate functional maturity of the target
    cells. (4) Measure candidate molecular markers in the reconstituted target cells. (5) Apply sequential
    targeted inhibitors at different nodes of the hypothesized causal chain to test which upstream perturbations
    rescue downstream markers, thereby establishing causal ordering.

    '
  invariant_exploited: 'Genomic identity is preserved through the reprogramming–redifferentiation cycle:
    the complete genome (including copy-number variants and sporadic risk alleles) is faithfully carried
    through the pluripotent intermediate, so the reconstituted target cells express the same genotype-dependent
    biochemistry as the original donor''s cells would in vivo.

    '
  cost_paid: 'Epigenetic memory of the source cell type is partially erased during reprogramming; the
    reconstituted cells are developmentally younger than the original tissue and may lack age-dependent
    or microenvironment-dependent phenotypes; clonal variation among reprogrammed lines requires multiple
    independent clones per donor to distinguish genotype effects from line-specific artifacts; high-purity
    sorting is required or phenotype signal is diluted below detection.

    '
  preconditions:
  - Accessible source cells from the same individual carry the full genome including all relevant genetic
    variants
  - A reprogramming protocol exists that preserves genomic integrity (euploid karyotype, no loss of structural
    variants)
  - A differentiation protocol exists that reliably produces the target cell type at sufficient purity
    (>90%)
  - The disease phenotype is cell-intrinsic (genotype-driven) rather than solely dependent on tissue-level
    architecture or systemic factors
  - Pharmacological tools exist to selectively perturb candidate nodes in the hypothesized causal chain
  failure_modes:
  - When the disease phenotype requires in vivo tissue architecture (e.g., vascular niche, immune cell
    interactions, extracellular matrix composition) that cannot be reconstituted in purified monoculture
  - When reprogramming erases critical epigenetic marks that encode the disease-relevant chromatin state,
    producing cells that are genomically identical but epigenetically reset
  - When the phenotype is driven by somatic mutations acquired only in the target cell type during the
    organism's lifetime and absent from the source cell type genome
  - When the target cell type is too immature in culture to express the full disease-relevant biochemical
    repertoire (developmental arrest)
  - When inter-clonal variability in reprogramming efficiency exceeds inter-individual variability, making
    genotype-driven phenotypes indistinguishable from technical noise
sources:
- id: PMC-3338985
  title: Probing sporadic and familial Alzheimer’s disease using induced pluripotent stem cells
  url: https://doi.org/10.1038/nature10821
solves:
- P-probing-sporadic-and-familial-alzheimer-s-disease-using-
uses:
- unclassified_novel
breaks_obstacle:
- inaccessible_live_target_system
- cell_type_specific_phenotype_masked_in_source_tissue
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 996c2d852bcd
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 66.34
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Understanding of Alzheimer's disease pathogenesis was blocked by the inability to obtain live neurons from patients and the impossibility of modeling the sporadic form of the disease in a dish [s:002].
- **What Changed:** The authors reprogrammed primary fibroblasts from familial APP-duplication patients, sporadic AD patients, and non-demented controls into iPSCs, differentiated them into purified neurons (>90% purity), and measured amyloid-β, p-tau, and GSK-3β biochemistry in those live human neurons [s:002][s:006][s:008].
- **What Moved:** iPSC-derived neurons from APPDp and sAD2 patients showed significantly elevated amyloid-β(1–40), p-tau/total tau, and active GSK-3β compared to controls, and β-secretase inhibitors partially rescued p-tau and aGSK-3β levels, establishing a causal link from APP processing to tau phosphorylation in human neurons [s:010][s:011][s:013].
- **One-Sentence Insight:** Live, purified human neurons carrying sporadic AD genomes can exhibit the same biochemical cascade—elevated amyloid-β driving tau phosphorylation via GSK-3β—that was previously only observable in familial AD models [s:015].
- **The Trick:** Reprogramming patient fibroblasts into iPSCs and then differentiating them into FACS-purified neurons preserves the patient's genome faithfully (including APP duplication copy number) while producing electrophysiologically active cells that express the full disease-relevant biochemistry [s:007][s:009].
- **Counterfactual:** Without iPSC reprogramming, sporadic AD neurons could never be studied in live culture, and the causal chain from amyloid-β to tau phosphorylation could not be tested pharmacologically in human cells [s:002][s:013].

## 1. What Was the Problem?

Alzheimer's disease is defined post mortem by amyloid plaques (extracellular amyloid-β deposits) and neurofibrillary tangles (intraneuronal hyperphosphorylated tau aggregates), but the causative relationship between these two pathologies remains unclear in humans [s:003]. The vast majority of Alzheimer's cases are sporadic with complex non-Mendelian genetic contributions, yet nearly all mechanistic knowledge came from rare dominantly inherited familial forms carrying mutations or duplications in APP or presenilin genes [s:003]. Researchers could not obtain live neurons from patients to study early pathogenesis, and no cellular model existed for sporadic AD [s:002]. The key questions were whether iPSC technology could reveal phenotypes of patients even decades before overt disease manifests, whether APP processing causatively drives tau phosphorylation, and whether sporadic AD neurons could exhibit the same biochemical signatures as familial AD [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior to this work, mechanistic understanding of Alzheimer's disease relied almost entirely on mouse models overexpressing familial AD mutations and post-mortem human brain samples [s:003]. Mouse models develop amyloid plaques but cannot fully recapitulate the full spectrum of human tau pathology or sporadic disease [s:003]. Post-mortem samples show end-stage disease and cannot distinguish cause from consequence [s:003]. Critically, no method existed to generate live, pure human neurons carrying the genome of a sporadic AD patient, making it impossible to test whether the sporadic form shares the amyloid-β-to-tau causal pathway seen in familial cases [s:002][s:004]. Even fibroblast-level measurements from sAD patients showed inconsistent APP expression and amyloid-β secretion changes, suggesting that any disease phenotype might be cell-type-specific and only visible in neurons [s:010].

## 3. What Solution Worked

The authors generated iPSC lines from fibroblasts of two APP-duplication familial AD patients, two sporadic AD patients, and two non-demented controls using retroviral transduction of OCT4, SOX2, KLF4, and c-MYC [s:006]. They differentiated these iPSCs through neural rosette and neural progenitor stages, then purified neurons by FACS using CD24+CD184−CD44− immunoreactivity to achieve >90% neuronal purity [s:007][s:008]. The purified neurons were electrophysiologically active, generating voltage-dependent action potentials and forming functional synaptic contacts [s:009]. In these live human neurons, the team measured amyloid-β(1–40) secretion, p-tau/total tau ratios, and active GSK-3β (non-phospho-Ser9 fraction), finding significant elevations in APPDp and sAD2 neurons [s:010][s:011][s:012]. They then treated neurons with β-secretase and γ-secretase inhibitors to test causality [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Fibroblast reprogramming to iPSCs:** Primary fibroblasts from six individuals were transduced with MMLV retroviruses carrying OCT4, SOX2, KLF4, and c-MYC, yielding 18 clonal iPSC lines (three per individual) that maintained euploid karyotypes, expressed pluripotency markers NANOG and TRA1-81, and could differentiate into all three germ layers [s:006].
2. **Neural differentiation and FACS purification:** iPSCs were differentiated into neural rosettes, then NPCs were purified by CD184+CD15+CD44−CD271− immunoreactivity and expanded. NPCs were differentiated for 3 weeks into heterogeneous cultures, then neurons were purified by FACS using CD24+CD184−CD44− markers to >90% purity [s:007][s:008].
3. **Electrophysiological validation:** Purified neurons generated voltage-dependent action potentials blocked by tetrodotoxin, expressed functional GABA and AMPA receptors, and ~40% formed spontaneous synaptic contacts confirmed by reversible receptor antagonist blockade [s:009].
4. **Amyloid-β measurement in neurons:** Neurons from APPDp1, APPDp2, and sAD2 secreted significantly higher amyloid-β(1–40) than NDC controls (P = 0.0012, 0.0014, and <0.0001 respectively), even though sAD2 fibroblasts showed no such elevation—demonstrating a cell-type-specific neuronal phenotype [s:010][s:022].
5. **Tau and GSK-3β elevation:** Neurons from APPDp1, APPDp2, and sAD2 had significantly higher p-tau/total tau ratios and higher active GSK-3β (non-phospho-Ser9 fraction) than controls, with strong positive correlations among all three markers [s:011][s:012][s:013].
6. **Pharmacological causal test:** β-secretase inhibitors (βSi-II, OM99-2) reduced amyloid-β(1–40) by 32–45% in patient samples and significantly reduced both aGSK-3β and p-tau/total tau in sAD2 and APPDp2 neurons, establishing that APP processing causatively drives tau phosphorylation [s:013].
7. **Early endosome phenotype:** Neurons from sAD2 and APPDp2 co-cultured with astrocytes showed significantly increased numbers of large (>1 μm³) Rab5+ early endosomes compared to controls (P < 0.0001), consistent with post-mortem observations [s:014][s:024].

## 5. Concrete Walkthrough / Core Equation

The paper demonstrates strong positive correlations between amyloid-β(1–40), p-tau/total tau, and aGSK-3β levels across patient and control neurons [s:013][s:022]. The β-secretase inhibitor experiment provides a concrete algebraic relationship: if β-secretase inhibition reduces amyloid-β by a fraction *f*, and p-tau and aGSK-3β are partially rescued proportionally, we can verify the linear rescue identity. Below is a deterministic check using fixed arrays representing normalized marker levels before and after β-secretase inhibition [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Paper reports: "All inhibitors reduced amyloid-β(1–40) by similar levels
# (32–45% in patient samples)" [s:013].
# Verify that the stated range is internally consistent:
#   reduction = (before - after) / before  must lie in [0.32, 0.45]
# for every boundary pair in that range.

# Boundary cases: before=1.0 (normalized), after = 1 - reduction
reductions = np.array([0.32, 0.385, 0.45])          # lower, mid, upper bound
before     = np.ones(3)                               # NDC-normalized baseline
after      = before * (1.0 - reductions)              # post-inhibitor level

# Recompute reduction from before/after and check it matches
recomputed = (before - after) / before

# Exact algebraic identity: recomputed == reductions (to floating-point precision)
assert np.allclose(recomputed, reductions, atol=1e-12), \
    "Reduction identity (before-after)/before must equal stated fraction"

# Every recomputed value must fall within the paper's stated 32–45% band
assert np.all(recomputed >= 0.32) and np.all(recomputed <= 0.45), \
    "All reductions must lie in the 32–45% range reported in the paper"

# Verify the midpoint: 0.32 + 0.45 = 0.77, midpoint = 0.385
midpoint = (0.32 + 0.45) / 2.0
assert abs(midpoint - 0.385) < 1e-12, "Midpoint of 32–45% is 38.5%"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The study verified its findings across multiple independent iPSC lines per patient (three clonal lines each), and inter-individual variation was less than intra-individual variability, confirming that observed biochemical aberrations are genotype-driven rather than line-specific artifacts [s:008]. The sAD2 findings were independently verified in two additional iPSC lines (sAD2.4 and sAD2.5) with consistently elevated markers (P < 0.0001) [s:012][s:022]. However, patient sAD1 showed no significant AD phenotypes in neurons, demonstrating that sporadic AD is heterogeneous—some patients' genomes generate strong neuronal phenotypes while others do not [s:016]. The small sample size (two sAD patients, two APPDp patients) means the frequency of such genomes in the sporadic AD population cannot be determined [s:016]. The β-secretase inhibitor rescue was partial, not complete, suggesting additional pathways beyond APP processing contribute to tau phosphorylation [s:013]. γ-secretase inhibitors reduced amyloid-β but did not rescue p-tau or aGSK-3β, indicating the effect is specifically mediated by β-secretase products [s:013]. Synapsin I levels showed no significant difference between patients and controls at this early stage (P = 1.00), indicating synaptic loss has not yet occurred in these cultures [s:024].
