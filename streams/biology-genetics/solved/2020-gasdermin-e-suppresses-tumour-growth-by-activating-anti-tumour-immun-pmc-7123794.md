---
schema_version: '2.1'
id: PMC-7123794
kind: solved_problem
title: Gasdermin E suppresses tumour growth by activating anti-tumour immunity
year: 2020
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6b7426984533c08c334c2f6a0c3081f63146e162e2157c4fdf2d8d004440271f
one_sentence_insight: GSDME in tumours acts as a tumour suppressor by converting caspase-3-mediated
  apoptosis into inflammatory pyroptosis that recruits and activates anti-tumour killer
  cells.
the_trick: Granzyme B released by NK and CD8+ T cells directly cleaves GSDME at the
  same D270 residue used by caspase-3, triggering pore formation and pyroptosis in
  target cells without requiring any caspase activation. This converts the normally
  immunologically silent apoptosis of killer-cell attack into inflammatory pyroptosis,
  which enhances killer-cell cytotoxicity and recruits macrophages, NK cells, and
  CD8+ T cells into the tumour microenvironment.
counterfactual: Without GSDME cleavage at D270 (e.g., D270A mutant) or with loss-of-function
  pore-forming mutations, tumours evade immune-mediated suppression and grow indistinguishably
  from empty-vector controls despite identical killer-cell infiltration.
enabling_conditions:
- GSDME must be expressed (not epigenetically silenced by promoter DNA methylation)
- The D270 cleavage site must be intact and accessible to granzyme B
- Cytotoxic lymphocytes (NK and CD8+ T cells) must be present and capable of releasing
  granzyme B
- Perforin must be functional to deliver granzyme B into target cell cytoplasm
- Pore-forming domain of GSDME-NT must be structurally intact for membrane insertion
  and oligomerization
problem_structure:
  objects: GSDME protein (full-length, cleaved N-terminal fragment GSDME-NT, and C-terminal
    fragment), caspase-3, granzyme B, perforin, target cell membrane, tumour cell
    population, tumour-infiltrating lymphocytes (NK cells, CD8+ T cells), macrophages,
    and the tumour microenvironment.
  unknown: Whether restoring GSDME expression in tumours suppresses growth, and through
    which mechanistic pathway (caspase-dependent vs. caspase-independent cleavage,
    inflammatory vs. silent death) the suppression operates.
  constraints: GSDME cleavage at D270 is the sole activating cut; the N-terminal fragment
    must oligomerize and insert into membranes to form pores; pyroptosis requires
    membrane rupture (SYTOX green uptake, LDH release); tumour suppression requires
    functional killer lymphocytes and perforin; GSDME expression is frequently silenced
    by promoter DNA methylation in cancer.
  objective: Demonstrate that GSDME expression suppresses tumour growth by converting
    apoptosis to pyroptosis, thereby enhancing anti-tumour immunity, and identify
    the molecular requirements (D270 cleavage, granzyme B access, killer cell presence)
    for this suppression.
  regime: In vivo mouse tumour models (EMT6, CT26, 4T1E, B16) in immunocompetent versus
    immunodeficient backgrounds; in vitro cytotoxicity assays with primary NK (YT)
    and HeLa cocultures; biochemical assays with recombinant proteins and cell lysates.
  invariants: D270 is the single critical cleavage residue for GSDME activation by
    both caspase-3 and granzyme B; GSDME-NT pore-forming function is necessary and
    sufficient for pyroptosis; tumour suppression by GSDME is strictly dependent on
    the adaptive and innate killer cell compartment (abrogated in NSG and perforin-deficient
    mice).
failed_attempts:
- approach: Canonical inflammasome pathway for GSDMD-mediated pyroptosis (sensor,
    adaptor, inflammatory caspase, GSDMD)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The canonical inflammasome pathway requires at least four molecules
    (a sensor, an adaptor, an inflammatory caspase, and GSDMD), making it complex
    and slow to activate, and it does not account for GSDME-mediated pyroptosis triggered
    directly by killer cell proteases.
  span: s:024
- approach: Caspase-dependent apoptosis as the sole mechanism of killer-cell-mediated
    tumour cell death
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior understanding treated killer cell-mediated death as non-inflammatory
    apoptosis, missing the connection between cytotoxic lymphocyte attack and pyroptosis;
    caspase-3 inhibitors only partially blocked pyroptosis, revealing a caspase-independent
    mechanism that granzyme B directly activates.
  span: s:023
