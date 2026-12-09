---
schema_version: '2.1'
id: PMC-5706658
kind: solved_problem
title: RNA targeting with CRISPR–Cas13
year: 2017
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c49238603b378f6b9153d13e4f11dd1f689f8e8641e794b2761c5588bb20d412
raw_observation:
  what_was_getting_in_the_way: RNA interference knocks down transcripts but causes hundreds of off-target
    effects detectable by transcriptome-wide sequencing, and visualizing RNAs in live cells requires introducing
    exogenous fluorescent tags into the transcript itself [s:001][s:010].
  what_changed: The authors screened fifteen Cas13a orthologs in bacteria, identified LwaCas13a as the
    most active, and demonstrated it can be expressed in mammalian cells for programmable RNA knockdown
    and binding [s:002][s:001].
  what_moved: LwaCas13a achieved comparable knockdown to RNAi (83.9% for CXCR4, 57.5% for KRAS) but with
    zero sequence-specific off-targets in transcriptome-wide RNA-seq versus hundreds for position-matched
    shRNAs [s:005][s:010].
one_sentence_insight: A single RNA-guided RNase (Cas13a) replaces both RNAi knockdown and exogenous-tag
  imaging by switching between catalytically active and catalytically dead forms.
the_trick: Catalytically dead dCas13a retains programmable RNA binding without cleavage, enabling live-cell
  transcript tracking via a negative-feedback re-localization circuit. The key unlock was screening fifteen
  orthologs to find LwaCas13a, which showed robust cleavage activity in bacteria and mammalian cells without
  the collateral (non-specific RNase) activity that confounded prior Cas13 work.
counterfactual: Without the ortholog screening step, the authors might have defaulted to the previously
  characterized LshCas13a, which showed dramatically lower cleavage efficiency than LwaCas13a in both
  bacterial survival assays and in vitro cleavage reactions [s:002][s:003].
enabling_conditions:
- LwaCas13a ortholog identified as most active among fifteen candidates via ampicillin-resistance bacterial
  assay
- Mammalian codon optimization with msfGFP fusions and nuclear export/localization sequences for compartment-specific
  targeting
- Catalytically dead dCas13a (R474A/R1046A HEPN mutations) retains RNA binding without cleavage for imaging
  mode
- No collateral non-specific RNase activity in mammalian cells, confirmed by RNA integrity, stress response,
  and growth assays
- tRNA promoter-driven guide expression enabling multiplexed guide arrays from a single transcript
problem_structure:
  objects: RNA transcripts (endogenous mRNAs, lncRNAs, reporter constructs), guide RNAs (28-nt spacers),
    Cas13a ribonucleoprotein complexes, and fluorescent reporter circuits.
  unknown: Which Cas13a ortholog achieves programmable, specific, and potent RNA knockdown in mammalian
    cells without collateral damage or off-target effects.
  constraints: Guides must be expressed from Pol III/Pol II promoters in mammalian cells; PFS motif requirements
    vary by ortholog; transcripts reside in distinct compartments (nuclear vs cytoplasmic) requiring compartment-specific
    effector localization; off-target effects must be minimized below shRNA baseline.
  objective: Maximize on-target knockdown efficiency while minimizing sequence-specific off-target effects,
    and extend functionality to nuclear transcripts inaccessible to RNAi.
  regime: Mammalian cellular context with heterologous expression; transcriptome-wide specificity measured
    by RNA-seq at standard sequencing depth.
  invariants: Guide-RNA complementarity determines target selection; HEPN domain catalytic residues are
    required for cleavage but dispensable for binding; LwaCas13a shows no PFS motif requirement unlike
    LshCas13a.
failed_attempts:
- approach: RNA interference (RNAi) with siRNA/shRNA guides
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Partial complementarity between the siRNA guide and unintended transcripts caused hundreds
    of spurious knockdowns detectable by transcriptome-wide sequencing, making it impossible to distinguish
    on-target from off-target effects [s:010].
  span: s:010
- approach: RNAi for nuclear transcripts (MALAT1, XIST)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Position-matched shRNAs showed no detectable knockdown of nuclear transcripts like MALAT1
    and XIST, meaning RNAi simply could not access or act on these targets [s:008].
  span: s:008
