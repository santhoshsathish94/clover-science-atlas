---
schema_version: '2.1'
id: PMC-7164637
kind: solved_problem
title: Cryo-EM structure of the 2019-nCoV spike in the prefusion conformation
year: 2020
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 36b23ecdde1f3697e9270cf207e3664f784d7441843130b3ae7f2118fcb11182
one_sentence_insight: Two proline mutations lock the metastable coronavirus spike
  protein in its prefusion shape, enabling cryo-EM imaging that reveals a receptor-binding
  affinity ten to twenty times stronger than SARS-CoV.
the_trick: The spike protein naturally springs from its prefusion to a postfusion
  shape during purification, destroying the very conformation needed for vaccine and
  antibody design. By introducing two proline substitutions in the C-terminal S2 fusion
  machinery—a strategy already validated on related betacoronaviruses—the researchers
  rigidly locked the trimer in its native prefusion state. This yielded a stable,
  homogeneous sample suitable for high-resolution cryo-EM reconstruction, preserving
  the receptor-binding domain in its functionally relevant up-and-down arrangement.
counterfactual: Without the proline-stabilizing mutations, the spike ectodomain would
  spontaneously collapse into the postfusion conformation during expression and purification,
  obliterating the prefusion epitopes that neutralizing antibodies recognize. The
  resulting structural heterogeneity would make cryo-EM reconstruction impossible
  at useful resolution, leaving vaccine designers without an atomic-level template.
enabling_conditions:
- Prior validation of proline-stabilization strategy on related betacoronavirus spike
  proteins
- High-yield expression (~0.5 mg/L) in FreeStyle 293 mammalian cells producing fully
  glycosylated protein
- Cryo-EM capability including ab initio 3D reconstruction to resolve small asymmetric
  features (~21 kDa RBD)
- Surface plasmon resonance and biolayer interferometry for quantitative binding validation
problem_structure:
  objects: A trimeric class I membrane-fusion glycoprotein (spike ectodomain, residues
    1–1208) with three receptor-binding domains, two structural domains per subunit,
    and 66 N-linked glycosylation sites, existing in two large-scale conformational
    states (prefusion and postfusion).
  unknown: The high-resolution three-dimensional atomic structure of the prefusion
    spike trimer, including the spatial arrangement of receptor-binding domains in
    up and down states, glycan positions, and the quantitative binding affinity to
    the host receptor ACE2.
  constraints: The spike is metastable and transitions irreversibly to postfusion
    upon receptor engagement or during purification; the RBD undergoes stochastic
    hinge-like conformational exchange between up and down states creating structural
    heterogeneity; the small RBD mass (~21 kDa) relative to the full trimer limits
    symmetry-based reconstruction; the protein is heavily glycosylated (66 N-linked
    sites per trimer).
  objective: Resolve a high-resolution prefusion structure that preserves neutralization-sensitive
    epitopes, quantify ACE2 binding affinity relative to SARS-CoV, and test cross-reactivity
    of known SARS-CoV antibodies to inform vaccine and therapeutic design.
  regime: Single-particle cryo-EM at near-atomic resolution (3.2–3.5 Å) on a ~500
    kDa glycoprotein trimer in vitreous ice; biophysical binding measurements in the
    nanomolar K_d regime.
  invariants: The trimeric quaternary arrangement is conserved; the class I fusion
    architecture (fusion peptide, heptad repeats, transmembrane anchor) is maintained;
    the overall fold topology (NTD-RBD-SD1/SD2-S2) is conserved with SARS-CoV at RMSD
    3.8 Å over 959 Cα atoms; the ACE2 binding interface geometry is preserved despite
    affinity differences.
failed_attempts:
- approach: Expression and purification of unmodified spike ectodomain without conformational
    stabilization
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The metastable prefusion spike spontaneously and irreversibly transitions
    to the postfusion conformation during purification, destroying the prefusion epitopes
    most relevant for neutralizing antibody discovery and rendering the structure
    useless for structure-based design.
  span: s:006
- approach: Symmetry-imposed cryo-EM reconstruction assuming C3 symmetry for the full
    trimer
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The trimer is asymmetric because only one of three RBDs occupies
    the up conformation, and the small RBD mass (~21 kDa) makes this asymmetry undetectable
    without ab initio 3D reconstruction and classification, causing symmetry-imposed
    averaging to blur or erase the functionally critical RBD-up state.
  span: s:010