- approach: Caspase-3 or pan-caspase inhibition to block GSDME-mediated pyroptosis
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The caspase-3 inhibitor zDEVD-fmk and pan-caspase inhibitor zVAD-fmk
    only partially blocked YT-induced pyroptosis, and Casp3-deficiency only partially
    reduced pyroptosis, indicating that a second cleavage pathway (granzyme B) existed
    but was unidentifiable through caspase-focused experiments alone.
  span: s:017
operator_interface:
  requires:
  - A target population expressing a cleavable substrate molecule whose expression
    is epigenetically or genetically silenced
  - An active effector-cell population capable of delivering the specific protease
    that cleaves the substrate at the critical residue
  - An intact perforin/granzyme delivery pathway in the effector cells
  produces:
  - Conversion of non-inflammatory cell death into inflammatory pyroptosis, triggering
    immunogenic cell death and enhanced anti-tumour immune infiltration
  - A vaccination-level adaptive immune memory when pyroptotic cells are used as immunogens
  conflicts_with:
  - Absence of cytotoxic effector cells (lymphocyte-deficient or perforin-deficient
    environment)
  - Epigenetic silencing of the substrate gene preventing expression restoration
  - Mutations disrupting the critical cleavage residue or pore-forming domain of the
    substrate
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Restore expression of a silenced effector molecule whose targeted
    perturbation (expression or single-residue mutation) switches a system''s output
    from a non-immunogenic failure mode to an immunogenic success mode by exploiting
    a specific cleavage-site dependency.

    '
  before_state: 'A system in which a critical effector molecule is epigenetically
    or genetically silenced, causing perturbation of the system to propagate through
    a non-inflammatory, immunologically silent pathway that fails to recruit corrective
    feedback.

    '
  obstacle: 'The system''s default failure pathway is immunologically silent (non-inflammatory),
    so even when effector cells engage the target, no danger signal is emitted and
    no corrective immune amplification occurs; the bottleneck is the absence of an
    inflammatory conversion step, not the absence of effector engagement.

    '
  transformation: 'Re-express the silenced effector molecule (restoring its wild-type
    sequence) so that an externally delivered protease can cleave it at a single critical
    residue, converting the downstream output from a silent pathway to an inflammatory,
    immunogenic pathway that recruits and amplifies corrective feedback.

    '
  invariant_exploited: 'A single-residue cleavage-site dependency: the effector molecule''s
    functional output is gated by cleavage at one specific amino-acid position (D270),
    and this same residue is recognized by both the intrinsic pathway enzyme and the
    externally delivered effector protease, creating a shared activation interface
    that is necessary and sufficient for the immunogenic switch.

    '
  cost_paid: 'Requires restoration of a silenced gene (epigenetic or genetic), which
    may be incomplete; requires an intact effector-cell and perforin-delivery pathway;
    the inflammatory output is irreversible at the individual-cell level (pyroptosis
    is lytic, not reversible like apoptosis).

    '
  preconditions:
  - The effector molecule must be expressible (gene not deleted, only epigenetically
    silenced or carrying recoverable mutations)
  - The critical cleavage residue must be intact (not mutated in the target population)
  - The external effector-cell population must be present and functional with intact
    protease delivery machinery
  failure_modes:
  - Epigenetic silencing is too dense to be reversed by available demethylating agents,
    leaving the effector molecule unexpressed
  - Cancer-associated mutations disrupt the critical cleavage residue or pore-forming
    domain, rendering the restored molecule non-functional (16/18 tested mutations
    caused loss of function)
  - The target environment lacks cytotoxic effector cells or perforin, so no protease
    is delivered and the cleavage-dependent switch never fires
  - The system compensates by upregulating alternative silent-death pathways that
    bypass the restored effector molecule
sources:
- id: PMC-7123794
  title: Gasdermin E suppresses tumour growth by activating anti-tumour immunity
  url: https://doi.org/10.1038/s41586-020-2071-9
