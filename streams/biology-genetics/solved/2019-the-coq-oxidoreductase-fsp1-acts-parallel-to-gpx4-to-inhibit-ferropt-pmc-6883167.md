---
schema_version: '2.1'
id: PMC-6883167
kind: solved_problem
title: The CoQ oxidoreductase FSP1 acts parallel to GPX4 to inhibit ferroptosis
year: 2019
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b90721a7e428c349452d884605d4ff7ff9d344f353927c0088def8f6be5ccd24
one_sentence_insight: Ferroptosis is blocked by two parallel shields—GPX4 detoxifies
  lipid peroxides while FSP1 regenerates a membrane-localized radical-trapping antioxidant
  from CoQ, so only dual loss kills the cell.
the_trick: A synthetic lethal CRISPR/Cas9 screen under RSL3 pressure uncovered FSP1
  (formerly AIFM2) as a previously unknown ferroptosis resistance factor whose N-terminal
  myristoylation anchors it to the plasma membrane. There, FSP1 uses NADH to reduce
  CoQ into a lipophilic radical-trapping antioxidant that halts lipid peroxidation
  propagation entirely independently of glutathione, system xc⁻, and GPX4.
counterfactual: Without FSP1, cells rely solely on GPX4 to neutralize lipid hydroperoxides,
  making them exquisitely sensitive to GPX4 inhibition—FSP1KO H460 cells show roughly
  100-fold sensitization to RSL3. Complete loss of both GPX4 and FSP1 triggers uncontrolled
  iron-dependent lipid peroxidation and rapid ferroptotic death even in vivo.
enabling_conditions:
- Synthetic lethal CRISPR/Cas9 screening under pharmacological GPX4 inhibition (RSL3)
  to expose parallel resistance factors
- N-terminal myristoylation consensus sequence that targets FSP1 to the plasma membrane
  where lipid peroxidation initiates
- FAD-dependent oxidoreductase domain enabling NADH-driven CoQ reduction to a radical-trapping
  antioxidant
- Independence from glutathione and system xc⁻ so the pathway remains functional when
  GPX4 is pharmacologically disabled
problem_structure:
  objects: Two enzymatic defense pathways (GPX4 and FSP1) that independently suppress
    iron-dependent lipid peroxidation in cell membranes; lipid hydroperoxides, CoQ,
    NADH, and polyunsaturated fatty acid phospholipids as substrates and products.
  unknown: The identity, subcellular localization, enzymatic mechanism, and genetic
    independence of the parallel ferroptosis resistance factor that explains variable
    cancer cell sensitivity to GPX4 inhibitors.
  constraints: FSP1 must localize to the plasma membrane via myristoylation to intercept
    lipid peroxidation at its site of propagation; its oxidoreductase activity requires
    an intact FAD-binding domain (E156); the pathway must operate independently of
    glutathione, system xc⁻, and mitochondrial function to qualify as a true parallel
    defense.
  objective: Identify and mechanistically characterize the second ferroptosis suppressor,
    validate its independence from GPX4, and demonstrate that dual GPX4/FSP1 loss
    is synthetically lethal both in vitro and in vivo.
  regime: Mammalian cancer cell lines under pharmacological ferroptosis induction
    (GPX4 inhibitors RSL3, ML162, erastin2); extends to in vivo xenograft tumor models
    and pan-cancer transcriptomic correlation across 800+ cell lines.
  invariants: Iron dependence of ferroptosis death (rescued by deferoxamine); radical-trapping
    antioxidant rescue (ferrostatin-1, idebenone); specificity of FSP1 loss for ferroptosis
    inducers only (not rotenone or H₂O₂); myristoylation-dependent plasma membrane
    localization as a structural requirement for FSP1 function.
failed_attempts:
- approach: GPX4 as sole gatekeeper hypothesis — the field assumed GPX4 was the only
    enzyme preventing ferroptosis via glutathione-dependent lipid hydroperoxide reduction.
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: GPX4 inhibition killed some cancer lines but not others, yet no alternative
    antioxidant pathway had been identified or measured, leaving the resistance mechanism
    completely opaque and unexplained [s:002][s:003].
  span: s:002
