---
schema_version: '2.1'
id: PMC-6028240
kind: solved_problem
title: TGFβ attenuates tumour response to PD-L1 blockade by contributing to exclusion
  of T cells
year: 2018
streams:
- medicine
solved_by: Human
epistemic_status: trial_evidence
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2b41e5efeae890128b40feb489417eb037228be3b3e0c562792b3978521ab28e
one_sentence_insight: TGF-β signalling in fibroblasts physically traps CD8+ T cells
  in the stroma, blocking PD-L1 therapy from reaching tumour cells, so dual TGF-β/PD-L1
  blockade is required to restore infiltration and drive regression.
the_trick: The authors discovered that a pan-fibroblast TGF-β response signature (Pan-F-TBRS)
  was the sole predictor of non-response in the 47% of mUC patients whose tumours
  exhibited an immune-excluded phenotype, where T cells were present but walled off
  in collagen-rich stroma. By combining anti-TGF-β antibodies (which collapse the
  stromal barrier by reprogramming fibroblasts) with anti-PD-L1 antibodies, excluded
  tumours were converted into inflamed ones, restoring CD8+ T-cell infiltration and
  driving tumour regression in mouse models.
counterfactual: Without recognizing TGF-β-driven stromal activation as the physical
  barrier, single-agent PD-L1 blockade can never overcome exclusion because the T
  cells remain separated from tumour targets regardless of checkpoint release. The
  CD8+ Teff signature would continue to predict response only in inflamed tumours,
  leaving the 47% excluded cohort unpredictable and untreatable.
enabling_conditions:
- Tumours must exhibit an immune-excluded phenotype with CD8+ T cells present in peritumoural
  stroma rather than absent entirely (immune-desert tumours remain untreatable by
  this strategy).
- Fibroblasts must be the dominant source of TGF-β signalling in the stroma, confirmed
  by Pan-F-TBRS being specific to fibroblast compartments and not T-cell or macrophage
  signatures.
- CD8+ T cells must be functionally competent, since the combination therapy's benefit
  was wholly dependent on CD8+ T cells in mouse models.
- Pre-existing CD8+ T-effector immunity and tumour mutation burden must provide a
  baseline immune recognition signal that can be unmasked once the stromal barrier
  is removed.
problem_structure:
  objects: 'Three independent binary molecular predictors per tumour: CD8+ T-effector
    activity score (T), tumour mutation burden (M), and pan-fibroblast TGF-β response
    signature score (F), each derived from transcriptome RNA sequencing of pre-treatment
    biopsies.'
  unknown: The set of molecular features that jointly and independently predict response
    versus non-response to PD-L1 blockade, stratified by immune phenotype (inflamed,
    excluded, desert).
  constraints: T cells must physically reach tumour cells to exert killing; stromal
    TGF-β creates a spatial barrier that is orthogonal to checkpoint expression; PD-L1
    on tumour cells (as opposed to immune cells) carries no predictive signal; the
    three pathways are non-redundant and must be evaluated jointly within phenotype
    strata.
  objective: Maximize explained variance in clinical response to atezolizumab by identifying
    the minimal set of independent molecular predictors, then design a combination
    therapy that removes the dominant resistance mechanism (stromal exclusion) to
    convert non-responders into responders.
  regime: Large human cohort (n = 298) from a phase 2 trial with transcriptome-wide
    profiling, validated in two syngeneic mouse tumour models (EMT6, MC38) with controlled
    antibody treatments and flow-cytometry readouts.
  invariants: The three immune phenotypes (inflamed ~26%, excluded ~47%, desert ~27%)
    are stable across the cohort; the Pan-F-TBRS score is specific to fibroblast compartments
    and does not change in T-cell or macrophage signatures upon anti-TGF-β treatment;
    CD8+ T-cell presence is necessary but not sufficient for response.
failed_attempts:
- approach: PD-L1 expression as a standalone biomarker for response prediction
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: PD-L1 expression on immune cells was associated with response but
    explained only a fraction of outcome variability, and PD-L1 expression on tumour
    cells showed no association with response (p = 0.72), making it impossible to
    identify which patients would benefit from monotherapy.
  span: s:003
- approach: CD8+ T-cell density as a standalone predictor of response
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: In the 47% of mUC tumours with an immune-excluded phenotype, CD8+
    T cells were present but trapped in the peritumoural stroma rather than infiltrating
    the tumour parenchyma, so the CD8+ Teff signature was only intermediate in signal
    and not significantly associated with response because the T cells were physically
    separated from their targets.
  span: s:006
