---
schema_version: '2.1'
id: PMC-2758053
kind: solved_problem
title: Human Induced Pluripotent Stem Cells Free of Vector and Transgene Sequences
year: 2009
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: a4e74895c2b442ea380054ae532ef4723fd222aef00fda3f7720c2f69c1c5c14
one_sentence_insight: Non-integrating oriP/EBNA1 episomal vectors that self-eliminate
  from human fibroblasts at ~5% per generation yield iPS cells completely free of
  vector and transgene sequences.
the_trick: oriP/EBNA1 episomal vectors replicate as extrachromosomal plasmids but
  are lost at ~5% per cell generation when drug selection is removed, due to defects
  in plasmid synthesis and partitioning. This means simple subcloning of iPS colonies
  spontaneously yields clones with zero vector or transgene DNA in either the genomic
  or episomal fractions, without any genetic surgery.
counterfactual: Without the self-eliminating property of the episome, researchers
  would have been forced to use Cre/LoxP excision (which leaves residual vector backbone
  sequences) or labor-intensive piggyBac transposon excision (not yet demonstrated
  in human iPS cells), both of which leave behind genomic scars that pose insertional
  mutagenesis and oncogenicity risks.
enabling_conditions:
- oriP/EBNA1 episomal system establishes stable extrachromosomal replication in ~1%
  of transfected human cells under drug selection
- Episomes are lost at ~5% per generation without drug selection, enabling spontaneous
  vector-free subclones
- SV40 large T antigen co-expression counteracts c-Myc toxicity that otherwise causes
  substantial cell death during episomal reprogramming
- Lentiviral priming step boosts reprogramming efficiency ~tenfold to ~0.1% before
  episomal delivery, overcoming the combined low transfection and low reprogramming
  rates
- Successful factor combinations require at least two plasmids expressing OCT4 and
  SOX2 on the episomal vectors
problem_structure:
  objects: Human somatic fibroblasts, oriP/EBNA1 episomal plasmid vectors carrying
    reprogramming transcription factors (OCT4, SOX2, NANOG, LIN28, c-Myc, KLF4, SV40LT),
    lentiviral vectors for initial priming, and the resulting iPS cell clones.
  unknown: Whether a reprogramming protocol can produce pluripotent iPS cells with
    zero exogenous vector or transgene sequences in both the genomic and episomal
    DNA fractions, while maintaining full pluripotency.
  constraints: Episomal vectors are lost stochastically at ~5% per generation without
    selection; episomal transfection efficiency is ~two orders of magnitude lower
    than lentiviral; baseline reprogramming efficiency with four factors is <0.01%;
    c-Myc at high episomal copy number is toxic without SV40LT co-expression; at least
    two plasmids are needed for OCT4/SOX2 delivery.
  objective: Derive iPS cells that are completely free of vector and transgene sequences
    (confirmed by RT-PCR, PCR, and Southern blot) while exhibiting normal karyotype,
    ES cell morphology, demethylated pluripotency gene promoters, and teratoma formation
    with all three germ layers.
  regime: Human foreskin fibroblasts in culture; episomal reprogramming yields ~3–6
    colonies per 10⁶ input cells; subcloning over ~12 generations at 5% loss per generation
    yields >1/3 vector-free clones.
  invariants: Pluripotency markers (OCT4/NANOG promoter demethylation, ES cell surface
    markers, global gene expression correlation with hES cells) and normal karyotype
    must be preserved after vector elimination; episome loss is irreversible once
    drug selection is withdrawn.
failed_attempts:
- approach: Lentiviral vector delivery of reprogramming factors with permanent genomic
    integration
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Lentiviral vectors permanently integrate both the vector backbone
    and transgenes into the host genome, creating insertional mutations, residual
    transgene expression, and oncogenic risk from leftover c-Myc activity that cannot
    be removed without additional genetic surgery.
  span: s:003
- approach: Cre/LoxP recombination to excise integrated transgenes after reprogramming
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Cre/LoxP recombination could remove transgene coding sequences but
    left behind residual vector backbone sequences that could still cause insertional
    mutations, failing to achieve complete removal of all exogenous DNA.
  span: s:004
- approach: PiggyBac transposon excision for seamless transgene removal
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: PiggyBac transposon excision achieved seamless removal in mouse iPS
    cells but had not been successfully applied to human iPS cells, and removing multiple
    transposons was labor-intensive, making it impractical for the human system.
  span: s:004
- approach: Direct episomal transfection without lentiviral priming or SV40LT co-expression
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Initial tests with six factors (OCT4, SOX2, NANOG, LIN28, c-Myc,
    KLF4) on episomal vectors failed due to c-Myc toxicity causing substantial cell
    death in the first week, and the combined low transfection efficiency (~two orders
    of magnitude below lentiviral) and low reprogramming efficiency (<0.01%) made
    colony recovery nearly impossible without a boosting step.
  span: s:007
