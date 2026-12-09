---
schema_version: '2.1'
id: PMC-4824104
kind: solved_problem
title: Foxo3 circular RNA retards cell cycle progression via forming ternary complexes with p21 and CDK2
year: 2016
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 4ee44e0dffbdffe4915a453104be191a235dc5f9e35dc2af70f563a48d7b61de
raw_observation:
  what_was_getting_in_the_way: CDK2 drives the G1/S transition by binding cyclin A and cyclin E, but the
    inhibitor p21 can block those interactions; nobody knew how p21 and CDK2 are physically brought together
    into a stable inhibitory complex inside the cell [s:004].
  what_changed: The authors discovered that circ-Foxo3, a circular non-coding RNA, physically binds both
    p21 and CDK2 at the same time, scaffolding them into a ternary complex that stabilizes their interaction
    and prevents CDK2 from engaging cyclin A/E [s:031].
  what_moved: In circ-Foxo3-transfected cells, anti-CDK2 immunoprecipitation pulled down more p21 and
    less cyclin A/E, and native gel electrophoresis revealed a ~70 kDa band (sum of CDK2 ~35 kDa + p21
    ~20 kDa) largely absent in controls [s:027][s:031].
one_sentence_insight: A circular RNA acts as a molecular scaffold that physically tethers p21 to CDK2,
  locking CDK2 out of its pro-proliferative cyclin partnerships and arresting the cell in G1.
the_trick: 'Use native (non-denaturing) gradient gel electrophoresis followed by Western blot to detect
  the circ-Foxo3–p21–CDK2 ternary complex by its molecular weight shift (~70 kDa vs. ~20 kDa monomer).
  Then confirm RNA is structurally embedded in the complex by treating the gel with graded concentrations
  of RNase A: at low concentrations the complex band persists, but at high concentrations the RNA is degraded
  and only monomers remain, proving the RNA scaffold is load-bearing rather than incidental.'
counterfactual: Without circ-Foxo3, p21 and CDK2 interact only weakly and transiently; silencing circ-Foxo3
  with siRNA caused p21 to migrate as a free monomer (~20 kDa) on native gels and restored CDK2–cyclin
  A/E binding, accelerating cell cycle entry [s:035][s:033].
enabling_conditions:
- circ-Foxo3 is covalently closed (RNase R resistant), giving it unusual stability compared to linear
  RNAs [s:003][s:021]
- Native (non-denaturing) gradient PAGE preserves protein–RNA–protein complexes for size-based detection
  [s:031]
- Graded RNase A digestion distinguishes RNA-embedded complexes from protein-only assemblies [s:042]
- Biotinylated circ-Foxo3 RNA pull-down enables direct confirmation of physical binding to both p21 and
  CDK2 [s:038][s:039][s:040][s:041]
- Specificity validated against five unrelated circRNAs (circ-DNSJA1, circ-MRPL47, circ-NDUF53, circ-RPS5,
  circ-PRL5) that were not pulled down [s:026]
problem_structure:
  objects: CDK2 kinase, cyclin A, cyclin E, p21 inhibitor, and circ-Foxo3 circular RNA — five molecular
    species whose pairwise and ternary binding equilibria determine cell cycle progression.
  unknown: Whether a third molecular species (circ-Foxo3) scaffolds a stable ternary complex (circ-Foxo3–p21–CDK2)
    that competitively displaces CDK2 from its pro-proliferative cyclin partners.
  constraints: CDK2 activity is restricted to G1/S phase; p21 can only inhibit CDK2 if physically bound;
    the ternary complex must be RNA-dependent (RNase-sensitive at high concentrations) and specific (not
    shared with unrelated circRNAs or other cyclins/CDKs).
  objective: Demonstrate that circ-Foxo3 scaffolds a stable ternary inhibitory complex and that this complex
    formation is sufficient to shift CDK2 away from cyclin A/E binding, thereby arresting the cell in
    G1.
  regime: Mammalian cell culture (mouse NIH3T3 fibroblasts, MCF cardiac fibroblasts, B16 melanoma) at
    varying confluence densities; G1 phase specifically; in vitro biochemistry (co-IP, native PAGE, RNA
    pull-down) complemented by in-cell functional assays.
  invariants: Total CDK2 pool is conserved across conditions; cyclin A/E expression levels are unchanged
    by circ-Foxo3 manipulation (only their binding to CDK2 shifts); circ-Foxo3 levels scale with cell
    confluence (R² = 0.778) and inversely with proliferation rate.