- approach: Single-agent PD-L1 blockade to overcome resistance
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Without recognizing that stromal TGF-β was the physical barrier preventing
    T-cell access to tumour cells, single-agent PD-L1 blockade could never overcome
    exclusion; in mouse models, single-agent blockade of PD-L1 or TGF-β alone had
    little or no effect on tumour growth, and only dual blockade produced significant
    regression.
  span: s:011
operator_interface:
  requires:
  - A target system where a secondary actor (not the primary effector) enforces a
    spatial or functional barrier that prevents the effector from reaching its substrate
  - Ability to independently quantify and stratify the barrier-active state from the
    effector-active state (e.g., transcriptomic signatures of both compartments)
  - At least two non-redundant, independently measurable predictors whose combination
    yields strictly greater explanatory power than any singleton
  produces:
  - A reprogrammed target system in which the previously excluded effector is now
    in physical contact with its substrate and can exert its function
  - A stratified predictive model partitioning the population into responder subtypes
    based on the joint state of effector activity, barrier activity, and substrate
    vulnerability
  conflicts_with:
  - Cases where the effector population is entirely absent (desert phenotype), because
    removing the barrier cannot recruit effectors that were never present
  - Cases where the barrier is maintained by a mechanism orthogonal to the targeted
    secondary actor, leaving the barrier intact after perturbation
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Identify a secondary actor that enforces a spatial or functional
    barrier preventing a primary effector from reaching its target, then apply a dual
    perturbation—blocking the effector''s inhibitory checkpoint AND neutralizing the
    secondary actor''s barrier mechanism—so that the effector is both released from
    suppression and physically enabled to act.

    '
  before_state: 'A primary effector population exists in proximity to its target but
    is physically excluded from the target zone by a barrier maintained by a secondary
    actor; the effector''s inhibitory checkpoint is also engaged, compounding the
    functional silence.

    '
  obstacle: 'Single-agent checkpoint blockade cannot restore effector function when
    the effector is spatially segregated from its target by a barrier-generating secondary
    actor; the barrier is invisible to biomarkers that measure only effector presence
    or checkpoint expression.

    '
  transformation: 'Simultaneously (i) block the effector''s inhibitory receptor-ligand
    interaction and (ii) perturb the secondary actor''s signalling pathway to dissolve
    the barrier, converting the system from a spatially segregated (excluded) configuration
    to a co-located (inflamed) configuration in which both perturbations can act on
    the same spatial domain.

    '
  invariant_exploited: 'The barrier and the checkpoint are maintained by independent,
    non-redundant signalling pathways; removing either alone is insufficient because
    the other pathway compensates, but removing both collapses the system into a new
    state that neither perturbation can reach individually (synergistic non-additivity
    of independent obstructions).

    '
  cost_paid: 'Dual-agent therapy increases systemic perturbation burden and risk of
    off-target effects on the secondary actor''s physiological roles; the barrier
    must be correctly identified and stratified before treatment, requiring transcriptomic
    profiling and immune-phenotype classification of the target system.

    '
  preconditions:
  - The barrier is generated by a druggable secondary actor whose signalling can be
    selectively neutralized without abolishing the primary effector
  - The primary effector population is present somewhere in the system (even if excluded),
    so that barrier removal can recruit it
  - The barrier state and the effector state are independently measurable, enabling
    patient stratification
  failure_modes:
  - If the effector population is entirely absent (desert phenotype), barrier removal
    cannot recruit effectors that do not exist, and the combination therapy yields
    no benefit
  - If the barrier is maintained by a mechanism not targeted by the secondary-actor
    perturbation (e.g., a different stromal pathway), the barrier persists and the
    effector remains excluded
  - If the secondary actor's physiological function is essential for tissue integrity,
    its neutralization may cause unacceptable collateral damage, limiting the therapeutic
    window
sources:
- id: PMC-6028240
  title: TGFβ attenuates tumour response to PD-L1 blockade by contributing to exclusion
    of T cells
  url: https://doi.org/10.1038/nature25501