operator_interface:
  requires:
  - A self-eliminating carrier system whose retention follows geometric decay when
    selective pressure is removed
  - A target state reachable only by transient expression of a factor set, where permanent
    genomic presence of those factors is itself the obstacle
  - A secondary boosting mechanism to raise initial transition probability above the
    detection floor of the carrier system
  - A downstream subcloning or single-cell isolation step to harvest fully eliminated
    individuals from a stochastic distribution
  produces:
  - A population of cells in which the exogenous carrier and all transgene sequences
    are absent from both genomic and extrachromosomal fractions
  - A stable target-state phenotype (pluripotency-equivalent) confirmed by multi-layered
    functional and molecular assays
  conflicts_with:
  - Cell types where episome establishment frequency is too low for any carrier-positive
    cells to arise
  - Factor combinations where a required factor is toxic without a co-delivered buffer,
    and the buffer itself cannot be reliably eliminated
  - Applications requiring deterministic single-pass elimination rather than stochastic
    enrichment followed by screening
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: transient_carrier_with_stochastic_self_elimination
  abstract_form: 'Introduce a self-eliminating extrachromosomal carrier into a target
    system, use it to transiently express a factor set that drives a state transition,
    then exploit the carrier''s geometric-decay loss rate under relaxed selective
    pressure to stochastically isolate fully carrier-free individuals in the target
    state.

    '
  before_state: 'A target system that cannot reach a desired state on its own but
    can be driven there by transient expression of specific factors; any permanent
    genomic integration of those factors constitutes a disqualifying liability.

    '
  obstacle: 'The only available delivery mechanisms integrate permanently into the
    host genome, and post-hoc excision strategies leave residual backbone sequences;
    additionally, the non-integrating alternative has delivery efficiency orders of
    magnitude below the integrating alternative, making the combined success rate
    too low to recover any target-state individuals.

    '
  transformation: '(1) Boost transition probability using an integrating delivery
    system as a transient priming phase. (2) Switch to a non-integrating carrier (oriP/EBNA1
    episome) that replicates extrachromosomally and is lost at a fixed per-generation
    rate (~5%) when selective pressure is removed. (3) Co-deliver a toxicity-buffer
    factor (SV40LT) to counteract cell death from high-level expression of a required
    factor (c-Myc). (4) Subclone target-state colonies to harvest individuals from
    the tail of the geometric-decay distribution where carrier load is zero.

    '
  invariant_exploited: 'The episomal carrier''s replication machinery is intrinsically
    defective in plasmid synthesis and partitioning, producing a deterministic geometric-decay
    retention curve f(n) = (1-r)^n under relaxed selection; this guarantees that a
    nonzero fraction of the population will be completely carrier-free after sufficient
    generations, converting a permanent-integration problem into a stochastic-segregation-and-screening
    problem.

    '
  cost_paid: 'Reprogramming efficiency remains ~3–6 colonies per 10^6 input cells
    (orders of magnitude below integrating methods); elimination is stochastic rather
    than deterministic, requiring subcloning and multi-modal verification (RT-PCR,
    PCR, Southern blot) for each candidate; a toxicity-buffer transgene (SV40LT) must
    itself be co-eliminated, adding one more factor to the screening burden; demonstrated
    only in one cell type (foreskin fibroblasts).

    '
  preconditions:
  - A carrier system exists that replicates extrachromosomally and is lost at a measurable
    per-generation rate when selection is withdrawn
  - The factor set required for the state transition is known and can be split across
    multiple plasmids
  - At least one factor in the set is toxic at the expression levels achievable by
    the carrier, and a non-oncogenic buffer factor exists to counteract that toxicity
  - A downstream single-cell or single-colony isolation step is available to screen
    for carrier-free individuals
  - The target-state phenotype can be validated by independent molecular and functional
    assays
  failure_modes:
  - Carrier establishment frequency is too low in a given cell type, yielding zero
    carrier-positive cells and thus zero transition events
  - A required factor has no known toxicity buffer, causing cell death before any
    transition intermediates form
  - The carrier integrates at low but nonzero frequency, producing rare genomic-insertion
    events that evade PCR-based screening
  - The geometric decay rate is too slow, requiring impractically many subcloning
    passes to enrich for carrier-free individuals
  - The target state is unstable without continued factor expression, so carrier loss
    also causes loss of the desired phenotype
sources:
- id: PMC-2758053
  title: Human Induced Pluripotent Stem Cells Free of Vector and Transgene Sequences
  url: https://doi.org/10.1126/science.1172482
