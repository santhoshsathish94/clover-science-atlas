---
schema_version: '2.1'
id: PMC-2132999
kind: solved_problem
title: 'Claudin-1 and -2: Novel Integral Membrane Proteins Localizing at Tight Junctions with No Sequence
  Similarity to Occludin'
year: 1998
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-sa
source_sha256: 146e925f2752ff46345a456cfe7889fe125232b010d66efa2960634a29590c8a
one_sentence_insight: Occludin is not required for tight junction strand formation because structurally
  unrelated ~22-kD integral membrane proteins called claudins can form TJ strands on their own.
the_trick: 'The authors treated occludin as a biochemical probe rather than a sequence template: they
  re-examined the chicken liver junction fraction, stripped peripheral proteins with 4 M guanidine-HCl,
  then separated the remaining insoluble bands through a sucrose density gradient and looked for any band
  whose distribution matched occludin''s. Only one broad ~22-kD band co-migrated identically, and cutting
  it in half and sequencing two peptides recovered two entirely novel cDNAs with no similarity to occludin.'
counterfactual: If the authors had assumed claudins were occludin isotypes, sequence-similarity searches
  and occludin-binding screens would have missed them entirely, because claudin-1 and -2 share no detectable
  sequence similarity with occludin. The biochemical co-purification strategy bypassed the need for any
  prior structural or sequence expectation.
enabling_conditions:
- Occludin knockout cells still formed well-developed tight junction strands, proving another integral
  membrane TJ protein must exist
- A junction-fraction preparation from chicken liver was already available and had been used to identify
  occludin
- Guanidine-HCl extraction cleanly separated peripheral from integral membrane proteins
- Sucrose density gradient centrifugation could resolve co-distribution patterns among multiple insoluble
  bands
- Direct peptide microsequencing of an excised gel band could yield database-searchable sequences without
  prior sequence knowledge
problem_structure:
  objects: Integral membrane proteins in epithelial tight junction fractions, sucrose density gradients,
    gel-separated protein bands, peptide sequences, and cDNA clones.
  unknown: The identity of at least one additional integral membrane protein that co-localizes with tight
    junction strands and is structurally independent of occludin.
  constraints: The target protein must be guanidine-insoluble (integral membrane), must co-distribute
    with occludin through sucrose density gradients, and must be detectable by direct peptide sequencing
    from a gel band. No prior sequence similarity to occludin can be assumed.
  objective: Identify a novel integral membrane TJ protein by biochemical co-purification and confirm
    its localization to tight junction strands independently of occludin.
  regime: Mammalian epithelial tissue (chicken liver junction fraction, MDCK II cells), native membrane
    biochemistry at the ~22-kD molecular weight scale.
  invariants: Tight junction strands form continuous circumferential seals regardless of occludin presence;
    occludin's sucrose density gradient distribution pattern is reproducible and serves as a stable reference
    for co-migration comparison.
failed_attempts:
- approach: Sequence-similarity database searches for occludin isotypes or homologs
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: No database sequences similar to occludin were found except occludin itself, because
    the true TJ strand proteins (claudins) share no sequence similarity with occludin.
  span: s:038
- approach: Occludin-centered interaction screens (yeast two-hybrid and anti-occludin immunoprecipitation)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Yeast two-hybrid analysis and immunoprecipitation with anti-occludin antibodies did not
    identify good candidate TJ proteins, because claudins do not bind occludin in a way these assays could
    detect.
  span: s:038
- approach: Conceptual framing of occludin as the sole integral membrane TJ protein
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The field lacked a search frame for a structurally different TJ strand component because
    occludin was treated as the only known integral membrane TJ protein, so no alternative hypothesis
    was actively tested.
  span: s:007
