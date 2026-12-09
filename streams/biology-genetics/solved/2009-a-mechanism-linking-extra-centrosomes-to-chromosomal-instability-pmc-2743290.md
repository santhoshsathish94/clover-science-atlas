---
schema_version: '2.1'
id: PMC-2743290
kind: solved_problem
title: A mechanism linking extra centrosomes to chromosomal instability
year: 2009
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 950ca0ef5e6b50b23bcca5ea7e55693c681eab88b5722c09b98c1428e9c8dbcd
one_sentence_insight: Extra centrosomes cause chromosomal instability by promoting
  merotelic kinetochore-microtubule attachments during transient multipolar intermediates,
  not by multipolar division itself.
the_trick: The authors generated genetically matched tetraploid cells differing only
  in centrosome number by treating diploid fibroblasts with cytochalasin D to induce
  tetraploidization, then FACS-sorted to isolate pure populations of tetraploids with
  exactly 2 centrosomes versus those with >2 centrosomes. This cleanly separated the
  causal effect of extra centrosomes from confounding genome duplication. A complementary
  PLK4-overexpression experiment forced extra centrioles to pre-assemble into rosettes
  before mitosis, bypassing multipolar intermediates entirely and abolishing lagging
  chromosomes, proving the transient multipolar geometry—not centrosome count per
  se—is the proximal cause of merotely.
counterfactual: Without the tetraploid-matching strategy, elevated missegregation
  in tetraploid cells could have been attributed to genome duplication rather than
  extra centrosomes, leaving the mechanistic link unresolved. Without the PLK4 rosette
  bypass, one could not distinguish whether extra centrosomes cause merotely intrinsically
  or only through the transient multipolar spindle geometry they create.
enabling_conditions:
- Cytochalasin D-mediated tetraploidization of non-transformed diploid cells (BJ fibroblasts,
  RPE-1) with transient p53 knockdown to allow survival
- Sequential FACS sorting to isolate pure tetraploid populations with exactly 2 centrosomes
  versus >2 centrosomes
- Long-term live-cell imaging with H2B-GFP chromatin markers to track division geometry
  and progeny fate over multiple generations
- PLK4 overexpression to force pre-mitotic centriole rosette assembly, bypassing multipolar
  spindle intermediates
- Anaphase/telophase FISH for quantitative chromosome missegregation scoring
- High-resolution fixed-cell microscopy to directly observe merotelic kinetochore-microtubule
  attachments within multipolar spindles
problem_structure:
  objects: Centrosomes (numerical count per cell), mitotic spindles (bipolar vs. multipolar
    geometry), kinetochore-microtubule attachments (amphitelic, syntelic, merotelic),
    lagging chromosomes at anaphase, daughter cell viability and proliferative fate,
    tetraploid vs. diploid genomic states.
  unknown: The causal mechanism linking extra centrosome number to elevated chromosome
    missegregation rates (CIN), specifically whether multipolar division or an alternative
    attachment-error pathway drives the observed instability.
  constraints: Genome duplication (tetraploidization) is confounded with centrosome
    amplification and must be controlled. Multipolar division frequencies are too
    low to account for observed missegregation rates. Progeny of multipolar divisions
    are predominantly inviable, ruling out multipolar division as a source of persistently
    unstable lineages. Spindle assembly checkpoint corrects many but not all merotelic
    attachments.
  objective: Identify and quantitatively validate the specific mechanism by which
    extra centrosomes elevate chromosome missegregation frequency in cancer cells,
    isolating centrosome number as the sole causal variable.
  regime: Mammalian somatic cell lines (cancer-derived and non-transformed), diploid-to-tetraploid
    genomic range, single-cell division-level resolution across hundreds to thousands
    of observed mitotic events.
  invariants: Tetraploid cells with exactly 2 centrosomes show lagging chromosome
    rates indistinguishable from diploid controls, confirming genome duplication alone
    does not elevate CIN. The fraction of cells undergoing multipolar division is
    always markedly less than the fraction possessing extra centrosomes due to efficient
    clustering. Merotelic attachment frequency scales with transient multipolar spindle
    geometry, not with steady-state centrosome number.