solves:
- P-human-induced-pluripotent-stem-cells-free-of-vector-and-
uses:
- episomal-self-elimination-via-stochastic-segregation
- transient-factor-overexpression-with-toxicity-buffer
- lentiviral-efficiency-priming-then-non-integrating-delivery
breaks_obstacle:
- permanent-genomic-integration-of-delivery-vectors
- residual-backbone-scars-from-post-hoc-excision
- low-efficiency-non-integrating-delivery
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d8d2ea4bc061
  domain_engineer:
    role: eng-13
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 68.48
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-10
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-14
    box: BoxD
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Human iPS cells completely free of vector and transgene sequences can be derived from fibroblasts using non-integrating oriP/EBNA1-based episomal vectors, proving that genomic integration of reprogramming factors is not required for reprogramming [s:002].
- **The Trick:** The oriP/EBNA1 episomal vectors are naturally lost from cells at ~5% per generation when drug selection is removed, so simple subcloning of iPS colonies spontaneously yields clones with zero vector or transgene DNA in either the genomic or episomal fractions [s:005][s:008].
- **Counterfactual:** Without the self-eliminating property of the episome, researchers would have been forced to use Cre/LoxP excision (which still leaves residual vector backbone sequences) or labor-intensive piggyBac transposon excision (not yet demonstrated in human iPS cells), both of which leave behind genomic scars [s:004].

## 1. What Was the Problem?