operator_interface:
  requires:
  - A known member of the target class whose physicochemical behavior (extraction resistance, density
    distribution) is characterized
  - A heterogeneous mixture containing both the known member and at least one unknown co-member
  - A separation axis (density, size, charge) along which the unknown may co-distribute with the known
    member
  - Ability to resolve and excise individual bands or fractions from the separation medium
  produces:
  - A purified fraction enriched in at least one previously unknown co-member sharing the known member's
    distribution profile
  - Partial peptide sequences sufficient to seed database similarity searches and cDNA isolation
  conflicts_with:
  - When the unknown member does not co-distribute with the known member along any accessible separation
    axis
  - When the known member's behavior is itself disrupted by the extraction or separation conditions
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: co-distribution-trace-through-fractionation
  abstract_form: 'Identify an unknown entity by tracing its co-distribution with a known entity through
    a physicochemical separation axis, then recover its identity from partial sequence or structural fragments
    excised from the co-distributing band.

    '
  before_state: 'A heterogeneous mixture containing one characterized member (known behavior, known sequence)
    and at least one uncharacterized member suspected to share a functional role, with no sequence-similarity
    or binding-based search path available.

    '
  obstacle: 'The only known member of the target class has no detectable sequence or binding similarity
    to the unknown, so all similarity-based or interaction-based search strategies return empty; the unknown
    is invisible to any search keyed on the known member''s identity features.

    '
  transformation: '(1) Strip away non-essential components via a harsh extraction that removes everything
    except extraction-resistant species. (2) Separate the resistant species along a physicochemical gradient
    (e.g., density). (3) Identify which separated band co-distributes with the known member across gradient
    fractions. (4) Excise that band, obtain partial internal sequence data, and use database similarity
    to recover full identity.

    '
  invariant_exploited: 'Co-members of a functional complex or structure share extraction resistance and
    buoyant density behavior even when they share no sequence or structural similarity; the invariant
    is physicochemical co-fractionation, not molecular identity.

    '
  cost_paid: 'The co-distributing band is typically broad and heterogeneous (multiple polypeptides), so
    the yield is a mixture rather than a single pure species; partial peptide sequences give only short
    anchors (~10–20 residues) requiring database lookup; the method cannot detect unknowns that do not
    co-migrate with the known member.

    '
  preconditions:
  - At least one member of the target class is already characterized and its extraction/density behavior
    is known
  - The unknown member is physically associated with or co-fractionates with the known member under the
    chosen separation conditions
  - The separation axis resolves the unknown into a distinguishable band or fraction
  - Partial peptide sequencing or equivalent fragment identification is feasible on the excised band
  failure_modes:
  - The unknown does not co-distribute with the known member along any tested separation axis (false negative)
  - The known member's behavior changes under extraction conditions, invalidating the co-distribution
    criterion
  - The co-distributing band is too complex to yield interpretable fragment sequences
  - Database similarity search fails to match the short peptide anchors to any known or novel sequence
sources:
- id: PMC-2132999
  title: 'Claudin-1 and -2: Novel Integral Membrane Proteins Localizing at Tight Junctions with No Sequence
    Similarity to Occludin'
  url: https://doi.org/10.1083/jcb.141.7.1539
solves:
- P-claudin-1-and-2-novel-integral-membrane-proteins-localiz
uses:
- co-distribution-trace-through-fractionation
breaks_obstacle:
- sole-known-member-search-frame
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b71bdd8d6d5d
  domain_engineer:
    role: eng-15
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 55.1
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
    exec_on: eng-04
    box: BoxB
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
- **One-Sentence Insight:** Occludin is not required for tight junction strand formation because a structurally unrelated family of ~22-kD integral membrane proteins—claudins—can form TJ strands on their own, as shown by well-developed TJ in occludin-knockout epithelial cells and by claudin-1/-2 localizing directly to TJ strands [s:007] [s:036] [s:042].
- **The Trick:** The authors used occludin as a biochemical “probe” and searched for another junction-fraction band that survived the same harsh extraction and density-gradient behavior, then cut the broad ~22-kD band in half and sequenced two peptides to recover two related cDNAs [s:007] [s:031] [s:032].
- **Counterfactual:** If the authors had assumed claudins were occludin isotypes, sequence-similarity searches and occludin-binding screens would have missed them, because claudin-1 and -2 showed no sequence similarity to occludin [s:038] [s:033].

## 1. What Was the Problem?
Tight junctions are continuous circumferential seals between epithelial or endothelial cells, and they both restrict paracellular passage of solutes and water and help maintain apical–basolateral polarity [s:003]. Occludin was the only known integral membrane protein localized at tight junctions, and prior work linked it to TJ strand formation and barrier regulation [s:004] [s:005]. The problem was that occludin knockout cells still formed well-developed TJ, proving that occludin was not the only integral membrane protein capable of participating in TJ strands [s:007]. The missing object was therefore an unknown integral membrane TJ protein, present in native TJ strands in an amount not necessarily smaller than occludin [s:028]. The paper’s task was to find that protein without relying on occludin sequence similarity or occludin binding [s:038].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was conceptual as much as technical: occludin was treated as the only known integral membrane TJ protein, so the field lacked a search frame for a structurally different TJ strand component [s:003] [s:007]. Direct sequence-based searches for occludin isotypes failed because no database sequences similar to occludin were found except occludin itself [s:038]. Occludin-centered interaction searches also failed, because yeast two-hybrid analysis and immunoprecipitation with anti-occludin antibodies did not identify good candidates [s:038]. Biological observations reinforced the gap: some endothelial cells and Sertoli cells had TJ but expressed only trace occludin, and occludin extraction or peptide treatment could disturb occludin localization without destroying the continuous TJ strand network [s:006]. The real obstacle was looking for a new TJ protein through occludin’s sequence or binding behavior rather than through its physical co-isolation with TJ strands [s:031].