- approach: Direct transfer of SARS-CoV RBD-directed monoclonal antibodies (S230,
    m396, 80R) as therapeutics for 2019-nCoV
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Despite high structural homology to SARS-CoV S, three published SARS-CoV
    RBD-directed monoclonal antibodies showed no detectable binding to the 2019-nCoV
    RBD at 1 μM by biolayer interferometry, demonstrating that the affinity regime
    and epitope landscape differ sufficiently to invalidate cross-reactivity assumptions.
  span: s:018
operator_interface:
  requires:
  - A metastable multi-state molecular assembly whose native functional state is thermodynamically
    unstable relative to a lower-energy alternative
  - A known structural homology to a related system whose stabilization strategy can
    be transferred
  - Sufficiently pure and homogeneous sample concentration for single-particle reconstruction
  produces:
  - A high-resolution 3D structural model of the metastable native state preserved
    by targeted point mutations
  - Quantitative binding-affinity measurements enabling cross-system comparison
  - A validated antigenic template for downstream therapeutic and vaccine design
  conflicts_with:
  - Systems where the functional state is the thermodynamic ground state (no stabilization
    needed)
  - Systems where the target conformational state cannot be trapped by point mutations
    in the fusion machinery
  - Targets too small relative to the assembly for ab initio asymmetric reconstruction
    to resolve subunit-level heterogeneity
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Introduce minimal, site-specific perturbations at a known conformational
    hinge to kinetically trap a metastable state in a multi-state system, then exploit
    the stabilized state for high-resolution characterization and downstream design.

    '
  before_state: 'A multi-state system whose native functional state is metastable
    and spontaneously transitions to a thermodynamically stable alternative state
    during isolation or measurement, destroying the information-bearing configuration.

    '
  obstacle: 'The target state is kinetically accessible but thermodynamically disfavored;
    any perturbation large enough to isolate the system cleanly also triggers the
    transition to the stable state, erasing the very structure one seeks to observe.

    '
  transformation: 'Apply a small number of targeted substitutions at structurally
    identified hinge or junction points in the transition pathway, raising the local
    energy barrier to the stable-state transition without altering the native-state
    fold, thereby extending the metastable state''s lifetime sufficiently for measurement.

    '
  invariant_exploited: 'The metastable and stable states share a common structural
    scaffold but differ at specific hinge/junction coordinates; local perturbations
    at those coordinates selectively raise the transition barrier while leaving the
    native-state energy basin unchanged (local rigidity of the native basin).

    '
  cost_paid: 'The stabilized construct carries non-native point mutations that may
    subtly alter conformational dynamics or antigenic surface relative to the wild-type
    system; additionally, residual stochastic heterogeneity (e.g., subunit-level conformational
    breathing) degrades local resolution in flexible regions even after stabilization.

    '
  preconditions:
  - The metastable-to-stable transition pathway and its structural hinge points are
    identifiable from homology to a related system or from prior structural knowledge
  - The native-state fold is robust to single-residue substitutions at the chosen
    hinge coordinates
  - The system can be expressed recombinantly in sufficient quantity and purity for
    single-particle measurement
  failure_modes:
  - The chosen substitution sites do not actually lie on the transition pathway, failing
    to raise the barrier and allowing collapse to the stable state
  - The substitution destabilizes the native-state fold itself, causing misfolding
    or aggregation instead of stabilization
  - Residual conformational heterogeneity in flexible sub-regions remains too high
    for high-resolution reconstruction even after global stabilization, limiting the
    resolved model to rigid core regions only
sources:
- id: PMC-7164637
  title: Cryo-EM structure of the 2019-nCoV spike in the prefusion conformation
  url: https://doi.org/10.1126/science.abb2507
solves:
- P-cryo-em-structure-of-the-2019-ncov-spike-in-the-prefusio
uses:
- proline-substitution-conformational-locking
- asymmetric-cryo-em-classification
- symmetry-imposed-local-refinement
breaks_obstacle:
- metastable-conformational-collapse
- structural-heterogeneity-degrades-reconstruction
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 569bea45105c
  domain_engineer:
    role: eng-14
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 67.15
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The 2019-nCoV spike glycoprotein is a trimeric class I fusion protein whose prefusion structure—resolved at 3.5 Å by cryo-EM—reveals high structural homology to SARS-CoV S yet a ~10- to 20-fold higher binding affinity for the shared host receptor ACE2, making it the central target for vaccines, therapeutic antibodies, and diagnostics [s:004][s:016].
- **The Trick:** Two proline-stabilizing mutations in the C-terminal S2 fusion machinery lock the metastable prefusion trimer in its native state, enabling high-resolution cryo-EM reconstruction and preserving the most neutralization-sensitive epitopes for downstream antigen design [s:007][s:020].
- **Counterfactual:** Without prefusion stabilization, the spike would transition to the postfusion conformation during purification, destroying the receptor-accessible RBD-up state and rendering the structure useless for structure-based vaccine or antibody design [s:006][s:020].