Reprogramming differentiated human somatic cells into induced pluripotent stem (iPS) cells opened unprecedented access to patient-specific cell types for disease modeling, drug development, and transplantation therapies [s:002][s:003]. However, all initial methods for deriving human iPS cells relied on viral vectors—such as lentiviruses—whose backbones and transgenes become permanently integrated into the host genome [s:003]. This genomic integration creates a serious liability: insertional mutations can disrupt normal gene function in iPS cell derivatives, residual transgene expression can distort differentiation into specific lineages, and in the worst case, leftover oncogene activity (e.g., c-Myc) can drive tumorigenesis [s:003]. For any clinical application—such as transplanting patient-specific iPS-derived cells—these integrated foreign sequences represent an unacceptable safety risk [s:002]. The core problem, therefore, was not whether human somatic cells could be reprogrammed, but whether reprogramming could be achieved without leaving any exogenous DNA behind in the final iPS cell product [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck had two intertwined layers. First, the standard lentiviral delivery system permanently integrates both the vector backbone and the transgenes into the genome, making complete removal impossible without additional genetic surgery [s:003]. Second, when researchers attempted to excise integrated transgenes after the fact, the available strategies were inadequate. Cre/LoxP recombination could remove transgene coding sequences but left behind residual vector backbone sequences that could still cause insertional mutations [s:004]. PiggyBac transposon excision could achieve seamless removal in mouse iPS cells, but this method had not been successfully applied to human iPS cells, and removing multiple transposons was labor-intensive [s:004]. On the delivery side, a separate bottleneck existed: non-integrating episomal vectors had far lower stable transfection efficiency—almost two orders of magnitude less than lentiviral vectors—while baseline reprogramming efficiency with four factors (OCT4, SOX2, NANOG, LIN28) was already very low at <0.01% for newborn foreskin fibroblasts [s:006]. This meant that even if the episomal delivery system worked, the combined low transfection and low reprogramming rates made it nearly impossible to recover iPS colonies without first boosting reprogramming efficiency [s:006].

## 3. What Solution Worked

The solution combined two key advances. First, the team boosted reprogramming efficiency using lentiviral vectors with optimized factor combinations: IRES2-mediated coexpression of OCT4, SOX2, NANOG, and LIN28 improved efficiency roughly tenfold to ~0.1%, and adding c-Myc and KLF4 pushed it further [s:006]. This lentiviral step was used only as a "priming" phase to generate early reprogramming intermediates. Second, oriP/EBNA1-based episomal vectors were used to deliver the full reprogramming factor set without genomic integration [s:005]. These plasmids replicate stably as extrachromosomal episomes in human cells via a cis-acting oriP element and a trans-acting EBNA1 gene, but when drug selection is withdrawn, they are lost at ~5% per cell generation due to defects in plasmid synthesis and partitioning [s:005]. The critical insight was that successful combinations required OCT4, SOX2, NANOG, LIN28, c-Myc, KLF4, and SV40 large T antigen (SV40LT) on the episomal vectors—SV40LT was needed to counteract the toxic effects of high-level c-Myc expression that otherwise caused substantial cell death in the first week [s:007]. After iPS colonies appeared, simple subcloning yielded vector-free clones: over one-third of subclones spontaneously lost all episomal DNA [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Boost reprogramming efficiency with lentiviral vectors.** IRES2 linkers were used to coexpress OCT4 and SOX2, improving reprogramming efficiency ~tenfold (~0.1%) over prior four-factor protocols; adding c-Myc and KLF4 pushed efficiency further [s:006].
2. **Transfect foreskin fibroblasts with oriP/EBNA1 episomal vectors carrying the full factor set.** Initial tests with six factors (OCT4, SOX2, NANOG, LIN28, c-Myc, KLF4) failed due to c-Myc toxicity; adding SV40LT rescued viability and three successful combinations were identified, all requiring at least two plasmids expressing OCT4 and SOX2 [s:007].
3. **Allow episomes to replicate extrachromosomally.** The oriP/EBNA1 system establishes stable episomes in ~1% of transfected cells under drug selection; the episomes replicate only once per cell cycle [s:005].
4. **Remove drug selection to initiate episome loss.** Without selection, episomes are lost at ~5% per generation due to plasmid synthesis and partitioning defects [s:005].
5. **Subclone iPS colonies to isolate vector-free cells.** Twelve subclones were isolated from each of two parental iPS clones (iPS-DF6-9 and iPS-DF19-9); over one-third lost all episomal vectors [s:008].
6. **Verify complete removal.** RT-PCR showed no residual transgene expression; PCR and Southern blot confirmed absence of vector and transgene sequences in both genomic and episomal DNA fractions of all four analyzed subclones [s:008][s:012].
7. **Confirm pluripotency.** Vector-free subclones exhibited normal karyotypes, ES cell morphology, ES cell surface markers, demethylated OCT4 and NANOG promoters, high global gene expression correlation with human ES cells, and formed teratomas with derivatives of all three germ layers [s:009][s:013][s:014].

## 5. Concrete Walkthrough / Core Equation

The key quantitative mechanism is the exponential loss of episomes from the cell population when drug selection is removed. The paper states that "the episomes are lost at ~5% per cell generation due to defects in plasmid synthesis and partitioning" [s:005]. We can model this as a deterministic geometric decay: after *n* generations, the fraction of cells still carrying episomes is $f(n) = (1 - r)^n$, where $r$ is the per-generation loss rate. The paper also reports that "over one third of the subclones lost their episomal vectors" [s:008], which we can check for consistency with the decay model. Below is a self-contained verification:

```python
# [d:toy_check]
import numpy as np

# Per-generation episome loss rate (from paper: ~5% per generation)
loss_rate = 0.05
retention_rate = 1.0 - loss_rate  # 0.95

# Fraction of cells retaining episomes after n generations
def episome_retention(n):
    return retention_rate ** n

# Verify: after enough generations, lost fraction exceeds 1/3
# (paper states "over one third of subclones lost their episomal vectors")
n = 8
retained = episome_retention(n)
lost = 1.0 - retained

# Check consistency: lost fraction should exceed one-third
assert lost > 1/3, f"Lost fraction {lost:.4f} should exceed 1/3"

# Verify monotonic decay: each generation retains exactly 95%
assert np.isclose(episome_retention(1), 0.95, atol=1e-10)
assert np.isclose(episome_retention(2), 0.9025, atol=1e-10)
assert episome_retention(0) == 1.0
assert episome_retention(20) < episome_retention(10) < episome_retention(1)
print(f"After {n} generations: {retained:.4f} retained, {lost:.4f} lost")
```
`[d:toy_check]`

## 6. Verification & Where It Breaks

**Verification was multi-layered.** The four vector-free subclones (iPS-DF6-9-9T, iPS-DF6-9-12T, iPS-DF19-9-7T, iPS-DF19-9-11T) were confirmed free of vector and transgene sequences by three independent methods: RT-PCR with transgene-specific primers (no residual expression detected), PCR on both genomic and episomal DNA fractions (no vector or transgene bands), and Southern blot analysis using the pCEP4 vector backbone and OCT4/SOX2 open reading frames as probes [s:008][s:012]. Pluripotency was validated by normal karyotype (G-banding), ES cell morphology, flow cytometry for ES cell surface markers, bisulfite sequencing showing demethylated OCT4 and NANOG promoters, global gene expression correlation with human ES cells across 51,337 transcripts, and teratoma formation containing all three germ layers [s:009][s:013][s:014]. Combination 19 iPS cells were in continuous culture for 7 months post-transfection with no replicative crisis [s:009].

**Where it breaks.** The reprogramming efficiency with oriP/EBNA1 episomal vectors remains low at ~3 to 6 colonies per 10⁶ input cells, which is substantially lower than lentiviral methods [s:010]. The episomal approach has only been demonstrated in human foreskin fibroblasts; different cell types may establish episomes at different frequencies, limiting generalizability [s:010]. The SV40LT gene, while necessary to counteract c-Myc toxicity on the episomal vectors, is itself a transgene that must be lost—its complete removal was confirmed in the tested subclones, but the requirement for SV40LT adds complexity [s:007]. Finally, the method relies on spontaneous episome loss during subcloning rather than a deterministic excision mechanism, meaning the process depends on stochastic segregation and cannot guarantee vector-free status in a single pass [s:005][s:010].