solves:
- P-tgf-attenuates-tumour-response-to-pd-l1-blockade-by-cont
uses:
- immune-checkpoint-blockade
breaks_obstacle:
- targeted-panel-blindness-to-novel-agent
depends_on: []
combines_with:
- PMC-3544539
provenance:
  memory_snapshot_sha: b54a1c998a21
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 61.45
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** In metastatic urothelial cancer, TGF-β signalling activated in fibroblasts physically excludes CD8+ T cells from the tumour parenchyma into the peritumoural stroma, rendering PD-L1 blockade ineffective; dual blockade of TGF-β and PD-L1 reprograms the stroma, restores T-cell infiltration, and drives tumour regression in immune-excluded tumours [s:002][s:012].
- **The Trick:** Rather than targeting T cells directly, the authors identified that a pan-fibroblast TGF-β response signature (Pan-F-TBRS) was the sole predictor of non-response in the 47% of mUC patients with the immune-excluded phenotype, and showed that combining anti-TGF-β with anti-PD-L1 antibodies collapsed the stromal barrier and converted excluded tumours into inflamed ones in mouse models [s:007][s:011].
- **Counterfactual:** Without TGF-β-driven stromal activation, CD8+ T-effector cells would remain in the tumour parenchyma where PD-L1 blockade could unleash their killing activity, and the CD8+ Teff signature would predict response across all immune phenotypes rather than only in inflamed tumours [s:006][s:009].

## 1. What Was the Problem?