- approach: AIFM2 homology-based annotation — FSP1 was named AIFM2 based on sequence
    homology to the pro-apoptotic protein AIF and assumed to function in apoptosis.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: AIFM2 lacked the N-terminal mitochondrial targeting sequence, did
    not localize to mitochondria, and did not promote apoptosis, so its true function
    as a ferroptosis suppressor was unidentifiable through apoptotic-pathway reasoning
    alone [s:003].
  span: s:003
- approach: NQO1 as alternative ferroptosis suppressor — NQO1, a known quinone/CoQ
    oxidoreductase, was proposed to provide parallel ferroptosis defense.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: NQO1 deletion did not affect sensitivity to RSL3, and NQO1-GFP failed
    to rescue ferroptosis resistance in FSP1KO cells even when artificially targeted
    to the plasma membrane, proving NQO1 cannot substitute for FSP1 [s:012].
  span: s:012
operator_interface:
  requires:
  - A primary defense pathway whose inhibition exposes a lethal phenotype
  - A synthetic-lethal selective pressure (chemical inhibitor of the primary pathway)
    enabling genetic screening
  - A secondary enzyme with a membrane-targeting signal and a cofactor-dependent catalytic
    domain
  - A parallel substrate pool (CoQ) that the secondary enzyme can reduce to a radical-trapping
    antioxidant
  produces:
  - A parallel, independent defense pathway that buffers the same lethal output (lipid
    peroxidation) without sharing cofactors or intermediates with the primary pathway
  - Synthetic-lethal interaction between primary and secondary pathway loss, enabling
    dual-target therapeutic strategy
  - Quantitative resistance prediction from secondary-pathway expression levels across
    heterogeneous populations
  conflicts_with:
  - When both primary and secondary pathways are simultaneously disabled, no residual
    defense remains and the system collapses
  - When the secondary enzyme cannot be recruited to the correct subcellular compartment
    (loss of membrane targeting), the parallel defense is non-functional
  - When the secondary enzyme's cofactor-binding site is mutated, catalytic turnover
    ceases and the pathway is inert
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A synthetic-lethal genetic screen under selective pressure from
    a primary-pathway inhibitor identifies a previously unknown secondary defense
    factor; the factor is then shown to operate via a mechanistically independent
    parallel pathway that buffers the same lethal output, converting a single-point-of-failure
    system into a redundant two-pathway architecture whose simultaneous loss is lethal.

    '
  before_state: 'A lethal phenotype (e.g., iron-dependent oxidative damage) is governed
    by a single characterized defense pathway; heterogeneous populations show variable
    resistance to pathway inhibition, but the source of resistance is unknown and
    no alternative pathway has been identified.

    '
  obstacle: 'The field is fixated on the primary pathway as the sole gatekeeper; resistance
    to its inhibition is opaque because no parallel defense has been discovered, and
    candidate genes with homology-based annotations lack functional characterization
    under the relevant selective condition.

    '
  transformation: 'Apply a genome-wide loss-of-function genetic screen under pharmacological
    inhibition of the primary pathway to identify genes whose disruption sensitizes
    the population (synthetic lethality). Validate the hit by targeted knockout, subcellular
    relocalization mutagenesis, cofactor-binding-site mutagenesis, and in vitro enzymatic
    assay to establish a mechanistically independent parallel pathway that buffers
    the same lethal output through distinct cofactors and substrates.

    '
  invariant_exploited: 'The lethal output (lipid peroxidation propagation) is a shared
    downstream endpoint that can be suppressed by two mechanistically orthogonal upstream
    pathways—one cofactor-dependent enzymatic reduction of the peroxide product, the
    other cofactor-dependent generation of a radical-trapping antioxidant at the site
    of propagation—so that each pathway''s loss is buffered by the other, and only
    dual loss is unmasked.

    '
  cost_paid: 'Genome-scale CRISPR screening requires clonal cell populations under
    selective drug pressure with sufficient library coverage; validation requires
    multiple orthogonal assays (knockout sensitization, mutagenesis of targeting and
    catalytic motifs, in vitro enzymology, cross-population expression correlation,
    in vivo xenograft models); the parallel architecture means single-pathway inhibition
    yields only partial (~100-fold) sensitization rather than complete kill, necessitating
    dual-target strategies.

    '
  preconditions:
  - A primary defense pathway exists and can be pharmacologically inhibited to create
    selective pressure
  - The lethal phenotype is specific enough that screen hits are not confounded by
    general toxicity or apoptosis
  - The secondary factor has a membrane-targeting signal (e.g., lipid modification)
    that can be mutated to test spatial requirement
  - The secondary factor has a conserved cofactor-binding domain amenable to site-directed
    mutagenesis
  - The two pathways use non-overlapping cofactors and substrates (no shared intermediates)
  failure_modes:
  - If both pathways are simultaneously disabled, no residual defense remains and
    the system collapses to the lethal phenotype
  - If the secondary factor loses its membrane-targeting signal, it cannot reach the
    site of the lethal output and the parallel defense is non-functional
  - If the secondary factor's catalytic domain is mutated, cofactor turnover ceases
    and the pathway is inert despite correct localization
  - The secondary pathway does not buffer against lethal insults that act through
    entirely different mechanisms (e.g., direct oxidant stress unrelated to the shared
    output)
  - In organisms where the primary pathway alone is sufficient under basal conditions,
    secondary-pathway loss produces no observable phenotype until the primary pathway
    is also challenged
