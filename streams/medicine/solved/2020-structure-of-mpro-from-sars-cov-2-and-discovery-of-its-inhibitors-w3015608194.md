---
schema_version: '2.1'
id: W3015608194
kind: solved_problem
title: Structure of Mpro from SARS-CoV-2 and discovery of its inhibitors
year: 2020
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f4e685507eadf7aaecebe605d8dc55eff37ddc1188d4ee8b4997c1c471f7d178
one_sentence_insight: Solving the SARS-CoV-2 main protease crystal structure and docking known drugs into
  its active site rapidly identified covalent inhibitors with measurable antiviral activity.
the_trick: The catalytic cysteine C145 sits in a substrate-binding pocket whose geometry is conserved
  enough to accept a Michael acceptor warhead; by solving both the apo and N3-bound structures, the team
  could dock a library of known drugs, filter for poses that fit the S1–S4 subsites, and confirm covalent
  adduct formation on C145 by mass spectrometry. A FRET-based assay built from the viral autocleavage
  sequence provided a reliable enzymatic readout for high-throughput screening.
counterfactual: Without the high-resolution crystal structure, structure-assisted docking would have been
  impossible, forcing reliance on homology models with uncertain subsite geometry or blind high-throughput
  screening alone. The covalent organoselenium hits like ebselen, which showed the strongest antiviral
  effect, would likely have been missed.
enabling_conditions:
- High-resolution X-ray crystal structure of SARS-CoV-2 Mpro in complex with inhibitor N3 (PDB 6LU7, 2.16
  Å)
- FRET-based enzymatic assay using substrate Mca–AVLQ↓SGFRK(Dnp)K derived from the viral autocleavage
  site
- Catalytic cysteine C145 accessible in a conserved substrate-binding pocket amenable to Michael acceptor
  warheads
- Mass spectrometry confirmation of covalent adduct formation on C145
- Virtual docking library of known drugs (drug repurposing) compatible with the N3-defined binding pocket
  geometry
problem_structure:
  objects: A viral protease enzyme (Mpro) with a defined three-dimensional substrate-binding pocket containing
    catalytic cysteine C145 and subsites S1–S4; a library of small-molecule drug candidates; a fluorescent
    substrate mimicking the viral autocleavage sequence.
  unknown: Which small molecules covalently bind C145 of Mpro, fit the S1–S4 subsites, and inhibit viral
    replication in infected cells at measurable EC₅₀ values.
  constraints: The binding pocket geometry must accommodate the inhibitor's warhead to reach C145 for
    covalent bond formation; the inhibitor must penetrate cellular membranes to show antiviral activity
    in cell-based assays; the enzyme's catalytic efficiency (kcat/Km = 28,500 M⁻¹ s⁻¹) sets the kinetic
    baseline for competitive inhibition.
  objective: Identify lead compounds that inhibit Mpro enzymatically (low IC₅₀ in FRET assay) and block
    SARS-CoV-2 replication in Vero cells (low EC₅₀ in qRT-PCR assay), confirmed by covalent adduct formation
    on C145.
  regime: 'Early-pandemic emergency discovery regime: no prior crystal structure of SARS-CoV-2 Mpro existed,
    no targeted therapeutics were available, and rapid turnaround from structure to hit validation was
    required under time pressure.'
  invariants: The catalytic dyad (C145-H41) and the S1–S4 subsite geometry are conserved across the viral
    polyprotein processing machinery; the autocleavage sequence N-terminal to the protease domain is invariant
    and serves as the substrate template for assay design.
failed_attempts:
- approach: Homology-based docking using SARS-CoV Mpro structure as a proxy for SARS-CoV-2 Mpro
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Structural differences at the S1′ pocket—specifically the conformation of the ester portion
    and the role of an ordered water molecule (W1) hydrogen-bonding to backbone NH of G143 and side chain
    of N142—meant that binding modes predicted from SARS-CoV could differ in SARS-CoV-2, introducing uncertainty
    in subsite geometry that confounded docking predictions.
  span: s:003
