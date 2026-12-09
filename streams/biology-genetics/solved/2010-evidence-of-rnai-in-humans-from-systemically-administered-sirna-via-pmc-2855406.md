---
schema_version: '2.1'
id: PMC-2855406
kind: solved_problem
title: Evidence of RNAi in humans from systemically administered siRNA via targeted
  nanoparticles
year: 2010
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 92bd71a94a56ad8898704adda538b6815d55bcda5eb04785498bb09602c30b41
one_sentence_insight: Targeted cyclodextrin nanoparticles carrying siRNA against RRM2
  delivered systemically to melanoma patients, with direct proof of RNAi engagement
  via mRNA cleavage product detection in tumor biopsies.
the_trick: A cyclodextrin-based polymer nanoparticle (~70 nm) decorated with human
  transferrin on its surface selectively delivers siRNA into cancer cells overexpressing
  transferrin receptors, protecting the siRNA in circulation and enabling intracellular
  release. A modified 5'-RLM-RACE PCR technique then detects the exact mRNA cleavage
  fragment predicted by the RNAi mechanism, providing direct mechanistic proof—not
  mere correlation—that the delivered siRNA engaged the RNA-induced silencing complex
  in human tissue.
counterfactual: Without the targeted nanoparticle, naked siRNA cannot cross cell membranes
  or survive systemic circulation, making intracellular delivery to solid tumors impossible
  in a clinically compatible manner. Without the 5'-RLM-RACE cleavage product assay,
  one could only observe mRNA reduction as a correlation, never proving that the RNAi
  catalytic mechanism itself was engaged.
enabling_conditions:
- Transferrin receptor upregulation on malignant melanoma cells provides a selective
  targeting handle for the hTf-decorated nanoparticles.
- Cyclodextrin-based polymer chemistry allows multivalent surface display of targeting
  ligands and PEG for colloidal stability.
- RRM2 is a single-copy essential gene whose knockdown is detectable at both mRNA
  and protein levels in tumor biopsies.
- The RNAi cleavage site is predictable from the siRNA antisense strand sequence,
  enabling a specific PCR primer design for 5'-RLM-RACE detection.
- Paired pre-treatment and post-treatment biopsies from the same patient allow within-subject
  normalization against archived baseline tissue.
problem_structure:
  objects: Double-stranded siRNA molecules (~21 bp), cyclodextrin-based polymer nanoparticles
    (~70 nm) with surface-displayed human transferrin and PEG, target mRNA (RRM2),
    housekeeping reference mRNA (TBP), and the RNA-induced silencing complex (RISC)
    in human tumor tissue.
  unknown: Whether systemically administered siRNA, delivered via targeted nanoparticles,
    reaches the cytoplasm of human tumor cells and engages the RNAi cleavage mechanism
    to produce the predicted mRNA fragment—and by how much the target mRNA and protein
    are reduced.
  constraints: siRNA is large and highly charged, cannot cross cell membranes unaided,
    and is degraded by nucleases in serum. Nanoparticles must accumulate in tumor
    tissue at sufficient concentration, release functional siRNA intracellularly,
    and avoid triggering an interferon response. Biopsy samples are extremely limited
    in quantity and availability due to regulatory and ethical constraints.
  objective: Demonstrate mechanistic proof of RNAi engagement in a human patient from
    systemically delivered siRNA, confirmed by detecting the specific predicted mRNA
    cleavage product, alongside dose-dependent mRNA and protein knockdown of RRM2.
  regime: First-in-human Phase I dose-escalation setting (18–30 mg-siRNA/m²) in patients
    with refractory solid tumors; limited to three patients with available paired
    biopsies; no prior human systemic RNAi mechanistic data existed.
  invariants: The predicted mRNA cleavage site is fixed at 10 base pairs from the
    5' end of the siRNA antisense strand, determined by RISC catalytic geometry. TBP
    expression remains stable across pre- and post-treatment samples, serving as an
    invariant normalization reference. The siRNA sequence (siR2B+5) and its target
    site on RRM2 mRNA do not change across doses or patients.
failed_attempts:
- approach: Naked siRNA administered systemically to mammals
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Naked siRNA is a large, highly charged molecule that cannot cross
    cell membranes on its own, and the administration methods used (e.g., direct intraocular
    injection) were incompatible with systemic clinical application, so no observable
    RNAi mechanism of action could be demonstrated in solid tumor tissue.
  span: s:003
- approach: Direct intraocular siRNA injection in human clinical trials (2004 onward)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: While human clinical trials with synthetic siRNAs began in 2004,
    they used direct intraocular injections for blinding choroidal neovascularization,
    which cannot demonstrate whether systemic delivery to distant solid tumors could
    engage RNAi—the key unknown for broad therapeutic applicability.
  span: s:003