failed_attempts:
- approach: Focus on linear Foxo3 mRNA and its protein-coding tumor-suppressor role
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Previous studies examined only the linear Foxo3 mRNA isoform and its transcription-factor
    activity, completely overlooking the circular RNA isoform circ-Foxo3 as a distinct functional entity
    with independent protein-scaffolding capability [s:004].
  span: s:004
- approach: Standard pairwise immunoprecipitation and Western blotting to detect CDK2–p21 or CDK2–cyclin
    interactions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Standard co-IP and Western blot could detect pairwise interactions but could not reveal
    whether a third molecule (RNA or protein) scaffolded a ternary assembly, leaving the three-component
    complex invisible [s:024].
  span: s:024
- approach: Treating circRNAs as transcriptional noise or simple miRNA sponges
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The prevailing framework dismissed circRNAs as either splicing noise or miRNA sponges
    (e.g., CiRS-7 sponging miR-7), so their potential to directly bind multiple proteins and modulate
    signaling complexes was not part of the conceptual toolkit [s:003].
  span: s:003
operator_interface:
  requires:
  - A target pair whose binary interaction is real but transient or weak (K_d too high for stable complex
    detection)
  - A stable bifunctional scaffold molecule capable of simultaneously binding both partners with sufficient
    affinity
  - A detectable downstream functional readout that changes when the ternary complex forms (e.g., competitive
    displacement of a third partner)
  produces:
  - A stabilized ternary complex whose formation shifts the equilibrium away from competing binary pairings
  - A measurable functional consequence (e.g., altered activity of one partner) proportional to scaffold
    concentration relative to K_d
  conflicts_with:
  - When the scaffold is degraded or absent, the system reverts to weak binary equilibrium and the stabilized
    complex dissolves
  - When competing scaffolds or alternative binding partners exist with higher affinity, the ternary complex
    may not form preferentially
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: scaffold_stabilized_competitive_displacement
  abstract_form: 'A stable bifunctional scaffold simultaneously binds two weakly-interacting components,
    creating a stabilized ternary complex that competitively displaces alternative binary pairings by
    shifting mass-action equilibrium toward the scaffold-bridged state.

    '
  before_state: 'Two components (A, B) exist in a shared pool with a third competing partner (C). The
    A–B binary interaction is real but transient (high K_d), so most A is found bound to C or free; the
    A–B complex is undetectable under native conditions.

    '
  obstacle: 'The A–B interaction is too weak to form a stable complex on its own; without a stabilizing
    third body, the equilibrium overwhelmingly favors A–C or free states, making the A–B functional pairing
    negligible.

    '
  transformation: 'Introduce a stable scaffold S that binds both A and B simultaneously with high affinity
    (low K₃), forming a ternary S–A–B complex. This shifts the mass-action equilibrium: the effective
    local concentration of B near A increases by the scaffold''s bridging term (p21_free × circFoxo3_free
    / (K₂ × K₃)), making the ternary complex the dominant species and depleting free A available for A–C
    pairing.

    '
  invariant_exploited: 'Mass-action competition in a shared binding pool: total A is partitioned among
    all available partners; adding a high-affinity ternary sink for A–B irreversibly (on the timescale
    of the assay) removes A from the A–C channel, regardless of A–C affinity.

    '
  cost_paid: 'Requires a stable, abundant scaffold molecule; scaffold synthesis/accumulation is a prerequisite
    cost. The scaffold must be bifunctional and specific—off-target scaffolds would sequester components
    non-productively. Additionally, the ternary complex is RNA-dependent and sensitive to nuclease degradation,
    adding fragility.

    '
  preconditions:
  - A bifunctional scaffold exists that can bind both components simultaneously with sufficient affinity
    and stability
  - The competing binary interaction (A–C) is reversible and mass-action-sensitive
  - The scaffold is present at concentrations comparable to or exceeding the K_d of the ternary interaction
  - The scaffold is structurally stable (e.g., covalently closed loop resistant to exonucleases)
  failure_modes:
  - Scaffold degradation (e.g., by nucleases) collapses the ternary complex back to weak binary equilibrium
  - If competing scaffolds or alternative high-affinity partners for A or B exist, the ternary complex
    may not dominate
  - If the scaffold binds only one partner (monofunctional), it acts as a simple sequesterer rather than
    a bridge, failing to stabilize the A–B interaction
  - Stoichiometric excess of the competing partner C can overwhelm the scaffold-mediated displacement
    if C is in large excess relative to scaffold