- approach: Prior Cas13a work using LshCas13a ortholog
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: LshCas13a exhibited dramatically lower cleavage efficiency compared to LwaCas13a in both
    bacterial survival assays and in vitro cleavage reactions, and its collateral non-specific RNase activity
    raised concerns about confounding knockdown experiments in mammalian cells [s:002][s:003][s:012].
  span: s:002
operator_interface:
  requires:
  - A programmable guide sequence complementary to the target substrate
  - A catalytically active or catalytically dead variant of the targeting effector, selectable by point
    mutation of the active site
  - Heterologous expression system capable of producing the effector and guide in the target compartment
  produces:
  - Programmable, high-specificity substrate knockdown or binding with zero sequence-specific off-targets
    (catalytic mode) or signal amplification at the target locus (binding mode)
  - Compartment-selective targeting (nuclear vs cytoplasmic) via localization signal fusion
  conflicts_with:
  - Substrates whose secondary structure or protein occupancy sterically blocks guide access (explains
    <16% of variance)
  - Effector orthologs with collateral (non-specific) nuclease activity in the target compartment
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A programmable guide molecule directs a sequence-specific effector to a complementary
    target substrate; toggling the effector between catalytically active and catalytically dead forms
    switches the system between substrate destruction and substrate binding without altering the guide.

    '
  before_state: 'A target substrate exists within a complex mixture of non-target substrates; existing
    blunt perturbation tools (e.g., partial-complementarity guides) achieve knockdown but produce hundreds
    of spurious off-target hits due to tolerance of mismatches in guide–substrate recognition.

    '
  obstacle: 'The existing perturbation mechanism tolerates partial complementarity, so its binding energy
    budget is excessive relative to perfect-match discrimination—yielding high off-target rates that scale
    with transcriptome complexity and cannot be reduced without sacrificing on-target potency.

    '
  transformation: '(1) Screen a library of effector orthologs to identify the variant with maximal catalytic
    turnover and minimal collateral activity. (2) Express the selected effector heterologously with compartment-localization
    signals. (3) Co-express a programmable guide (20–30 nt complementarity) that enforces stricter guide–substrate
    matching than the prior tool. (4) For binding-only mode, introduce catalytic-site point mutations
    that abolish cleavage while preserving programmable recognition, and add a negative-feedback circuit
    to suppress background signal.

    '
  invariant_exploited: 'Strict Watson–Crick complementarity over a sufficiently long guide (≥20 nt) creates
    a sharp thermodynamic discrimination threshold: perfect-match duplexes are stable enough for effector
    engagement, while single- or few-mismatch duplexes fall below the activation threshold, yielding near-zero
    off-target binding without sacrificing on-target potency.

    '
  cost_paid: 'Requires heterologous expression and delivery (transfection), limiting immediate in vivo
    use; knockdown efficiency is transcript-dependent (40–85% range) with target accessibility explaining
    only 4.4–16% of variance, indicating residual unpredictability from secondary structure and protein
    occupancy.

    '
  preconditions:
  - A guide sequence of sufficient length (≥20 nt) to enforce strict complementarity discrimination
  - An effector ortholog validated for catalytic activity and absence of collateral (non-specific) degradation
    in the target compartment
  - Heterologous expression machinery (codon optimization, localization signals) compatible with the target
    compartment
  failure_modes:
  - Substrates with strong secondary structure or dense protein occupancy sterically block guide access,
    reducing knockdown below usable thresholds
  - Effector orthologs with context-dependent collateral nuclease activity cause non-specific substrate
    degradation and cell stress
  - Guide sequences with partial complementarity to highly abundant off-target transcripts could overwhelm
    discrimination if expressed at high levels
sources:
- id: PMC-5706658
  title: RNA targeting with CRISPR–Cas13
  url: https://doi.org/10.1038/nature24049