- approach: siRNA delivery vehicles validated only in animal models
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Animal studies with various delivery vehicles showed gene silencing
    but could not confirm whether the RNAi mechanism of action actually occurred in
    humans from administered siRNA, because species differences in delivery, biodistribution,
    and immune response confound direct translation of the mechanistic proof.
  span: s:003
operator_interface:
  requires:
  - A target cell population overexpressing a specific surface receptor relative to
    healthy tissue
  - A molecular cargo that is membrane-impermeable and requires intracellular access
    to act
  - A mechanism-specific cleavage or reaction product whose detection proves pathway
    engagement (not mere correlation)
  - A stable reference signal enabling normalization of target readout across samples
  produces:
  - Selective intracellular accumulation of functional cargo in receptor-overexpressing
    cells with dose-dependent targeting
  - Direct mechanistic proof of pathway engagement via detection of the predicted
    molecular cleavage product
  - Quantitative target knockdown measured as normalized ratio relative to pre-treatment
    baseline
  conflicts_with:
  - Target receptor not differentially expressed on the intended cell population (no
    selective accumulation)
  - Cargo degradation in circulation overwhelms receptor-mediated uptake kinetics
  - Target molecule expression restricted to a narrow cell-cycle window, confounding
    bulk tissue readout
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A receptor-ligand-decorated protective carrier delivers a membrane-impermeable
    functional cargo selectively to cells overexpressing a specific surface receptor,
    and a mechanism-specific cleavage product is detected to prove causal pathway
    engagement rather than mere abundance reduction.

    '
  before_state: 'A functional molecular cargo exists that can act inside cells but
    cannot cross lipid bilayers; target cells overexpress a surface receptor absent
    or low on non-target cells; no delivery vehicle exists to bridge the membrane
    barrier systemically.

    '
  obstacle: 'The cargo is large and charged, preventing passive membrane crossing;
    systemic administration without a carrier leads to rapid clearance and non-specific
    distribution; animal-model efficacy does not confirm that the intended molecular
    pathway is actually engaged in the target organism.

    '
  transformation: 'Encapsulate the cargo in a biocompatible nanoparticle whose exterior
    displays a ligand with high affinity for the overexpressed receptor; administer
    systemically; the ligand-receptor binding mediates selective cellular uptake;
    intracellular release engages the cargo''s native molecular mechanism; detect
    the predicted sequence-specific cleavage product to confirm mechanism activation.

    '
  invariant_exploited: 'Differential receptor expression on target vs. non-target
    cells provides a selective binding channel; the molecular mechanism produces a
    unique, position-specific cleavage product that serves as an invariant fingerprint
    of pathway engagement, distinguishing true mechanism activation from non-specific
    abundance reduction.

    '
  cost_paid: 'Multi-component nanoparticle synthesis complexity; dose-dependent nanoparticle
    accumulation is finite and may saturate receptor availability; clinical trial
    limited to small sample size due to regulatory constraints on biopsy collection;
    cleavage-product detection is qualitative (band presence/absence) not quantitative;
    variable patient-to-patient delivery efficiency.

    '
  preconditions:
  - Target cell population must overexpress the cognate surface receptor at significantly
    higher levels than healthy tissue
  - Cargo must remain functional (structurally intact) during systemic circulation
    within the carrier
  - The molecular mechanism must produce a unique, predictable cleavage or reaction
    product detectable by a specific assay
  - A stable reference signal must exist for normalization of target measurements
    across pre- and post-treatment samples
  failure_modes:
  - Receptor expression is not differential, leading to non-selective distribution
    and loss of targeting specificity
  - Cargo is degraded or released prematurely in circulation before reaching target
    cells
  - Cleavage product is below detection threshold in some patients, yielding false-negative
    mechanistic proof
  - Target molecule expression is cell-cycle-restricted, causing bulk tissue measurements
    to underestimate or confound knockdown magnitude
  - Pre-treatment baseline samples are collected too far in advance, confounding treatment-attributable
    change with natural variation
sources:
- id: PMC-2855406
  title: Evidence of RNAi in humans from systemically administered siRNA via targeted
    nanoparticles
  url: https://doi.org/10.1038/nature08956