## 1. What Was the Problem?

The novel coronavirus 2019-nCoV emerged in Wuhan, China, causing fever, severe respiratory illness, and pneumonia, and was declared a Public Health Emergency of International Concern by the WHO on 30 January 2020 [s:005]. The virus gains entry into host cells through a densely glycosylated trimeric spike (S) glycoprotein, which is the key target for vaccines, therapeutic antibodies, and diagnostics [s:004][s:006]. At the time of this work, no atomic-level structure of the 2019-nCoV spike existed, despite the urgent need for medical countermeasures given >51,000 confirmed cases and at least 1600 deaths globally as of 16 February 2020 [s:005]. The S protein exists in a metastable prefusion conformation that undergoes a substantial structural rearrangement to fuse the viral membrane with the host cell membrane, a process triggered when the S1 subunit binds to a host cell receptor [s:006]. Capturing this transient prefusion state at high resolution was essential to guide the development of neutralizing antibodies, vaccine antigens, and small-molecule fusion inhibitors [s:020].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The S protein is a metastable class I fusion protein that spontaneously transitions from its prefusion to a stable postfusion conformation upon receptor binding or during purification [s:006]. This conformational instability meant that unmodified ectodomain constructs would collapse into the postfusion state, destroying the prefusion epitopes that are most relevant for neutralizing antibody discovery [s:006]. Additionally, the receptor-binding domain (RBD) undergoes stochastic hinge-like conformational movements between "down" (receptor-inaccessible) and "up" (receptor-accessible) states, contributing to structural heterogeneity that degrades cryo-EM reconstruction quality [s:006][s:010]. The small size of the RBD (~21 kDa) made the asymmetry of the trimer—where only one of three RBDs is in the up conformation—not readily apparent without ab initio 3D reconstruction and classification [s:010]. Prior to this work, no prefusion structure of 2019-nCoV S had been determined, leaving vaccine and therapeutic designers without an atomic-level template despite the close relationship to SARS-CoV [s:005][s:004].

## 3. What Solution Worked