## 3. What Solution Worked
The working solution was biochemical co-purification anchored to occludin’s behavior, not occludin’s sequence [s:031]. The authors re-examined the chicken liver junction fraction, a preparation already used to identify occludin, and first removed peripheral membrane proteins with 4 M guanidine-HCl [s:011] [s:029]. They then sonicated junctions and fractionated membrane fragments through a stepwise sucrose density gradient, comparing the distribution of the occludin band with nine other guanidine-insoluble bands [s:012] [s:030]. Only band 9, a broad ~22-kD band, showed the same distribution pattern as occludin [s:030] [s:031]. Cutting band 9 into lower and upper halves yielded two peptide sequences, and database similarity searches led to two related mouse cDNAs encoding 211- and 230-amino-acid proteins named claudin-1 and claudin-2 [s:014] [s:032] [s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The authors first confirmed that occludin could be detected as a single ~60-kD silver-stained band in the isolated junction fraction by immunoabsorbing it with anti–chicken occludin serum F44 and comparing banding patterns [s:027].  
2. They removed peripheral proteins by treating the junction fraction with 4 M guanidine-HCl, leaving occludin and nine additional guanidine-insoluble bands labeled bands 1–9 [s:011] [s:029].  
3. They fragmented junctions by sonication, recovered membrane fragments by centrifugation, and separated them through a discontinuous sucrose gradient with interfaces from 0% to 50% sucrose [s:012].  
4. Occludin was abundant at the 25:30%, 30:34%, and 34:38% interfaces, and only band 9 matched that distribution among bands 1–9 [s:030].  
5. The broad band 9 was divided into lower and upper halves, and direct peptide sequencing produced peptide sequence-1 and peptide sequence-2 [s:014] [s:032].  
6. Similarity searches matched peptide sequence-1 to human EST AA305424 and peptide sequence-2 to mouse EST AA116709, guiding PCR and cDNA-library screening [s:016] [s:017].  
7. The isolated cDNAs encoded 211- and 230-amino-acid polypeptides with predicted masses of 22.9 and 24.5 kD, and the two proteins were 38% identical to each other but not similar to occludin [s:033].  
8. Hydrophilicity analysis predicted four transmembrane domains for both claudins, with a rather hydrophobic first extracellular loop [s:033].  
9. FLAG- and GFP-tagged claudin-1 and claudin-2 were expressed in MDCK II cells, and confocal imaging showed precise colocalization with occludin at the most apical lateral membrane region [s:021] [s:035].  
10. Immuno-freeze-fracture replica labeling placed anti-FLAG or anti-GFP gold particles specifically at TJ regions, indicating direct incorporation into TJ strands [s:036].  
11. Northern blotting detected claudin-1 mRNA in all examined tissues, with large amounts in liver and kidney, while claudin-2 expression was restricted mainly to liver and kidney with small amounts in brain [s:037].

## 5. Concrete Walkthrough / Core Equation
A tiny toy check is to verify the paper’s stated amino-acid identity between claudin-1 and claudin-2: 38% identity at the amino-acid sequence level [s:033]. The exact identity fraction is matches divided by the shorter protein length, because claudin-1 has 211 amino acids and claudin-2 has 230 amino acids [s:033]. If 80 aligned positions match, then 80/211 = 0.379146…, which rounds to 38% at the precision reported in the paper [s:033]. This is only a deterministic arithmetic check of the reported identity, not a claim that the authors supplied an alignment matrix [s:033]. The same toy also checks that the longer claudin-2 sequence has 19 more residues than claudin-1, matching 230 − 211 = 19 [s:033]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

claudin1_len = 211
claudin2_len = 230
matches = 80

identity_fraction = matches / min(claudin1_len, claudin2_len)
identity_percent = round(identity_fraction * 100)

assert claudin2_len - claudin1_len == 19
assert identity_percent == 38
assert np.isclose(identity_fraction, 0.379146, atol=1e-6)
```

## 6. Verification & Where It Breaks
The localization evidence is strong because it used two independent tags: FLAG-tagged claudin-1, FLAG-tagged claudin-2, and GFP-tagged claudin-1 all showed TJ localization, excluding the possibility that the tag alone dictated distribution [s:035]. Immuno-freeze-fracture replica labeling then placed gold particles specifically at TJ regions, and the authors interpreted most particles as labeling TJ strands themselves given the 20–25 nm immunogold resolution [s:036]. The biochemical identification is also supported by two orthogonal extraction steps: guanidine insolubility and co-distribution with occludin through sucrose density gradient centrifugation [s:029] [s:030]. The main limits are that specific antibodies against native claudins were difficult to obtain, and the broad ~22-kD band was only partially explained by at least two related polypeptides [s:034] [s:039]. The paper also notes that claudin expression does not correlate simply with TJ strand number across tissues, so expression level alone is not a sufficient predictor of TJ strand abundance [s:040].