solves:
- P-evidence-of-rnai-in-humans-from-systemically-administere
uses:
- rna-programmable-target-recognition
- receptor-mediated-selective-delivery
breaks_obstacle:
- membrane-impermeability-of-charged-therapeutic-cargo
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b91a2b159ea2
  domain_engineer:
    role: eng-13
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 67.62
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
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
experimental_model: human_clinical
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** This paper provides the first mechanistic evidence that RNA interference (RNAi) can be engaged in a human patient from a systemically administered siRNA delivered via targeted nanoparticles, demonstrated by detecting siRNA-induced mRNA cleavage products in tumor biopsies of metastatic melanoma patients [s:010].
- **The Trick:** The key trick is a cyclodextrin-based polymer nanoparticle decorated with human transferrin (hTf) to target transferrin receptors (TfR) upregulated on cancer cells, carrying siRNA against RRM2 (ribonucleotide reductase M2 subunit), combined with a modified 5'-RLM-RACE PCR technique that directly detects the specific mRNA cleavage product predicted by the RNAi mechanism [s:004][s:009].
- **Counterfactual:** Without the targeted nanoparticle delivery system, naked siRNA administered systemically could not achieve intracellular delivery to specific tissues in a clinically compatible manner, and without the 5'-RLM-RACE cleavage product detection, there would be no direct mechanistic proof that the delivered siRNA engaged the RNAi machinery rather than merely correlating with mRNA reduction [s:003][s:009].

## 1. What Was the Problem?

The central problem was delivering functional siRNA systemically to specific tissues and organs in humans to engage the RNAi pathway therapeutically [s:002]. While siRNAs (~21 base pair double-stranded RNAs) had been shown to elicit RNAi in mammalian cells without producing an interferon response, the major challenge was intracellular delivery to target tissues [s:002][s:003]. Prior to this work, no direct evidence existed that systemically administered siRNA could engage the RNAi mechanism of action in a human patient [s:010]. The first demonstrations of siRNA-mediated gene silencing in mammals through systemic administration used naked siRNA and methods of administration not compatible with clinical application [s:003]. Human clinical trials with synthetic siRNAs had begun in 2004 but utilized direct intraocular injections for patients with blinding choroidal neovascularization, not systemic delivery [s:003]. This work aimed to provide the first-in-human Phase I clinical trial evidence of inducing an RNAi mechanism of action from systemically delivered siRNA in patients with solid cancers [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The real bottleneck was the intracellular delivery problem: siRNAs are large, charged molecules that cannot cross cell membranes on their own, and naked siRNA administration methods were incompatible with clinical application [s:003]. While several delivery vehicles had been combined with siRNAs to improve delivery in animal models, animal studies alone could not confirm whether an RNAi mechanism of action actually occurred in humans from administered siRNA [s:003]. The first direct evidence for siRNA mechanism of action in animals had been provided by Soutschek et al. using a modified 5'-RACE PCR technique that identified the specific mRNA cleavage product, but this had never been demonstrated in a human patient receiving systemic siRNA [s:003]. Without a delivery system that could protect siRNA in circulation, target specific cancer cells overexpressing transferrin receptors, and release functional siRNA intracellularly to engage the RNA-induced silencing complex, the entire therapeutic premise of systemic RNAi in humans remained unproven [s:004][s:006].

## 3. What Solution Worked

The solution was CALAA-01, a targeted nanoparticle delivery system consisting of four components: (i) a linear, cyclodextrin-based polymer (CDP) core, (ii) human transferrin protein (hTf) targeting ligand displayed on the exterior to engage Tf receptors on cancer cells, (iii) polyethylene glycol (PEG) for nanoparticle stability in biological fluids, and (iv) siRNA designed to reduce expression of RRM2 (sequence denoted siR2B+5) [s:004]. The nanoparticles (~70 nm diameter) were administered via 30-minute i.v. infusion on days 1, 3, 8, and 10 of a 21-day cycle to patients with solid cancers refractory to standard-of-care therapies [s:004]. The hTf targeting ligand directs nanoparticles into tumor cells overexpressing hTfR, which is up-regulated in malignant cells [s:006]. Detection of nanoparticles in tumor tissue was achieved using 5 nm gold particles capped with thiolated PEG containing adamantane (AD-PEG-Au) that bind multivalently to cyclodextrins on the nanoparticle surface [s:006]. The 5'-RLM-RACE PCR technique was then used to detect the specific mRNA cleavage product, providing direct mechanistic evidence that the delivered siRNA engaged the RNAi machinery in human tumors [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Nanoparticle design and targeting:** CALAA-01 nanoparticles (~70 nm) use cyclodextrin-based polymer cores with surface-displayed human transferrin ligands that bind to Tf receptors upregulated on malignant melanoma cells, enabling selective accumulation in tumors [s:004][s:006].

2. **Systemic administration:** Patients received doses of 18, 24, and 30 mg-siRNA/m² via 30-minute i.v. infusion on days 1, 3, 8, and 10 of a 21-day cycle, with biopsies collected post-treatment and compared to archived pre-treatment tissue [s:004][s:005].

3. **Nanoparticle detection in tumors:** Tumor sections were stained with AD-PEG-Au gold nanoparticles that bind to cyclodextrins on the CALAA-01 surface, and confocal microscopy confirmed intracellular localization of nanoparticles in amounts correlating with dose levels—a first for systemically delivered nanoparticles [s:006][s:010][s:021].

4. **mRNA knockdown measurement:** Quantitative real-time PCR (qRT-PCR) of RRM2 mRNA normalized to TBP showed reduction in post-treatment samples, with C2pre vs. C2post samples (collected 10 days apart) providing direct evidence for RRM2 mRNA reduction via treatment [s:007][s:017].

5. **Protein knockdown confirmation:** IHC showed a 5-fold mean reduction in RRM2 protein scoring in C1post vs. C1pre samples, while TfR levels were somewhat elevated (1.2-fold increase), and Western blotting of C2pre/C2post samples confirmed RRM2 protein reduction [s:008][s:022].

6. **Mechanistic proof via 5'-RLM-RACE:** The modified 5'-RLM-RACE PCR technique detected an RRM2 mRNA fragment whose 5' end matches the predicted cleavage site (10 base pairs from the 5' end of the antisense strand) in C2pre and C2post samples, confirming that delivered siRNA engaged the RNAi machinery to induce the desired mRNA cleavage [s:009][s:012][s:024].