solves:
- P-rna-targeting-with-crispr-cas13
uses:
- bioinformatic-target-site-library-generation
- genome-wide-unbiased-off-target-detection
breaks_obstacle:
- excess-binding-energy-enabling-mismatch-tolerance
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: fa3d27efdc5d
  domain_engineer:
    role: eng-13
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 55.3
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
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
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** RNA interference (RNAi) efficiently knocks down transcripts but suffers from off-target effects, and visualizing RNAs in live cells typically requires introducing exogenous tags into the transcript itself [s:001].
- **What Changed:** The authors screened fifteen Cas13a orthologs in bacteria, identified *Leptotrichia wadei* Cas13a (LwaCas13a) as the most active, and demonstrated it can be heterologously expressed in mammalian cells for programmable RNA knockdown and binding [s:002][s:001].
- **What Moved:** LwaCas13a achieved comparable knockdown levels to RNAi (e.g., 83.9% for CXCR4, 57.5% for KRAS) but with dramatically improved specificity—zero sequence-specific off-targets in transcriptome-wide RNA-seq versus hundreds for position-matched shRNAs [s:005][s:010].
- **One-Sentence Insight:** A single RNA-guided RNase (Cas13a) can replace both RNAi knockdown and exogenous-tag imaging by switching between catalytically active and catalytically dead (dCas13a) forms [s:001][s:013].
- **The Trick:** Catalytically dead dCas13a retains programmable RNA binding without cleavage, enabling live-cell transcript tracking via a negative-feedback re-localization circuit [s:013][s:014].
- **Counterfactual:** Without the ortholog screening step, the authors might have defaulted to the previously characterized LshCas13a, which showed dramatically lower cleavage efficiency than LwaCas13a in both bacterial and in vitro assays [s:002][s:003].

## 1. What Was the Problem?