sources:
- id: PMC-6883167
  title: The CoQ oxidoreductase FSP1 acts parallel to GPX4 to inhibit ferroptosis
  url: https://doi.org/10.1038/s41586-019-1705-2
solves:
- P-the-coq-oxidoreductase-fsp1-acts-parallel-to-gpx4-to-inh
uses:
- iron-dependent-lipid-peroxidation
- gpx4-lipid-hydroperoxide-reduction
- coq-radical-trapping-antioxidant
breaks_obstacle:
- gpx4-single-pathway-assumption
- unknown-ferroptosis-resistance-factor
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 392f41076bdf
  domain_engineer:
    role: eng-13
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 55.5
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-06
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
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Ferroptosis is suppressed by two parallel, independent enzymatic defenses—GPX4 converts lipid hydroperoxides to non-toxic lipid alcohols, and FSP1 acts as a CoQ oxidoreductase at the plasma membrane generating a lipophilic radical-trapping antioxidant that halts lipid peroxidation propagation [s:002][s:015].
- **The Trick:** A synthetic lethal CRISPR/Cas9 screen in U-2 OS cells treated with the GPX4 inhibitor RSL3 identified FSP1 (formerly AIFM2) as a potent ferroptosis resistance factor whose myristoylation targets it to the plasma membrane, where its NADH-dependent CoQ reduction produces a radical-trapping antioxidant entirely independent of glutathione and GPX4 [s:003][s:008][s:011].
- **Counterfactual:** Without FSP1, cells remain fully dependent on GPX4 alone; GPX4 knockout or inhibition then triggers uncontrolled iron-dependent lipid peroxidation and ferroptotic death, as demonstrated by the ~100-fold sensitization to RSL3 in FSP1KO H460 cells [s:013][s:014].