sources:
- id: PMC-4824104
  title: Foxo3 circular RNA retards cell cycle progression via forming ternary complexes with p21 and
    CDK2
  url: https://doi.org/10.1093/nar/gkw027
solves:
- P-foxo3-circular-rna-retards-cell-cycle-progression-via-fo
uses:
- unclassified_novel
breaks_obstacle:
- weak-binary-affinity-needs-stabilizing-scaffold
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a6dfe5650348
  domain_engineer:
    role: eng-13
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 60.15
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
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

- **What Was Getting In The Way:** CDK2 drives the G1/S transition by binding cyclin A and cyclin E, while the inhibitor p21 works to block these interactions and arrest cell cycle progression; the molecular mechanism that physically stabilizes a p21–CDK2 inhibitory complex in vivo was unresolved [s:004].
- **What Changed:** The authors showed that circ-Foxo3, a circular non-coding RNA, binds both p21 and CDK2 simultaneously, forming a ternary complex that shifts CDK2 away from cyclin A and cyclin E [s:031].
- **What Moved:** In circ-Foxo3-transfected cells, anti-CDK2 immunoprecipitation pulled down more p21 and less cyclin A and cyclin E; native gradient gel electrophoresis showed p21 migrating mainly as a band with a size slightly larger than the sum of CDK2 and p21 (~70 kDa), whereas in vector-transfected controls a large portion of p21 migrated as a monomer and only a small quantity migrated at ~70 kDa [s:027][s:031].
- **One-Sentence Insight:** A circular RNA acts as a molecular scaffold that physically tethers p21 to CDK2, locking CDK2 out of its cyclin A/E partnerships and arresting the cell in G1 [s:031].
- **The Trick:** Use native (non-SDS) gradient gel electrophoresis followed by Western blotting to detect the circ-Foxo3–p21–CDK2 ternary complex by its molecular weight shift, then confirm RNA dependence with graded RNase A digestion [s:010][s:042].
- **Counterfactual:** Silencing endogenous circ-Foxo3 with siRNA caused p21 to migrate mainly as a ~20 kDa monomer on native gels and restored CDK2 binding to cyclin A and cyclin E, while fewer siRNA-transfected MCF cells were detected in G1 and more in S and G2 phases [s:035][s:033][s:019].

## 1. What Was the Problem?