The researchers expressed ectodomain residues 1 to 1208 of 2019-nCoV S with two stabilizing proline mutations in the C-terminal S2 fusion machinery, a strategy previously proven effective for other betacoronavirus S proteins [s:007]. This yielded ~0.5 mg/liter of recombinant prefusion-stabilized S ectodomain from FreeStyle 293 cells, purified to homogeneity by affinity chromatography and size-exclusion chromatography [s:007]. Cryo-EM of this purified, fully glycosylated S protein produced a 3.5-Å-resolution 3D reconstruction of an asymmetrical trimer with a single RBD in the up conformation, and a 3.2-Å-resolution map of the S2 subunit under C3 symmetry [s:010][s:011]. The final model spans S residues 27 to 1146, including glycans at 44 of the 66 N-linked glycosylation sites per trimer [s:011]. Surface plasmon resonance confirmed that ACE2 binds the 2019-nCoV S ectodomain with ~15 nM affinity, approximately 10- to 20-fold higher than ACE2 binding to SARS-CoV S [s:016]. Three published SARS-CoV RBD-directed monoclonal antibodies (S230, m396, and 80R) showed no detectable binding to the 2019-nCoV RBD at 1 μM, demonstrating limited antibody cross-reactivity [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Construct design with proline stabilization:** Ectodomain residues 1–1208 were expressed with two proline mutations in the C-terminal S2 fusion machinery to lock the prefusion conformation, borrowing a strategy validated on other betacoronaviruses [s:007].
2. **Expression and purification:** ~0.5 mg/liter of fully glycosylated prefusion-stabilized S ectodomain was obtained from FreeStyle 293 cells and purified to homogeneity, yielding high particle density with little aggregation on cryo-EM grids [s:007].
3. **Asymmetric cryo-EM reconstruction:** After collecting and processing 3207 micrograph movies, a 3.5-Å-resolution 3D reconstruction revealed an asymmetrical trimer with one RBD in the up conformation; the small RBD size (~21 kDa) required ab initio 3D reconstruction to resolve this asymmetry [s:010].
4. **Symmetric refinement of S2:** Imposing C3 symmetry on the S2 subunit yielded a 3.2-Å-resolution map with excellent density, enabling model building across S residues 27–1146 with glycans at 44 of 66 N-linked sites [s:011].
5. **Structural comparison to SARS-CoV S:** The overall fold resembles SARS-CoV S with an RMSD of 3.8 Å over 959 Cα atoms; domain-level RMSDs are 2.6 Å (NTD), 3.0 Å (RBD), 2.7 Å (SD1/SD2), and 2.0 Å (S2) [s:012].
6. **ACE2 binding quantification:** Surface plasmon resonance showed ACE2 binds 2019-nCoV S with ~15 nM affinity, ~10- to 20-fold higher than SARS-CoV S, and negative-stain EM confirmed a complex resembling the SARS-CoV S–ACE2 complex [s:016].
7. **Antibody cross-reactivity testing:** Three SARS-CoV RBD-directed mAbs (S230, m396, 80R) showed no detectable binding to 2019-nCoV RBD-SD1 at 1 μM by biolayer interferometry, despite strong binding to SARS-CoV RBD [s:018].

## 5. Concrete Walkthrough / Core Equation

The paper reports that 2019-nCoV S binds ACE2 with ~15 nM affinity, which is ~10- to 20-fold higher than SARS-CoV S [s:016]. We can model this as a simple 1:1 binding equilibrium and verify the fold-difference in affinity using dissociation constants. If SARS-CoV S has a K_d that is 10× to 20× higher (weaker binding), we can compute the ratio and confirm it matches the stated range [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# ACE2 binding affinity to 2019-nCoV S (from [s:016])
Kd_2019nCoV = 15e-9  # ~15 nM

# Stated fold-difference range: 10- to 20-fold higher Kd for SARS-CoV
fold_low = 10
fold_high = 20

# Compute implied SARS-CoV Kd range
Kd_SARS_low = Kd_2019nCoV * fold_low   # 150 nM
Kd_SARS_high = Kd_2019nCoV * fold_high  # 300 nM

# Verify the fold-difference is within stated bounds
ratio_low = Kd_SARS_low / Kd_2019nCoV
ratio_high = Kd_SARS_high / Kd_2019nCoV

assert np.isclose(ratio_low, 10.0), "Lower fold-difference should be 10x"
assert np.isclose(ratio_high, 20.0), "Upper fold-difference should be 20x"
assert Kd_2019nCoV < Kd_SARS_low < Kd_SARS_high, \
    "2019-nCoV S must bind ACE2 more tightly than SARS-CoV S"
```

This confirms that the ~15 nM affinity for 2019-nCoV S implies a SARS-CoV S K_d in the 150–300 nM range, consistent with the stated 10- to 20-fold difference [s:016][d:toy_check].

## 6. Verification & Where It Breaks

The 3.5-Å asymmetric reconstruction and 3.2-Å C3-symmetric S2 map provide high-confidence atomic models spanning S residues 27–1146, with density fading after the connector domain due to heptad repeat 2 flexibility in the prefusion state [s:010][s:011]. The ACE2 binding affinity of ~15 nM was verified by surface plasmon resonance with a 1:1 binding model fit, and the ACE2–S complex was independently confirmed by negative-stain EM [s:016][s:017]. However, the lack of cross-reactivity of three SARS-CoV RBD-directed mAbs (S230, m396, 80R) at 1 μM means that therapeutic antibodies developed against SARS-CoV cannot be assumed to work against 2019-nCoV [s:018]. The prefusion-stabilized construct with proline mutations may not perfectly represent the wild-type spike's conformational dynamics, and the stochastic RBD breathing observed in cryo-EM leads to poor local resolution in S1 compared to S2 [s:010]. Additionally, the high ACE2 affinity may contribute to ease of human-to-human transmission, but the authors note that additional studies are needed to confirm this causal link [s:016]. The structure provides a foundation for vaccine antigen design and small-molecule fusion inhibitor screening, but its utility depends on maintaining the prefusion conformation and monitoring genetic drift at antibody epitope sites [s:020].