failed_attempts:
- approach: Multipolar division hypothesis — the prevailing idea that extra centrosomes
    generate CIN by producing multipolar anaphase divisions with 3 or more poles,
    each yielding aneuploid daughters.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Multipolar division frequencies are far too low to account for observed
    missegregation rates (MCF-7 missegregates once every 2 divisions but divides multipolarly
    only once every 50+ divisions), and long-term imaging showed that the vast majority
    of progeny from multipolar divisions died or arrested, making it impossible for
    multipolar division to sustain persistently unstable lineages.
  span: s:007
- approach: Uncontrolled tetraploid comparisons — comparing missegregation rates in
    naturally tetraploid or tetraploidized cells against diploid controls without
    isolating centrosome number.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Tetraploid cells inherently possess extra centrosomes alongside duplicated
    genomes, making it impossible to determine whether elevated missegregation is
    caused by genome duplication or by centrosome amplification without a matched
    control differing only in centrosome count.
  span: s:012
operator_interface:
  requires:
  - A system where a candidate causal variable is confounded with a co-occurring nuisance
    variable (e.g., genome duplication co-occurring with extra structural units)
  - Ability to generate matched populations that differ in the candidate variable
    while holding the nuisance variable constant
  - A sorting or selection mechanism to isolate pure subpopulations differing only
    in the candidate variable
  produces:
  - Isolated causal attribution of the candidate variable to the observed effect,
    with the nuisance variable controlled
  - Quantitative effect size (fold-change) attributable solely to the candidate variable
  conflicts_with:
  - When the nuisance variable cannot be experimentally held constant across matched
    populations
  - When the candidate variable and nuisance variable are perfectly collinear and
    cannot be decorrelated by any sorting or selection procedure
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Generate two or more matched populations that differ in exactly
    one candidate variable while holding a confounding nuisance variable constant,
    then sort to isolate pure subpopulations, enabling unambiguous causal attribution
    of the candidate variable to the observed effect.

    '
  before_state: 'A population exhibiting a phenotype (effect E) correlated with a
    candidate variable C, but where C is confounded with a nuisance variable N that
    co-occurs with C and could independently cause E. The causal direction C→E vs.
    N→E is indeterminate.

    '
  obstacle: 'The candidate variable C and nuisance variable N are experimentally co-occurring
    (e.g., both arise from the same upstream event), making it impossible to observe
    C''s effect in isolation from N''s effect using observational comparison alone.

    '
  transformation: '(1) Induce the nuisance variable N in a controlled system where
    C is absent or variable. (2) Sort or select subpopulations to isolate those with
    N but without C, and those with both N and C. (3) Compare the effect E across
    sorted subpopulations: if E differs only between N-only and N+C subpopulations,
    C is causally responsible for E independent of N.

    '
  invariant_exploited: 'Conditional independence: once N is held constant by sorting,
    any residual variance in E must be attributable to C. The sorting operation effectively
    conditions on N, breaking the confounding path C←→N→E.

    '
  cost_paid: 'Requires experimental induction of the nuisance variable (e.g., chemical
    or genetic perturbation), which may introduce secondary perturbations; sorting
    reduces usable population size; transient suppression of a secondary pathway (e.g.,
    checkpoint knockdown) may be needed to permit induction, adding a further perturbation
    layer.

    '
  preconditions:
  - The nuisance variable N can be experimentally induced in a controlled manner
  - The candidate variable C can be independently varied or sorted within N-induced
    populations
  - The effect E is measurable at single-cell or single-event resolution to enable
    sorting
  - A sorting or selection mechanism exists to isolate subpopulations differing in
    C while matched on N
  failure_modes:
  - If N cannot be experimentally induced without also inducing C, the confound remains
    unbroken
  - If sorting is imprecise, residual contamination between subpopulations attenuates
    the measured effect size
  - If the system has compensatory feedback that normalizes E in sorted populations,
    the causal signal is masked
  - If C acts only in combination with N (interaction effect), single-variable sorting
    underestimates the combined effect
sources:
- id: PMC-2743290
  title: A mechanism linking extra centrosomes to chromosomal instability
  url: https://doi.org/10.1038/nature08136