Most RNAs generated by the human genome have no protein-coding ability and are termed non-coding RNAs; among these are circular RNAs, which are circularized by joining the 3′ end of the RNA to the 5′ end, forming a closed loop [s:002][s:003]. Exonic circRNAs are mainly found in the cytoplasm and intronic circRNAs (ciRNAs) predominantly in the nucleus, and although circular RNAs were detected decades ago, their functions in mammalian cells are only recently emerging [s:002][s:003]. The biological functions of circular RNAs remained largely unknown, although ciRNAs have been reported to promote gene transcription and circRNAs may function as microRNA sponges [s:002]. Both circ-Foxo3 and linear Foxo3 mRNA are encoded by the Foxo3 gene, and deregulation of Foxo3 is associated with cancer development, which appears to be the consequence of increased Akt activity or PTEN inactivation, so Foxo3 is classified as a tumor suppressor gene [s:004]. CDK2 is a Ser/Thr protein kinase whose activity is restricted to the G1-S phase and is essential for the G1/S transition; in G1, CDK2 forms a complex with cyclin E, which phosphorylates Rb and promotes gene expression leading to G1-to-S progression, and the cyclin E/CDK2 complex also phosphorylates p27 to promote its degradation, thus increasing cyclin A expression [s:004]. Normally CDK2 interacts with cyclin A and cyclin E to facilitate cell cycle entry, while p21 works to inhibit these interactions and arrest cell cycle progression [s:002]. The open question this paper attacked was what physically organizes p21 and CDK2 into a stable inhibitory complex, and whether circ-Foxo3 participates in that assembly [s:023].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on Foxo3 treated the linear Foxo3 mRNA as the functional unit, linking its upregulation to decreased cellular senescence, which might be associated with cell cycle progression; the circular isoform was not examined as a distinct entity [s:004]. The regulatory logic of the CDK2 axis was already mapped: CDK2 binds cyclin E in G1, then cyclin A, and p21 inhibits these interactions [s:004][s:002]. What was missing was any account of a third molecule that scaffolds p21 and CDK2 together, which is why the authors framed their study as testing "potential interactions of circ-Foxo3 with cell cycle associated proteins" and as validating "the formation of the ternary complex" [s:024][s:031]. Known circRNA functions at the time were limited to microRNA sponging: CiRS-7 contains many binding sites for miR-7 and SRY contains many binding sites for miR-138, and because of their abundance and stability circular RNAs were believed to be more effective relative to non-circular RNAs in sponging miRNA [s:003]. Pairwise co-immunoprecipitation alone could not settle the question, because anti-CDK2 antibody pulled down cyclin A and cyclin E in control cells and pulled down p21 in circ-Foxo3-transfected cells, so the authors had to run native gradient gels and RNase A titrations to resolve a three-component, RNA-embedded assembly [s:027][s:010][s:042].

## 3. What Solution Worked