- approach: Blind high-throughput screening without structural guidance
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Without a crystal structure to define the binding pocket, screening would have relied
    on brute-force testing of large compound libraries, making it unlikely to efficiently identify covalent
    organoselenium hits like ebselen that showed the strongest antiviral effect.
  span: s:001
operator_interface:
  requires:
  - A macromolecular target whose 3D structure can be experimentally determined or reliably modeled
  - A known catalytic residue or binding-site feature amenable to covalent modification
  - A substrate or substrate-mimetic enabling a quantitative activity readout (e.g., FRET cleavage)
  - A library of candidate compounds (existing drugs or synthesized molecules) for computational docking
  produces:
  - A high-resolution target–inhibitor complex structure defining subsite geometry
  - A ranked list of covalent inhibitors with confirmed adduct formation on the catalytic residue
  - Quantitative dose–response antiviral potency (EC₅₀) in cell-based replication assays
  conflicts_with:
  - Targets lacking a resolvable active-site pocket or a reactive catalytic residue
  - Compounds whose cellular uptake is blocked or whose activity is confounded by detergent sensitivity
  - Homology-model-based docking when subsite conformations diverge significantly from template
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Determine the high-resolution structure of a molecular target, use that structure to

    computationally screen a candidate library for molecules that covalently engage a

    catalytic residue, then validate inhibition through a quantitative activity assay and

    cell-based functional readout.

    '
  before_state: 'A molecular target critical to a system''s function exists but its three-dimensional

    structure is unknown; no targeted inhibitors are available; the system operates

    unimpeded.

    '
  obstacle: 'Without a resolved target structure, computational docking relies on uncertain homology

    models whose binding-subsite geometry may diverge from the true conformation, causing

    blind or mis-guided screening to miss high-affinity covalent hits.

    '
  transformation: '(1) Solve the target structure at high resolution in complex with a known lead inhibitor

    to define subsite geometry. (2) Develop a quantitative activity assay using a

    substrate-mimetic readout. (3) Computationally dock a candidate library into the

    structure-defined pocket, filtering for poses compatible with covalent engagement of the

    catalytic residue. (4) Confirm covalent adduct formation by mass spectrometry.

    (5) Validate antiviral or functional inhibition in cell-based dose–response assays.

    '
  invariant_exploited: 'The catalytic residue''s reactivity (e.g., a nucleophilic cysteine in a Michael-acceptor-

    accessible pocket) is conserved across homologous targets, and the substrate-binding

    subsite geometry is sufficiently rigid to permit structure-based pose prediction and

    covalent warhead placement.

    '
  cost_paid: 'Time-intensive X-ray crystallography (crystallization, data collection, phasing,

    refinement); mass-spectrometric confirmation performed only once per compound;

    antiviral validation restricted to a single cell line (Vero cells) without animal-model

    or clinical confirmation; experiments not randomized or blinded; two outlier data points

    excluded from IC₅₀ calculations.

    '
  preconditions:
  - Target protein is expressible in recombinant host and crystallizable
  - A catalytic residue with known reactivity exists within a druggable pocket
  - A substrate or substrate-mimetic enabling a quantitative cleavage/activity readout is available
  - A candidate compound library (existing drugs or synthesized molecules) is accessible for docking
  failure_modes:
  - Protein fails to crystallize or diffract to sufficient resolution for reliable docking
  - Active-site conformation diverges significantly from homology template, invalidating docking poses
  - Identified covalent inhibitors exhibit cellular toxicity or membrane-permeability failure in vivo
  - Detergent or formulation sensitivity confounds dose–response interpretation for certain compounds
  - Single-cell-line validation does not predict in vivo or clinical efficacy
sources:
- id: W3015608194
  title: Structure of Mpro from SARS-CoV-2 and discovery of its inhibitors
  url: https://doi.org/10.1038/s41586-020-2223-y