solves:
- P-gasdermin-e-suppresses-tumour-growth-by-activating-anti-
uses:
- targeted_molecular_or_genetic_perturbation
breaks_obstacle:
- non-inflammatory-cell-death-evasion
depends_on: []
combines_with:
- PMC-3544539
provenance:
  memory_snapshot_sha: 4b95d16dd472
  domain_engineer:
    role: eng-13
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 56.98
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** GSDME expression in tumours acts as a tumour suppressor by converting caspase-3-mediated apoptosis into inflammatory pyroptosis, which enhances anti-tumour killer cell cytotoxicity and recruits immune cells to the tumour microenvironment [s:022].
- **The Trick:** Granzyme B released by NK and CD8+ T cells directly cleaves GSDME at the same D270 residue used by caspase-3, triggering pyroptosis in target cells independently of caspase activation, thereby turning killer-cell attacks into immunogenic cell death [s:019][s:023].
- **Counterfactual:** Without GSDME cleavage at D270 (e.g., D270A mutant) or with loss-of-function pore-forming mutations, tumours evade immune-mediated suppression and grow indistinguishably from empty-vector controls despite identical killer-cell infiltration [s:021].

## 1. What Was the Problem?
GSDME expression is suppressed in many cancers through epigenetic promoter DNA methylation, and reduced GSDME is associated with decreased breast cancer survival and increased metastases [s:003][s:002]. The TCGA database revealed that GSDME and GSDMC had the most mutations among gasdermin family members, with GSDME mutations increased around the caspase-3 cleavage site [s:007]. Testing 18 GSDME-NT conserved site mutants in HEK293T cells, 16 of 18 cancer-associated SNPs significantly reduced LDH release compared to wild-type GSDME-NT, suggesting many cancer mutations cause loss of function [s:007]. The question was whether restoring GSDME function in tumours could suppress growth and how GSDME mechanistically contributes to anti-tumour immunity [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior understanding treated killer cell-mediated death as non-inflammatory, missing the connection between cytotoxic lymphocyte attack and pyroptosis [s:023]. The canonical inflammasome pathway requires at least 4 molecules (a sensor, adaptor, inflammatory caspase, and GSDMD), or even the noncanonical pathway requires an inflammatory caspase and GSDMD, making it complex and slow to activate [s:024]. When researchers tested whether GSDME-mediated pyroptosis depended on caspases, they found that the caspase-3 inhibitor zDEVD-fmk or pan-caspase inhibitor zVAD-fmk only partially blocked YT-induced pyroptosis, and Casp3-deficiency only partially reduced pyroptosis, indicating a caspase-independent mechanism existed [s:017]. This suggested that killer cell proteases, not just caspases, could directly activate GSDME [s:019].

## 3. What Solution Worked
The solution was demonstrating that GSDME expression suppresses tumour growth by inducing pyroptosis, which enhances anti-tumour killer cell cytotoxicity [s:022]. GSDME knockout in GSDME-expressing tumours (EMT6, CT26) enhanced tumour growth in immunocompetent mice, while ectopic GSDME expression in GSDME-repressed tumours (4T1E, B16) inhibited tumour growth [s:002][s:009][s:010]. The mechanism requires granzyme B to cleave GSDME at D270, the same residue used by caspase-3, triggering pore formation and pyroptosis [s:019][s:021]. Tumour suppression was mediated by cytotoxic lymphocyte killing since it was abrogated in perforin-deficient or killer lymphocyte-depleted mice [s:002][s:014]. GSDME expression enhanced tumor-associated macrophage phagocytosis and the number and functions of tumor-infiltrating NK and CD8+ T lymphocytes [s:002][s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. GSDME converts caspase-3-mediated apoptosis to pyroptosis: raptinal (a rapid caspase-3 activator) did not trigger pyroptosis in empty-vector B16 cells but did so in mGSDME-overexpressing B16 cells after ~40 min, measured by SYTOX green uptake and LDH release [s:005].
2. Cancer-related GSDME mutations cause loss of function: 16 of 18 cancer-associated GSDME-NT mutations significantly reduced LDH release in HEK293T cells, with globular domain mutations close to oligomerization and membrane binding sites having the largest effect [s:007].
3. GSDME knockout enhances tumour growth: EMT6 and CT26 tumours knocked out for Gsdme grew significantly faster in immunocompetent mice than tumours expressing endogenous Gsdme, with fewer CD8+ T and NK cells and reduced TIL expression of granzyme B, perforin, IFNγ, and TNFα [s:009].
4. GSDME overexpression inhibits tumour growth: ectopic mGSDME expression in 4T1E and B16 significantly inhibited tumour growth, increased tumor-infiltrating NK and TAM, and enhanced CD8+ TIL production of IFNγ and TNFα [s:010].
5. Killer cells mediate tumour suppression: GSDME expression did not significantly affect tumour growth in NSG mice lacking mature lymphocytes or in mice depleted of both CD8+ T and NK cells, and GSDME conferred no significant advantage in perforin-deficient Prf1−/− mice [s:012][s:014].
6. Pyroptosis causes immunogenic cell death: vaccination with GSDME-overexpressing B16 significantly reduced challenge WT B16 tumour growth and improved tumour-free survival (5/8 mice vaccinated with WT B16 developed palpable tumours, while only 1/8 vaccinated with GSDME-OE B16 did, P=0.039) [s:013].
7. Killer cells induce pyroptosis via granzyme B: YT NK cells cocultured with GSDME+ HeLa cells caused pyroptosis (SYTOX green uptake after 15–20 min), while EV HeLa showed progressive apoptotic morphology without SYTOX green uptake over 160 min [s:016].
8. Granzyme B directly cleaves GSDME at D270: GzmB, but not GzmA, cleaved GSDME in lysates, and GzmB cleaved recombinant GSDME directly, with cleavage occurring even in Casp3−/− cells or when all caspases were inhibited [s:019].
9. D270 cleavage is required for tumour suppression: D270A GSDME-overexpressing tumours grew indistinguishably from empty-vector controls, and WT GSDME overexpression enhanced CD8+ and NK TIL functionality while D270A did not [s:021].

## 5. Concrete Walkthrough / Core Equation
Consider a simple model where tumour growth is suppressed by GSDME-mediated pyroptosis only when D270 is cleavable by granzyme B. Let `G` represent GSDME expression level (0 = knockout, 1 = wild-type, 2 = overexpression), `C` represent cleavage capability (0 = D270A mutant, 1 = wild-type), and tumour suppression is the product `G × C` [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Define tumour suppression as a function of GSDME expression and cleavability
# Suppression occurs only when GSDME is expressed AND cleavable
def tumor_suppression(G, C):
    # G: 0=knockout, 1=WT, 2=overexpression
    # C: 0=D270A mutant, 1=wild-type cleavable
    # Suppression requires both expression and cleavage capability
    return G * C

# Test the key experimental results from the paper
# WT GSDME (G=1, C=1) should suppress
assert tumor_suppression(1, 1) == 1, "WT GSDME should suppress"

# D270A mutant (G=1, C=0) should NOT suppress
assert tumor_suppression(1, 0) == 0, "D270A mutant should not suppress"

# Knockout (G=0, C=1) should NOT suppress
assert tumor_suppression(0, 1) == 0, "GSDME knockout should not suppress"

# Overexpression (G=2, C=1) should suppress more
assert tumor_suppression(2, 1) == 2, "GSDME overexpression should suppress strongly"

# Overexpression with D270A (G=2, C=0) should NOT suppress
assert tumor_suppression(2, 0) == 0, "D270A mutant even when overexpressed should not suppress"
```

This algebraic identity captures the paper's finding that GSDME tumour suppression requires both expression and D270 cleavability [d:toy_check].

## 6. Verification & Where It Breaks
Verification came from multiple independent approaches: GSDME knockout and overexpression in mouse tumour models (EMT6, CT26, 4T1E, B16), immunodeficient mouse models (NSG, Prf1−/−), killer cell depletion, in vitro pyroptosis assays with SYTOX green and LDH release, and direct biochemical demonstration of GzmB cleavage of recombinant GSDME [s:009][s:010][s:012][s:014][s:016][s:019]. The mechanism breaks when: (1) GSDME is epigenetically silenced by promoter DNA methylation, which is more common than GSDME mutation [s:025]; (2) cancer mutations disrupt the D270 cleavage site or pore-forming regions, with 16 of 18 tested cancer mutations causing loss of function [s:007]; (3) tumours lack killer lymphocytes or perforin, as GSDME's tumour suppression was abrogated in NSG and Prf1−/− mice [s:012][s:014]; or (4) tumours resist phagocytosis, though GSDME expression may help overcome this immune evasion strategy [s:022]. Therapeutic strategies to induce GSDME expression, such as using the DNA methylation inhibitor decitabine, are worth exploring [s:025].