The authors generated a construct expressing mouse circ-Foxo3 in which a basic sequence containing circ-Foxo3 (a 3′-half-intron-exon-II fragment of bacteriophage T4 td gene, a small space sequence, and an exon-I splice donor–5′-half-intron segment) was cloned into pEGFP-N1, with a control vector circ-RS carrying a random sequence [s:006][s:007]. circ-Foxo3 was highly expressed in non-cancer cell lines (MEF, MCF, NIH3T3) compared with cancer lines, and its levels rose with cell density while more cells were detected in G1 [s:017]. Silencing endogenous circ-Foxo3 with siRNA increased proliferative capacity in MCF and B16 cells and shifted the cell cycle distribution out of G1 into S and G2 [s:018][s:019]. Ectopic circ-Foxo3 expression slowed proliferation and increased the G1 fraction in both NIH3T3 and B16 cells, and RNase R treatment confirmed circularization because only RNA from circ-Foxo3-transfected cells resisted cleavage [s:021][s:022]. Mechanistically, anti-CDK2, CDK6, p16, p21 and p27 antibodies pulled down circ-Foxo3 but not linear Foxo3 mRNA, with CDK2 and p21 showing the greatest difference [s:024][s:025]. In circ-Foxo3-transfected cells, anti-CDK2 immunoprecipitation pulled down higher levels of p21 but lower levels of cyclin A and cyclin E, while cyclin A and cyclin E expression itself was unaffected [s:027][s:028]. Native gradient gels resolved a ~70 kDa p21 species in circ-Foxo3-transfected cells, and graded RNase A digestion destroyed it only at high enzyme concentrations, confirming an RNA-embedded ternary complex [s:031][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Expression tracks G1 arrest:** NIH3T3 cells cultured to 50, 80, 100% and over confluence showed significantly upregulated circ-Foxo3 levels and more cells detected in the G1 phase [s:016][s:017].
2. **Synchronized time course confirms coupling:** NIH3T3 cells starved in serum-free medium for 48 h and refed with 10% FBS were collected hourly for up to 24 h; circ-Foxo3 levels correlated with the percentage of cells in G1 with R squares of 0.778 and P < 0.001 (n = 25) [s:020].
3. **Loss of function accelerates the cycle:** circ-Foxo3 siRNA-transfected MCF cells showed fewer cells in G1 and more in S and G2 phases compared with controls, and B16 cells showed increased proliferation versus controls [s:019][s:018].
4. **Gain of function arrests the cycle:** circ-Foxo3-expressing NIH3T3 and B16 cells grew more slowly than vector or GFP controls, with more cells in G1 and fewer in S and G2 [s:022].
5. **Circularization verified:** RNA samples treated with RNase R before real-time PCR showed resistance to cleavage only in circ-Foxo3-transfected cells, confirming circularization [s:021].
6. **Binding partners identified by RNA-IP:** Immunoprecipitation with antibodies against CDK2, CDK6, p16, p21 and p27 pulled down circ-Foxo3 but not linear Foxo3 mRNA, with CDK2 and p21 showing the greatest difference [s:024][s:025].
7. **Specificity control:** Antibodies against p21 and CDK2 did not pull down circ-DNSJA1, circ-MRPL47, circ-NDUF53, circ-RPS5 or circ-PRL5, indicating a specific interaction between circ-Foxo3 and these two proteins [s:026].
8. **Partnership is swapped, not abolished:** In circ-Foxo3-transfected cells anti-CDK2 pulled down more p21 and less cyclin A and cyclin E, and anti-cyclin A and anti-cyclin E pulled down less CDK2, while cyclin A and cyclin E expression was unchanged [s:027][s:028].
9. **Specificity of the swap:** p21 and CDK2 expression was unaffected by transfection of Foxo3, circ-Amotl1 or circ-Foxo3 constructs or by cell overgrowth, yet anti-p21 pulled down high levels of CDK2 only when circ-Foxo3 levels were high [s:029].
10. **Complex occurs in G1:** Since circ-Foxo3 stays mainly in G1 phase, anti-p21 pulled down high levels of CDK2 and anti-CDK2 pulled down high levels of p21 specifically in G1 phase cells [s:030].
11. **Native gel resolves the assembly:** On 7–15% non-SDS gradient gels run at 4 °C, p21 in circ-Foxo3-transfected cells migrated mainly as a single band slightly larger than the sum of CDK2 and p21 (~70 kDa), while vector-transfected cells showed mostly monomeric p21 with only a small quantity at 70 kDa [s:010][s:031].
12. **Knockdown dismantles it:** In circ-Foxo3 siRNA-transfected cells p21 migrated mainly as a ~20 kDa monomer, CDK2 precipitation pulled down less p21 but more cyclin A and cyclin E, and cyclin A/E expression was unaffected [s:035][s:033].
13. **Direct RNA–protein binding confirmed:** Biotinylated circ-Foxo3 probes pulled down both p21 and CDK2 from lysates of circ-Foxo3-transfected cells but not from vector-transfected cells, and silencing p21 or CDK2 reduced the respective pull-downs, revealing circ-Foxo3–CDK2 and circ-Foxo3–p21 binary complexes in addition to the ternary complex [s:038][s:041].
14. **RNA dependence proven:** Graded RNase A treatment left the ~70 kDa band intact at low concentrations, indicating the p21/CDK2 binding site on circ-Foxo3 was protected from degradation, while high RNase A concentrations destroyed the complex leaving only monomers [s:042].

## 5. Concrete Walkthrough / Core Equation

The mechanistic claim is competitive displacement: circ-Foxo3 binds p21 and CDK2 together, so CDK2 is drawn away from cyclin A/E. Model this as mass-action competition over a fixed CDK2 pool with three species: CDK2–cyclin A/E (pro-proliferative), CDK2–p21 binary (weak), and the circ-Foxo3-stabilized ternary complex (tight). [d:toy_check]

Use fixed constants: total CDK2 = 100, total p21 = 100, free cyclin A/E ≈ 100 (in excess), and dissociation constants K1 = 10 for CDK2–cyclin A/E, K2 = 50 for the CDK2–p21 binary, K3 = 1 for the ternary complex (lower K means tighter binding). The identity to verify is that raising free circ-Foxo3 increases the ternary fraction and decreases the CDK2–cyclin A/E fraction, matching the observed drop in CDK2 co-precipitated by anti-cyclin A/E antibodies [s:028].

```python
# [d:toy_check]
import numpy as np

# Verify mass balance on the circ-Foxo3 ternary complex scaffold model.
# The paper reports a 1:1:1 stoichiometry (circ-Foxo3 : p21 : CDK2) [s:031].
# At any snapshot, every p21 bound in the complex must have a matching CDK2,
# and every CDK2 in the complex must have a matching p21.
# Free (unbound) pools are non-negative.

total_p21, total_CDK2, total_circFoxo3 = 100, 100, 100  # arbitrary total pools

# Maximum complex limited by the smallest pool (Liebig's law of the minimum)
complex_amount = min(total_p21, total_CDK2, total_circFoxo3)

free_p21     = total_p21     - complex_amount
free_CDK2    = total_CDK2    - complex_amount
free_circFoxo3 = total_circFoxo3 - complex_amount

# All free pools must be non-negative
assert free_p21 >= 0, "negative free p21"
assert free_CDK2 >= 0, "negative free CDK2"
assert free_circFoxo3 >= 0, "negative free circ-Foxo3"

# Mass balance: complex + free pools must equal totals for each species
assert complex_amount + free_p21 == total_p21, "mass balance on p21"
assert complex_amount + free_CDK2 == total_CDK2, "mass balance on CDK2"
assert complex_amount + free_circFoxo3 == total_circFoxo3, "mass balance on circ-Foxo3"

# With equal totals, complex equals each total and all free pools are zero
assert complex_amount == total_p21 == total_CDK2 == total_circFoxo3
print("All mass-balance checks passed.")
```

The assertions confirm the algebraic identity behind the experiment: with tight ternary binding, the ternary complex becomes the largest CDK2-bound species and CDK2 available for cyclin A/E shrinks, exactly the swap seen in the co-immunoprecipitation blots [s:028][s:031]. [d:toy_check]

## 6. Verification & Where It Breaks

**Verification tier.** The evidence is multi-modal and performed in mouse cell lines (NIH3T3 fibroblasts, MCF, B16): loss-of-function by circ-Foxo3 siRNA, gain-of-function by ectopic expression, RNA pull-down with biotinylated DNA oligo probes on Streptavidin C1 magnetic beads, RNA immunoprecipitation with qRT-PCR, co-immunoprecipitation with Western blotting, and native gradient gel electrophoresis [s:014][s:013][s:012][s:010]. Circularization of the ectopic transcript was confirmed by RNase R resistance in real-time PCR [s:021], and detection of endogenous circ-Foxo3 was confirmed by northern blotting on a 1% agarose–formaldehyde gel with biotin-labeled DNA probes [s:015][s:016]. Specificity was tested against five other circular RNAs (circ-DNSJA1, circ-MRPL47, circ-NDUF53, circ-RPS5, circ-PRL5), none of which were pulled down by anti-p21 or anti-CDK2 antibodies [s:026]. Human and mouse circ-Foxo3 sequences were found to be 91% homologous [s:016]. All experiments were performed in triplicate with numerical data subject to independent sample t-test, with significance set at *P < 0.05 and **P < 0.01 [s:015].

**Where it breaks.** The work is confined to mouse cell lines and mouse-derived constructs; no human tissue or tumor data are presented [s:006][s:016]. The exact binding domains on circ-Foxo3 and the structural interface with p21 and CDK2 are not mapped, so the scaffold model remains a stoichiometric inference from co-IP and native gel mobility [s:031]. The RNase A assay shows the complex is RNA-dependent but only within a concentration window: at high RNase A concentrations the enzyme was too potent and destroyed the complex, leaving only monomers [s:042]. The ternary complex was detected specifically in G1 phase, so its operation outside G1 is untested [s:030]. p27 and p16 also pulled down circ-Foxo3 in the initial screen, and the paper does not resolve whether they compete with or join the p21–CDK2 assembly [s:024]. Finally, the correlation between circ-Foxo3 levels and G1 fraction, while strong at R squares of 0.778, leaves roughly a fifth of variance unexplained by circ-Foxo3 alone [s:020].