solves:
- P-structure-of-mpro-from-sars-cov-2-and-discovery-of-its-i
uses:
- structure-guided-covalent-docking
- fluorescence-substrate-cleavage-assay
breaks_obstacle:
- missing-target-structure
- blind-screening-inefficiency
depends_on: []
combines_with:
- PMC-7102627
provenance:
  memory_snapshot_sha: '151989329825'
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 66.18
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The crystal structure of SARS-CoV-2 main protease (M~pro~) at 2.16 Å resolution, combined with a fluorescence resonance energy transfer (FRET) assay and structure-based virtual screening, enabled the rapid identification of covalent inhibitors—most notably ebselen (EC₅₀ = 4.67 μM) and N3 (EC₅₀ = 16.77 μM)—that block viral replication in cell-based assays [s:002][s:004].
- **The Trick:** The catalytic cysteine C145 sits in a substrate-binding pocket whose geometry is conserved enough to accept a Michael acceptor warhead; by solving the apo and N3-bound structures, the team could dock a library of known drugs, filter for poses that fit the S1–S4 subsites, and then confirm covalent adduct formation on C145 by mass spectrometry [s:003][s:015].
- **Counterfactual:** Without the high-resolution crystal structure, structure-assisted docking would have been impossible, and the team would have been limited to blind high-throughput screening alone, likely missing the covalent organoselenium hits that showed the strongest antiviral effect [s:001][s:004].