Molecular biology lacked versatile tools to manipulate and measure RNA in living cells [s:001]. RNA interference (RNAi) could knock down transcripts but was prone to off-target effects, and RNA visualization typically required introducing exogenous fluorescent tags into the transcript of interest [s:001]. The field needed a system that could achieve RNA knockdown with high specificity, work in both nuclear and cytoplasmic compartments, and provide a programmable RNA-binding mode for live-cell imaging without genetic tagging [s:001][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

RNAi's off-target effects stem from partial complementarity between the siRNA guide and unintended transcripts, leading to hundreds of spurious knockdowns detectable by transcriptome-wide sequencing [s:010]. Additionally, RNAi struggles to access nuclear transcripts like MALAT1 and XIST, where position-matched shRNAs showed no detectable knockdown [s:008]. Prior Cas13 work had characterized LshCas13a, but this ortholog exhibited dramatically lower cleavage efficiency compared to LwaCas13a in both bacterial survival assays and in vitro cleavage reactions [s:002][s:003]. The field also lacked clarity on whether Cas13a's collateral (non-specific RNase) activity—a hallmark of LshCas13a in bacteria—would manifest in mammalian cells and confound knockdown experiments [s:012].

## 3. What Solution Worked

The authors screened fifteen Cas13a orthologs using an ampicillin-resistance bacterial assay and identified LwaCas13a as the most active, with robust RNA cleavage and no significant PFS motif requirement [s:002]. They cloned mammalian codon-optimized LwaCas13a with msfGFP fusions and nuclear export or localization sequences, enabling compartment-specific RNA targeting [s:004]. For knockdown, they expressed LwaCas13a alongside tRNA promoter-driven guides in HEK293FT cells, achieving up to 85% knockdown of KRAS and 75% of PPIB [s:006]. For imaging, they generated catalytically dead dCas13a (R474A/R1046A mutations in HEPN domains) and engineered a negative-feedback circuit using zinc-finger self-targeting and KRAB repression to reduce background fluorescence [s:013][s:014][s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Ortholog screening:** Fifteen Cas13a orthologs were cloned into pACYC184 with β-lactamase-targeting guides under pJ23119 promoter; bacterial survival under ampicillin selection revealed LwaCas13a as most active [s:016][s:017][s:018].
2. **PFS characterization:** Next-generation sequencing of PFS libraries showed most LwaCas13a PFS sequences were depleted, indicating robust cleavage, but no significant PFS motif was found, unlike LshCas13a's 3′ H motif [s:002][s:021].
3. **In vitro validation:** Purified LwaCas13a cleaved RNA programmably with 28-nt spacers (shorter than native 29-30 nt) and retained activity with spacers as short as 20 nt [s:003][s:030].
4. **Mammalian expression:** Mammalian codon-optimized LwaCas13a with msfGFP and NES/NLS tags expressed well and localized correctly; dual-luciferase reporter systems confirmed cytoplasmic knockdown [s:004][s:024].
5. **Endogenous knockdown:** Tiling guides across KRAS, PPIB, CXCR4, and luciferase transcripts achieved up to 85% knockdown, comparable to position-matched shRNAs [s:005][s:006][s:007].
6. **Nuclear targeting:** Nuclear-localized LwaCas13a achieved up to 83.9% knockdown of XIST and 50% of MALAT1, where shRNAs showed no detectable activity [s:008].
7. **Specificity validation:** Transcriptome-wide RNA-seq revealed zero sequence-specific off-targets for LwaCas13a versus hundreds for shRNAs, despite comparable knockdown levels [s:010].
8. **Collateral activity check:** No global RNA degradation, no cell stress response, and no growth suppression were observed, indicating LwaCas13a lacks collateral activity in mammalian cells [s:011][s:012].
9. **dCas13a imaging:** Catalytically dead dCas13a with negative-feedback circuit re-localized to ACTB mRNA with 3.1–3.7× cellular/nuclear signal ratio, correlating with FISH signal (R = 0.27–0.30) [s:013][s:014].

## 5. Concrete Walkthrough / Core Equation

Consider the knockdown efficiency comparison between LwaCas13a and shRNA for endogenous genes. The paper reports specific knockdown percentages for KRAS, CXCR4, and PPIB [s:005]. Let's verify the claim that LwaCas13a and shRNA achieve comparable knockdown by checking if the differences are within a reasonable range. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Knockdown percentages from [s:005]
# KRAS, CXCR4, PPIB
cas13a_kd = np.array([57.5, 83.9, 40.4])
shRNA_kd  = np.array([44.3, 73.9, 63.0])

# Absolute differences per gene
differences = np.abs(cas13a_kd - shRNA_kd)
# differences = [13.2, 10.0, 22.6]

# Verify each individual difference is < 25 percentage points
assert np.all(differences < 25), f"Differences too large: {differences}"

# Verify mean difference is < 20 percentage points (comparable range)
mean_diff = np.mean(differences)
assert mean_diff < 20, f"Mean difference {mean_diff} too high"

# Verify Cas13a outperforms shRNA for KRAS and CXCR4
assert cas13a_kd[0] > shRNA_kd[0], "Cas13a should beat shRNA for KRAS"
assert cas13a_kd[1] > shRNA_kd[1], "Cas13a should beat shRNA for CXCR4"

# Verify shRNA outperforms Cas13a for PPIB
assert shRNA_kd[2] > cas13a_kd[2], "shRNA should beat Cas13a for PPIB"

print(f"Mean knockdown difference: {mean_diff:.1f} percentage points")
print(f"Individual differences: {differences}")
```

The knockdown percentages show LwaCas13a outperforms shRNA for KRAS (57.5% vs 44.3%) and CXCR4 (83.9% vs 73.9%), while shRNA outperforms for PPIB (63.0% vs 40.4%), confirming the paper's claim of comparable but gene-dependent efficiency [s:005][d:toy_check].

## 6. Verification & Where It Breaks

**Verification:** The authors validated specificity through transcriptome-wide RNA-seq, finding zero sequence-specific off-targets for LwaCas13a versus hundreds for shRNAs [s:010]. They confirmed lack of collateral activity by showing no global RNA degradation (RNA integrity unchanged, p > 0.05), no cell stress response, and no growth suppression [s:011][s:012]. Multiplexed leave-one-out experiments confirmed that only targeted transcripts were knocked down when guides were present in CRISPR arrays [s:009].

**Where It Breaks:** LwaCas13a knockdown efficiency is transcript-dependent, with maximal knockdown of 85% for KRAS but only 75% for PPIB, suggesting some transcripts are inherently harder to target [s:006]. Target accessibility explains only 4.4%–16% of knockdown variation, indicating other factors (secondary structure, protein binding, transcript localization) also matter [s:008]. While LwaCas13a shows no collateral activity in mammalian cells at tested concentrations, the authors note that LshCas13a collateral activity has been observed biochemically in vitro, so ortholog choice matters [s:012]. The system requires heterologous expression and transfection, limiting immediate therapeutic application without delivery optimization [s:004][s:035].