solves:
- P-a-mechanism-linking-extra-centrosomes-to-chromosomal-ins
uses:
- targeted_molecular_or_genetic_perturbation
breaks_obstacle:
- confounded-variable-attribution-from-genomic-duplication
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6c11f98eda6e
  domain_engineer:
    role: eng-13
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 69.19
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
experimental_model: cellular_in_vitro
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Extra centrosomes drive chromosomal instability not through multipolar divisions but by promoting merotelic kinetochore-microtubule attachments during transient multipolar intermediates that precede centrosome clustering, leading to lagging chromosomes and missegregation even in bipolar divisions [s:016][s:017].
- **The Trick:** The authors generated genetically matched tetraploid cells that differ only in centrosome number—by using cytochalasin D to induce tetraploidization and then FACS-sorting to isolate pure populations of tetraploids with either 2 or >2 centrosomes—thereby isolating the causal effect of extra centrosomes from confounding genomic duplication [s:011][s:012].
- **Counterfactual:** Without this tetraploid-matching strategy, the elevated missegregation rates in tetraploid cells could have been attributed to the duplicated genome rather than to extra centrosomes, leaving the mechanistic link between centrosome amplification and CIN unresolved [s:012].

## 1. What Was the Problem?
Chromosome instability (CIN) is a hallmark of many tumors and correlates with the presence of extra centrosomes, yet a direct mechanistic link between extra centrosomes and CIN had not been established [s:002]. CIN cells missegregate chromosomes 10–100 times more frequently than non-transformed or chromosomally stable diploid cancer cells, making CIN a major source of aneuploidy with critical implications for tumor initiation and evolution [s:003]. The prevailing hypothesis was that extra centrosomes generate CIN by promoting multipolar anaphase—a division producing 3 or more aneuploid daughter cells—but this idea faced a paradox: aneuploidy compromises cell fitness, so massive aneuploidy from multipolar division would likely kill the progeny [s:004]. Neither the frequency of multipolar divisions nor the fate of resulting progeny had been systematically characterized in cancer cells [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The multipolar division hypothesis could not explain observed CIN rates for two reasons. First, the frequencies of multipolar division are far too low: MCF-7 and HT-29 cells missegregate chromosomes on average once every 2 or 5 divisions, respectively, yet undergo multipolar anaphase only once every 50 or more divisions [s:007]. Second, long-term live-cell imaging revealed that the vast majority of progeny from multipolar divisions died or arrested, meaning multipolar mitosis cannot give rise to persistently unstable cell lineages [s:006][s:007]. Additionally, a major technical challenge was obtaining genetically matched cells that do or do not contain extra centrosomes, making it impossible to isolate centrosome number as the sole variable [s:011]. Without such matched controls, any observed increase in missegregation in tetraploid cells could have been attributed to genome duplication rather than centrosome amplification [s:012].

## 3. What Solution Worked
The authors demonstrated that CIN cells with extra centrosomes routinely undergo bipolar cell divisions but display a significantly elevated frequency of lagging chromosomes during anaphase [s:002]. Across a panel of CIN cell lines, the presence of extra centrosomes during bipolar anaphase correlated with a significant 3–10 fold increase in lagging chromosomes in every cell line examined [s:010]. Using cytochalasin D to generate tetraploid BJ and RPE-1 cells with extra centrosomes, followed by sequential FACS sorting to isolate pure populations of tetraploids with only 2 centrosomes, they showed that tetraploids with >2 centrosomes had missegregation rates approximately 6–8 fold higher than diploids or tetraploids with 2 centrosomes [s:013]. This corresponded to 1 chromosome missegregation every ~6 divisions in tetraploid BJ fibroblasts with >2 centrosomes, compared to every ~50 divisions in tetraploids with 2 centrosomes [s:013]. The mechanism was identified as merotelic attachments arising from the unique spindle geometry during transient multipolar intermediates that precede centrosome clustering [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Long-term live-cell imaging** of cancer cell lines expressing H2B-GFP showed that the fraction of cells undergoing multipolar division was always markedly less than the fraction possessing extra centrosomes, because clustering of supernumerary centrosomes into two poles is an efficient mechanism that limits multipolar division [s:005].
2. **Cell fate tracking** of progeny from multipolar divisions over 4 days revealed that the vast majority died or arrested, ruling out multipolar division as a source of persistently unstable lineages [s:006][s:007].
3. **Fixed-cell imaging** of a panel of CIN cell lines confirmed that extra centrosomes during bipolar anaphase correlated with a 3–10 fold increase in lagging chromosomes, a marker for merotelic attachments [s:010].
4. **High-resolution microscopy** directly observed numerous merotelic attachments within multipolar spindles, and both the frequency and number of lagging chromosomes were dramatically elevated in rare cells that underwent multipolar anaphase [s:009].
5. **Tetraploid generation** via cytochalasin D in non-transformed BJ and RPE-1 cells (with transient p53 knockdown) produced cells with extra centrosomes that clustered into two poles and displayed significantly increased lagging chromosomes relative to matched diploids [s:011].
6. **FACS sorting** isolated pure tetraploid populations with exactly 2 centrosomes; loss of extra centrosomes decreased lagging chromosomes to diploid levels, proving the effect was due to extra centrosomes rather than genome duplication [s:012].
7. **Anaphase/telophase FISH** confirmed that tetraploids with >2 centrosomes showed missegregation rates ~6–8 fold higher than diploids or tetraploids with 2 centrosomes [s:013].
8. **PLK4 overexpression** in U2OS cells generated extra centrioles that assembled before mitosis into rosettes, enabling bipolar spindle assembly without a multipolar intermediate; these cells showed lagging chromosome frequencies similar to controls, confirming that transient multipolar intermediates—not extra centrosome number per se—are required to promote merotelic attachments [s:015].

## 5. Concrete Walkthrough / Core Equation
Consider the quantitative relationship between multipolar division frequency and chromosome missegregation rate. The paper reports that MCF-7 cells missegregate chromosomes once every 2 divisions but undergo multipolar anaphase only once every 50+ divisions [s:007]. If multipolar division were the sole driver of missegregation, the expected missegregation rate from multipolar events alone would be far lower than observed. We can verify this arithmetic identity: the ratio of observed missegregation frequency to multipolar division frequency must be much greater than 1 for multipolar division to be insufficient as a mechanism. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# MCF-7: missegregation once every 2 divisions, multipolar anaphase once every 50 divisions
missegregation_interval_mcf7 = 2       # divisions per missegregation event [s:007]
multipolar_interval_mcf7 = 50          # divisions per multipolar anaphase [s:007]

# HT-29: missegregation once every 5 divisions, multipolar anaphase once every 50+ divisions
missegregation_interval_ht29 = 5       # divisions per missegregation event [s:007]
multipolar_interval_ht29 = 50          # divisions per multipolar anaphase [s:007]

# If multipolar division were the sole cause, each multipolar event would need to
# account for all missegregation events between them. The ratio of intervals tells us
# how many missegregation events occur per multipolar event.
ratio_mcf7 = multipolar_interval_mcf7 / missegregation_interval_mcf7
ratio_ht29 = multipolar_interval_ht29 / missegregation_interval_ht29

# MCF-7: ~25 missegregation events per multipolar division — impossible for a single
# multipolar event to explain, since multipolar division produces at most a few
# missegregation events and progeny are inviable [s:006][s:007].
assert ratio_mcf7 == 25, "MCF-7 ratio should be 25"

# HT-29: ~10 missegregation events per multipolar division — same logic applies.
assert ratio_ht29 == 10, "HT-29 ratio should be 10"

# Both ratios >> 1, confirming multipolar division cannot explain observed CIN rates [s:007]
assert ratio_mcf7 > 1 and ratio_ht29 > 1
```

[d:toy_check]

## 6. Verification & Where It Breaks
The mechanism was verified across multiple independent cell lines (HT-29, MCF-7, Caco2, MDA-MB-231, SCC114, BJ fibroblasts, RPE-1, U2OS) using both live-cell imaging and fixed-cell FISH/karyotyping [s:005][s:010][s:013]. The critical control—FACS-sorted tetraploids with exactly 2 centrosomes—showed lagging chromosome rates indistinguishable from diploid cells, confirming that extra centrosomes, not genome duplication, drive the elevated missegregation [s:012]. The PLK4 rosette experiment provided a clean mechanistic test: when extra centrioles assembled before mitosis into units that bypassed multipolar intermediates, lagging chromosome frequency returned to control levels, confirming that transient multipolar geometry—not centrosome number alone—is the proximal cause of merotely [s:015]. However, the authors note that a small fraction of missegregation events may arise by alternative mechanisms, such as bi-orientation between inefficiently clustered centrosomes, though this was observed in only a very minor fraction of ~8000 CIN cell divisions imaged [s:014]. The mechanism also depends on incomplete correction of merotelic attachments by the spindle assembly checkpoint; many merotelic errors are corrected before anaphase, as inferred from the dramatic decrease in lagging chromosomes when cells enter mitosis from a bipolar rather than multipolar configuration [s:016].