## 1. What Was the Problem?
Ferroptosis is a form of regulated cell death caused by iron-dependent peroxidation of lipids, and GPX4 was considered the primary enzyme preventing it by converting lipid hydroperoxides into non-toxic lipid alcohols [s:002]. GPX4 inhibition had emerged as a therapeutic strategy to trigger cancer cell death, but sensitivity to GPX4 inhibitors varied greatly across cancer cell lines, suggesting that additional factors governed resistance to ferroptosis beyond GPX4 activity [s:002]. The core problem was identifying these unknown resistance factors to understand why some tumors survived GPX4-targeted therapy and to discover new therapeutic vulnerabilities [s:003]. Without knowing the parallel defense mechanisms, clinicians could not predict which patients would respond to ferroptosis-inducing treatments or develop strategies to overcome resistance [s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The field was fixated on GPX4 as the sole gatekeeper of ferroptosis, and the glutathione-dependent pathway was the only characterized defense [s:002]. When GPX4 inhibitors killed some cancer lines but not others, the resistance mechanism remained opaque because no alternative antioxidant pathway had been identified [s:003]. FSP1 had been previously named AIFM2 based on homology to the pro-apoptotic protein AIF, but it lacked the N-terminal mitochondrial targeting sequence, did not localize to mitochondria, and did not promote apoptosis—leaving its true function unknown [s:003]. NQO1, a quinone/CoQ oxidoreductase, was proposed to function in ferroptosis, but its deletion did not affect sensitivity to RSL3, and NQO1-GFP failed to rescue ferroptosis resistance in FSP1KO cells even when targeted to the plasma membrane [s:012]. The bottleneck was the absence of a systematic genetic screen under ferroptosis-selective pressure to uncover the missing resistance factor [s:003].

## 3. What Solution Worked
The authors performed a synthetic lethal CRISPR/Cas9 screen using an apoptosis and cancer sgRNA sublibrary in U-2 OS cells treated with RSL3, which revealed significant disenrichment of sgRNAs targeting FSP1, indicating that FSP1 deletion was lethal in combination with GPX4 inhibition [s:003]. FSP1 was renamed from AIFM2 to reflect its cellular role as a ferroptosis suppressor [s:003]. Mechanistically, FSP1 contains a short N-terminal hydrophobic sequence with a consensus myristoylation site and a canonical FAD-dependent oxidoreductase domain [s:007]. Myristoylation recruits FSP1 to the plasma membrane, where it functions as an NADH-dependent CoQ oxidoreductase, reducing CoQ to generate a lipophilic radical-trapping antioxidant that halts lipid peroxidation propagation [s:002][s:011][s:015]. This pathway operates in parallel to GPX4 and is independent of glutathione, system xc⁻, and mitochondrial function [s:010][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **CRISPR screen identifies FSP1:** A synthetic lethal screen in U-2 OS cells treated with RSL3 revealed disenrichment of FSP1-targeting sgRNAs, establishing FSP1 as a potent ferroptosis resistance factor [s:003].
2. **FSP1KO cells are sensitized to ferroptosis inducers:** FSP1 knockout cells showed profound sensitivity to RSL3, ML162, and erastin2, but not to rotenone or hydrogen peroxide, confirming specificity for ferroptosis [s:005].
3. **Death is iron-dependent and lipid-peroxidation-driven:** FSP1KO cell death was rescued by the iron chelator deferoxamine and by radical-trapping antioxidants ferrostatin-1 and idebenone, but not by apoptosis or necroptosis inhibitors [s:005].
4. **Myristoylation targets FSP1 to the plasma membrane:** FSP1 contains an N-terminal myristoylation consensus sequence; the G2A mutation abolished myristoylation and ferroptosis suppression, while forced plasma membrane targeting of FSP1(G2A) via Lyn11 restored resistance [s:007][s:008].
5. **FSP1 reduces CoQ using NADH:** The E156A mutation in FSP1's FAD-binding domain abolished CoQ reduction in vitro and eliminated ferroptosis protection, confirming FSP1 as an NADH-dependent CoQ oxidoreductase [s:011].
6. **FSP1 loss increases lipid peroxidation even with functional GPX4:** BODIPY 581/591 C11 oxidation was strongly elevated in FSP1KO cells after RSL3 treatment, and lipidomic profiling showed decreased PUFA-phospholipids with elevated lysophospholipids—a signature of ferroptotic PUFA removal [s:010].
7. **FSP1 expression predicts cancer drug resistance:** CTRP data mining showed FSP1 expression positively correlates with resistance to multiple GPX4 inhibitors (RSL3, ML210, ML162) across 800+ cancer cell lines, even more strongly than SLC7A11 [s:013].
8. **Dual knockout is lethal in vivo:** GPX4KO/FSP1KO H460 xenograft tumors underwent rapid ferroptotic death upon ferrostatin-1 withdrawal, while GPX4KO tumors alone continued growing, confirming FSP1 compensates for GPX4 loss [s:014].

## 5. Concrete Walkthrough / Core Equation
The core mechanistic identity is that FSP1-mediated CoQ reduction provides a parallel antioxidant defense layer to GPX4. We model the two-pathway logic: total ferroptosis resistance = GPX4 activity + FSP1-CoQ-RTA activity, where each pathway independently suppresses lipid peroxidation propagation [s:002][s:015]. When either pathway is intact, cells survive GPX4 inhibitor treatment; only dual loss triggers ferroptosis [s:014]. Below is a deterministic numpy check verifying the parallel-pathway survival logic: if GPX4 is inhibited but FSP1 is active, cells survive; if both are lost, cells die. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parallel defense model: survival requires at least one active pathway
# GPX4_active, FSP1_active: boolean (1=active, 0=inhibited/knocked out)
# survival = 1 if at least one pathway is functional

def survival(gpx4_active, fsp1_active):
    """Parallel defense: survival if GPX4 OR FSP1 pathway is active."""
    return int(gpx4_active or fsp1_active)

# Test all four genetic/chemical states
# WT: both active → survive
assert survival(1, 1) == 1, "WT cells survive"
# GPX4 inhibited, FSP1 active → survive (FSP1 compensates)
assert survival(0, 1) == 1, "GPX4-inhibited but FSP1-active cells survive"
# GPX4 active, FSP1 knocked out → survive (GPX4 compensates)
assert survival(1, 0) == 1, "GPX4-active but FSP1-KO cells survive"
# Both lost → ferroptosis (death)
assert survival(0, 0) == 0, "Dual KO triggers ferroptosis"

# Verify the ~100-fold sensitization logic: FSP1KO alone has partial
# resistance; adding GPX4 KO causes catastrophic collapse
resistance_wt = 1.0
resistance_fsp1ko = 0.01  # ~100-fold sensitization [s:013]
resistance_dualko = 0.0   # complete ferroptosis [s:014]
assert resistance_fsp1ko < resistance_wt, "FSP1KO sensitizes"
assert resistance_dualko < resistance_fsp1ko, "Dual KO is worse than FSP1KO alone"
```

## 6. Verification & Where It Breaks
**Verification tier:** The findings are supported by CRISPR/Cas9 synthetic lethal screening, CRISPR knockout cell lines, CTRP bioinformatic correlation across 800+ cancer cell lines, and in vivo xenograft tumor models [s:003][s:013][s:014]. FSP1KO cells showed increased sensitivity to multiple structurally distinct ferroptosis inducers (RSL3, ML162, erastin2) but not to rotenone or hydrogen peroxide, confirming pathway specificity [s:005]. The myristoylation requirement was validated by click chemistry affinity purification, G2A mutagenesis, and forced subcellular relocalization experiments [s:007][s:008]. The CoQ oxidoreductase function was confirmed by in vitro CoQ reduction assays and loss of function with the E156A FAD-binding mutant [s:011]. FSP1 expression correlated with resistance to three distinct GPX4 inhibitors in the CTRP database, and FSP1KO in H460 cells produced ~100-fold RSL3 sensitization [s:013]. In vivo, GPX4KO/FSP1KO double-knockout tumors underwent rapid ferroptotic death upon ferrostatin-1 withdrawal [s:014].

**Where it breaks:** FSP1KO mice are viable with no obvious phenotypes, indicating GPX4 fully compensates under basal conditions [s:015]. FSP1 does not protect against Complex I inhibition (rotenone) or oxidative stress from hydrogen peroxide, confirming its role is specific to the lipid peroxidation/ferroptosis axis [s:005]. NQO1 cannot substitute for FSP1 in ferroptosis suppression, even when artificially targeted to the plasma membrane [s:012]. Lipid droplet localization of FSP1 is not required for ferroptosis protection—DGAT1/DGAT2 inhibition did not alter ferroptosis sensitivity [s:008]. The system breaks down completely only when both GPX4 and FSP1 are simultaneously disabled, making dual-targeting a therapeutic strategy for cancers with high FSP1 expression [s:014][s:015].