## 5. Concrete Walkthrough / Core Equation

The core quantitative relationship demonstrated in this paper is the normalization of target gene (RRM2) mRNA levels to a housekeeping reference gene (TBP) to measure knockdown as a percentage of pre-treatment baseline [s:017][d:toy_check].

Consider a toy scenario: if pre-treatment RRM2/TBP ratio is 1.0 (normalized baseline) and post-treatment RRM2/TBP ratio drops to 0.3, the knockdown is 70%. We can verify this algebraic identity with a simple numpy check [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

# Toy qRT-PCR normalization: RRM2/TBP ratio as % of pre-treatment
# Pre-treatment raw values
rrm2_pre = 100.0  # arbitrary units
tbp_pre = 50.0
ratio_pre = rrm2_pre / tbp_pre  # = 2.0

# Post-treatment raw values (simulating knockdown)
rrm2_post = 30.0
tbp_post = 50.0  # TBP stable as housekeeping gene
ratio_post = rrm2_post / tbp_post  # = 0.6

# Knockdown as percentage of pre-treatment normalized level
knockdown_pct = (ratio_post / ratio_pre) * 100.0  # = 30%

# Verify the algebraic identity: knockdown_pct = (rrm2_post/tbp_post) / (rrm2_pre/tbp_pre) * 100
assert np.isclose(knockdown_pct, 30.0), f"Expected 30%, got {knockdown_pct}%"
assert np.isclose(ratio_pre, 2.0), f"Expected ratio 2.0, got {ratio_pre}"
assert np.isclose(ratio_post, 0.6), f"Expected ratio 0.6, got {ratio_post}"

# Verify that if TBP changes, normalization corrects for it
tbp_post_alt = 40.0  # TBP slightly lower
ratio_post_alt = rrm2_post / tbp_post_alt  # = 0.75
knockdown_pct_alt = (ratio_post_alt / ratio_pre) * 100.0  # = 37.5%
assert np.isclose(knockdown_pct_alt, 37.5), f"Expected 37.5%, got {knockdown_pct_alt}%"
```

This demonstrates the normalization formula used in the paper: RRM2 levels are normalized to TBP levels within the same sample, and results are presented as percentage of the pre-dosing RRM2/TBP mRNA levels for each patient [s:017][s:022][d:toy_check].

## 6. Verification & Where It Breaks

**Verification strength:** The paper provides multiple orthogonal lines of evidence: (1) dose-dependent nanoparticle accumulation in tumors confirmed by confocal microscopy with AD-PEG-Au staining [s:006][s:021], (2) RRM2 mRNA reduction by blinded qRT-PCR [s:007][s:017], (3) RRM2 protein reduction by blinded IHC (5-fold mean reduction) and Western blotting [s:008][s:022], and most critically (4) direct detection of the siRNA-induced mRNA cleavage product by 5'-RLM-RACE in patient C2 samples, with sequence chromatographs confirming the cleavage site matches the predicted position 10 base pairs from the 5' end of the antisense strand [s:009][s:024].

**Limitations and where it breaks:** Samples Apre and Bpre were collected many months before treatment initiation, so the fraction of overall mRNA reduction attributable to nanoparticle treatment cannot be directly ascertained for patients A and B [s:007]. PCR could not be performed on C1 samples due to limited sample amount [s:005]. The 5'-RLM-RACE cleavage product was detected in C2pre and C2post but not from Bpost or Apost, suggesting variable efficiency across patients [s:009]. RACE does not provide a quantitative measure of fragment amounts, so band intensities cannot be correlated with amounts in tissue samples [s:009]. Biopsies were obtained only on a voluntary basis due to regulatory constraints, limiting sample size to three patients [s:005]. RRM2 protein expression is largely restricted to late G1/early S phase of the cell cycle, meaning not all tumor cells express RRM2, which complicates interpretation of IHC data [s:008].