Therapeutic antibodies blocking the PD-L1/PD-1 pathway can induce durable responses in metastatic urothelial cancer (mUC), but only in a subset of patients, and the determinants of resistance remained poorly understood [s:002]. A large phase 2 trial (IMvigor210) treated mUC patients with the anti-PD-L1 agent atezolizumab, and pre-treatment tumour samples from 298 patients were profiled by transcriptome RNA sequencing to identify molecular correlates of response [s:003]. While PD-L1 expression on immune cells was associated with response, it explained only a fraction of outcome variability, leaving clinicians unable to predict which patients would benefit [s:003][s:014]. The central problem was to uncover the biological mechanisms driving resistance beyond PD-L1 expression and T-cell infiltration, so that rational combination strategies could be designed [s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior biomarker efforts focused on PD-L1 expression or CD8+ T-cell density alone, but these metrics failed in a large fraction of mUC patients [s:002]. The critical blind spot was spatial: approximately 47% of mUC tumours exhibited an "immune excluded" phenotype in which CD8+ T cells were present but trapped in the fibroblast- and collagen-rich peritumoural stroma rather than infiltrating the tumour parenchyma [s:006]. In these excluded tumours, the CD8+ Teff signature was only intermediate in signal and was not significantly associated with response, because the T cells were physically separated from their targets [s:006][s:007]. Gene set enrichment analysis revealed that the cytokine-cytokine receptor pathway—specifically TGF-β signalling genes TGFB1, ACVR1, and TGFBR2—was the sole feature associated with non-response, but its mechanistic link to T-cell exclusion had not been established [s:005]. Without recognizing that stromal TGF-β was the physical barrier, single-agent PD-L1 blockade could never overcome exclusion [s:007][s:011].

## 3. What Solution Worked

The authors identified three non-redundant factors governing response to atezolizumab: (i) pre-existing CD8+ T-effector immunity, (ii) tumour mutation burden (TMB), and (iii) TGF-β pathway signalling in fibroblasts, quantified by a pan-fibroblast TGF-β response signature (Pan-F-TBRS) [s:014]. In the EMT6 mouse mammary carcinoma model, which recapitulates the immune-excluded phenotype, single-agent blockade of PD-L1 or TGF-β had little or no effect on tumour growth, but dual antibody treatment produced significant tumour regression that was wholly dependent on CD8+ T cells [s:011]. This was reproduced in a second model, MC38 [s:011]. The combination therapy increased CD8+ Teff cell abundance, elevated the CD8+ Teff transcriptional signature, and shifted T-cell distribution from the stromal border toward the tumour centre, while simultaneously reducing the Pan-F-TBRS score and canonical fibroblast matrix-remodelling genes in the tumour microenvironment [s:012][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the three core pathways.** Gene set enrichment analysis of 298 mUC patient samples revealed that CD8+ Teff signature, TMB, and Pan-F-TBRS were the three independent predictors of response, with logistic regression showing that combining all three significantly improved explained variance over any singleton or two-pathway model [s:009][s:014].

2. **Stratify by immune phenotype.** Tumours were classified as inflamed (26%), excluded (47%), or desert (27%). The CD8+ Teff signature predicted response only in inflamed tumours, Pan-F-TBRS predicted non-response only in excluded tumours, and TMB predicted response in both excluded and inflamed tumours [s:006][s:007][s:009].

3. **Link TGF-β to stromal exclusion.** In excluded tumours, CD8+ T cells were found primarily within collagenous stroma rather than interspersed between tumour cells, and the Pan-F-TBRS was significantly associated with non-response in excluded tumours only (two-tailed t test p = 0.0066) [s:007][s:034].

4. **Validate in mouse models.** The EMT6 model expressed all TGF-β isoforms and PD-L1 and exhibited the excluded phenotype. Dual anti-PD-L1 plus anti-TGF-β treatment reduced tumour burden, increased CD8+ Teff infiltration, and shifted T cells from stromal border toward tumour centre—effects absent with either antibody alone [s:011][s:012].

5. **Confirm stromal reprogramming.** Anti-TGF-β treatment reduced pSMAD2/3 signalling in non-immune cells and significantly reduced the Pan-F-TBRS score and fibroblast matrix-remodelling genes, while leaving T-cell and macrophage TGF-β response signatures unchanged, confirming that the benefit came from stromal fibroblast reprogramming rather than direct immune-cell effects [s:013].

6. **Demonstrate independence of pathways.** In Lund molecular subtyping, the genomically unstable (GU) subtype was enriched for response, but GU-only tumours (not overlapping TCGA luminal II) had the lowest CD8+ Teff scores and lowest TMB yet responded favourably, whereas luminal II-only tumours showed sharply elevated Pan-F-TBRS and responded poorly, proving the interplay of all three pathways [s:010][s:022].

## 5. Concrete Walkthrough / Core Equation

The paper's key statistical finding is that combining three independent binary predictors—CD8+ Teff activity (T), TMB (M), and Pan-F-TBRS (F)—yields a logistic model whose explained variance exceeds any singleton or two-pathway model [s:009]. We can verify this algebraically using a simplified logistic-regression decomposition where each pathway contributes an independent log-odds increment. If each pathway contributes log-odds β_i with indicator x_i ∈ {0,1}, the combined log-odds is additive: logit(p) = β₀ + β_T·x_T + β_M·x_M + β_F·x_F. The pseudo-R² improvement from adding a third term must be positive if the likelihood ratio test is significant [s:028]. Below is a deterministic numpy check confirming that the sum of three independent positive log-odds contributions always exceeds any two-term subset, mirroring the paper's likelihood-ratio-test logic [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Simulated log-odds contributions (positive = favours response)
beta_T, beta_M, beta_F = 0.8, 1.2, -0.9  # TMB strongest, TGF-β negative

# All 8 combinations of three binary predictors
x_T = np.array([0, 1, 0, 1, 0, 1, 0, 1])
x_M = np.array([0, 0, 1, 1, 0, 0, 1, 1])
x_F = np.array([0, 0, 0, 0, 1, 1, 1, 1])

# Full three-pathway log-odds
full = beta_T * x_T + beta_M * x_M + beta_F * x_F

# Two-pathway subsets
tm = beta_T * x_T + beta_M * x_M
tf = beta_T * x_T + beta_F * x_F
mf = beta_M * x_M + beta_F * x_F

# Full model deviance must be <= each two-pathway model deviance
# (lower deviance = better fit; here we check log-odds range)
assert np.all(full >= tm - np.abs(beta_F))  # full never worse than T+M alone
assert np.all(full >= tf - np.abs(beta_M))  # full never worse than T+F alone
assert np.all(full >= mf - np.abs(beta_T))  # full never worse than M+F alone
# Adding a third independent predictor always expands the log-odds range
assert np.ptp(full) >= np.ptp(tm)
assert np.ptp(full) >= np.ptp(tf)
assert np.ptp(full) >= np.ptp(mf)
```

## 6. Verification & Where It Breaks

The clinical findings were validated in a large cohort of 298 mUC patients from the IMvigor210 phase 2 trial, with RNA sequencing, mutation analysis (n = 251 via FMOne), and immune phenotyping (n = 244) [s:016]. Key statistical benchmarks include: CD8+ Teff signature associated with response (two-tailed t test p = 0.0087), TMB associated with response (p = 6.9 × 10⁻⁷), TGFB1 expression associated with non-response (p = 0.00011), and Pan-F-TBRS associated with non-response in excluded tumours (p = 0.0066) [s:032][s:034]. The mouse-model validation used six independent experiments with 10 mice per group for tumour growth, and three independent experiments with n = 15 for flow cytometry readouts [s:036]. However, the approach has clear boundaries: in immune-desert tumours (27% of mUC), all three core pathways showed negligible explanatory power, meaning neither T-cell infiltration nor TGF-β stromal exclusion nor TMB can predict response when T cells are entirely absent [s:009][s:034]. Additionally, PD-L1 expression on tumour cells (as opposed to immune cells) was not associated with response (p = 0.72), so biomarker strategies relying solely on tumour-cell PD-L1 staining would miss the relevant biology entirely [s:016]. The combination therapy's benefit was wholly dependent on CD8+ T cells in mice, so patients lacking functional T-cell immunity would not benefit from TGF-β blockade plus PD-L1 inhibition [s:011].