## 1. What Was the Problem?
SARS-CoV-2, the aetiological agent of the 2019–2020 viral pneumonia outbreak, had no targeted therapeutic agents and effective treatment options remained very limited [s:001]. The virus relies on its main protease (M~pro~) to process viral polyproteins, making M~pro~ a prime drug target [s:002]. The catalytic efficiency of SARS-CoV-2 M~pro~ was measured at 28,500 M⁻¹ s⁻¹, slightly higher than SARS-CoV M~pro~ (26,500 M⁻¹ s⁻¹) and more than 30-fold higher than human rhinovirus 3C protease (920 M⁻¹ s⁻¹), confirming that M~pro~ is a highly efficient enzyme critical for viral replication [s:002]. The challenge was to rapidly discover lead compounds that could inhibit this protease and block viral replication in infected cells [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Before this work, no crystal structure of SARS-CoV-2 M~pro~ was available, and there were no targeted therapeutics for the disease [s:001]. A previous Michael acceptor inhibitor, N3, had been designed against SARS-CoV M~pro~ using computer-aided drug design, but the structural differences at the S1′ pocket—specifically the conformation of the ester portion and the role of an ordered water molecule (W1) hydrogen-bonding to backbone NH of G143 and side chain of N142—meant that binding modes could differ between SARS-CoV and SARS-CoV-2 M~pro~ [s:003]. Without the SARS-CoV-2 structure, docking libraries would have relied on homology models, introducing uncertainty in subsite geometry. Additionally, the team needed a reliable enzymatic assay to screen large compound libraries; they developed a FRET-based assay using the substrate Mca–AVLQ↓SGFRK(Dnp)K, derived from the N-terminal autocleavage sequence of the viral protease [s:002].

## 3. What Solution Worked
The team combined three strategies: (1) X-ray crystallography of SARS-CoV-2 M~pro~ (PDB 6LU7, 2.16 Å resolution, R~work~/R~free~ = 0.2020/0.2350) in complex with the inhibitor N3 [s:018]; (2) a FRET-based enzymatic assay for high-throughput screening; and (3) structure-assisted virtual docking of known drugs [s:001][s:002]. Three drug leads—ebselen, PX-12, and carmofur—were identified through virtual screening and confirmed by mass spectrometry to covalently bind C145 of M~pro~ [s:015]. In cell-based antiviral assays using qRT–PCR on SARS-CoV-2-infected Vero cells, ebselen and N3 showed the strongest antiviral effects at 10 μM, with EC₅₀ values of 4.67 μM and 16.77 μM, respectively [s:004]. Cinanserin was also identified as an M~pro~ inhibitor through docking [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Protein expression and purification:** The full-length SARS-CoV-2 M~pro~ gene (NC_045512) was synthesized for *E. coli* expression, purified via Ni-NTA affinity chromatography, and the C-terminal His-tag was cleaved using rhinovirus 3C protease; the resulting protein had a mass spectroscopy molecular weight of 33797.0 Da, consistent with its theoretical mass of 33796.8 Da [s:006][s:002].
2. **FRET assay development:** The fluorescent substrate Mca–AVLQ↓SGFRK(Dnp)K was designed from the N-terminal autocleavage site, enabling time-dependent kinetic analysis with a measured k~cat~/K~m~ of 28,500 M⁻¹ s⁻¹ [s:002].
3. **Crystal structure determination:** A single crystal was used for data collection; the structure was solved in space group C2 with cell dimensions a = 97.931 Å, b = 79.477 Å, c = 51.803 Å, β = 114.55°, at 2.16 Å resolution [s:018].
4. **N3 binding mode elucidation:** N3 forms a covalent bond with C145 of protomer A; its bulky benzyl group extends into the S1′ site forming van der Waals interactions with T24 and T25; multiple hydrogen bonds with the main chain lock the inhibitor in the substrate-binding pocket [s:003][s:011].
5. **Virtual screening and validation:** Docking of known drugs into the N3-defined pocket yielded reasonable poses for ebselen, PX-12, and carmofur; MS/MS analysis confirmed covalent modification of C145 by each compound [s:015][s:016].
6. **Antiviral confirmation:** Plaque-reduction assays showed ebselen (EC₅₀ = 4.67 μM) and N3 (EC₅₀ = 16.77 μM) inhibited SARS-CoV-2 replication in Vero cells, with dose–response curves suggesting cellular membrane penetration [s:004][s:017].

## 5. Concrete Walkthrough / Core Equation
The catalytic efficiency k~cat~/K~m~ quantifies how efficiently M~pro~ converts substrate to product. For SARS-CoV-2 M~pro~, k~cat~/K~m~ = 28,500 M⁻¹ s⁻¹, while for SARS-CoV M~pro~ it is 26,500 M⁻¹ s⁻¹ [s:002]. We can verify the ratio between these two values and confirm that SARS-CoV-2 M~pro~ is indeed slightly more efficient. Additionally, the 30-fold threshold over rhinovirus 3C protease (920 M⁻¹ s⁻¹) can be checked [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Catalytic efficiencies from [s:002]
kcat_Km_cov2 = 28500.0   # M^-1 s^-1, SARS-CoV-2 Mpro
kcat_Km_cov = 26500.0    # M^-1 s^-1, SARS-CoV Mpro
kcat_Km_rhv3c = 920.0    # M^-1 s^-1, human rhinovirus 3C protease

# Ratio SARS-CoV-2 vs SARS-CoV
ratio_cov2_vs_cov = kcat_Km_cov2 / kcat_Km_cov
assert abs(ratio_cov2_vs_cov - 28500.0 / 26500.0) < 1e-10, "Ratio mismatch"

# Verify >30-fold higher than rhinovirus 3C protease
fold_over_rhv = kcat_Km_cov2 / kcat_Km_rhv3c
assert fold_over_rhv > 30.0, f"Fold over rhinovirus is {fold_over_rhv}, not >30"

# Exact ratio check
assert abs(fold_over_rhv - 28500.0 / 920.0) < 1e-10, "Fold ratio mismatch"

print(f"SARS-CoV-2 / SARS-CoV ratio: {ratio_cov2_vs_cov:.4f}")
print(f"SARS-CoV-2 / RhV-3C fold: {fold_over_rhv:.2f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The crystal structure was refined to 2.16 Å resolution with R~work~ = 0.2020 and R~free~ = 0.2350, using a single crystal for data collection [s:018]. Mass spectrometry confirmed covalent adducts on C145 for ebselen (modification –C₁₃H₉NOSe), PX-12 (–C₄H₈S), and carmofur (–C₇H₁₃NO), though the MS/MS experiment was performed only once [s:015]. The detergent control assay showed that 0.01% Triton X-100 did not affect IC₅₀ values for most compounds, but notably affected TDZD-8 curves, suggesting detergent sensitivity for that compound [s:014]. Shikonin showed cellular toxicity at the test concentration, so its antiviral activity assay could not proceed further [s:007]. The experiments were not randomized and investigators were not blinded to allocation, which is a limitation for rigor [s:006]. Two data points were identified as extreme outliers and removed from IC₅₀ calculations [s:020]. The antiviral EC₅₀ values were determined in Vero cells only; clinical translation requires further validation in animal models and human trials [s:004].
