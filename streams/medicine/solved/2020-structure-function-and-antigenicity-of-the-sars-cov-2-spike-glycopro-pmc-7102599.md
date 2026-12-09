---
schema_version: '2.1'
id: PMC-7102599
kind: solved_problem
title: Structure, Function, and Antigenicity of the SARS-CoV-2 Spike Glycoprotein
year: 2020
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 1476475ffaa113fa365b56f580731c75ce2a8dbb4b8f8e5080e6ee00686898ef
one_sentence_insight: SARS-CoV-2 spike binds ACE2 with nanomolar affinity comparable
  to SARS-CoV and carries a unique furin cleavage site processed during biosynthesis,
  providing a structural blueprint for vaccine design.
the_trick: A prefusion-stabilized ectodomain trimer construct—engineered with an abrogated
  furin cleavage site, two consecutive proline substitutions, and a C-terminal foldon
  domain—enabled high-resolution single-particle cryo-EM reconstruction of both closed
  (2.8 Å) and partially open (3.2 Å) conformations. Combined with MLV pseudovirus
  entry assays and biolayer interferometry, this yielded a complete structural and
  functional map of spike-ACE2 engagement, furin processing, and cross-reactive neutralization
  in a single integrated study.
counterfactual: Without the engineered prefusion-stabilized construct, the spike trimer's
  conformational heterogeneity (roughly half closed, half partially open) would have
  resisted crystallographic determination, leaving the three-dimensional architecture
  of the receptor-binding domain unresolved. Without biolayer interferometry and pseudovirus
  assays, the quantitative binding affinity and functional receptor identity of SARS-CoV-2
  spike would have remained inferred from sequence homology alone rather than directly
  measured.
enabling_conditions:
- Prefusion-stabilized spike ectodomain trimer with proline substitutions and foldon
  domain enabling cryo-EM reconstruction
- VeroE6 cells expressing endogenous ACE2 and BHK cells transfected with human ACE2
  for pseudovirus entry validation
- Biolayer interferometry for quantitative kinetic measurement of RBD-hACE2 binding
- Western blot confirmation of furin cleavage site processing during biosynthesis
  in HEK293T cells
- Conservation of S2 fusion machinery (88% sequence identity) enabling cross-neutralization
  assays with SARS-CoV antisera
problem_structure:
  objects: Homotrimeric spike glycoprotein ectodomain (residues 1–1147), human ACE2
    receptor, receptor-binding domain (RBD) subunit, furin protease cleavage site
    (Q677TNSPRRAR↓SV687), MLV pseudovirus envelope, murine polyclonal IgG antibodies.
  unknown: Three-dimensional conformational architecture of the prefusion spike trimer
    (closed and partially open states), quantitative equilibrium dissociation constant
    (KD) and kinetic rate constants (kon, koff) for RBD-ACE2 binding, functional role
    of the furin cleavage site in entry, and degree of cross-neutralization by SARS-CoV-elicited
    antibodies.
  constraints: Spike exists in conformational heterogeneity (closed vs. partially
    open RBD states), limiting crystallographic approaches. RBD shares only ~50% amino
    acid identity in receptor-binding motifs with SARS-CoV, preventing direct structural
    transfer. The C-terminal heptad repeat 2 is invisible in cryo-EM maps. Cell lines
    were not authenticated or tested for mycoplasma.
  objective: Resolve the atomic structure of the prefusion spike trimer, quantify
    ACE2 binding affinity, determine whether the furin cleavage site is functionally
    essential, and assess whether SARS-CoV antibodies cross-neutralize SARS-CoV-2.
  regime: In vitro structural biology and cell-based virology regime at nanomolar
    binding affinity scale; single-particle cryo-EM at 2.8–3.2 Å resolution; no in
    vivo or clinical data available.
  invariants: S2 fusion machinery is highly conserved (88% sequence identity, 1.2
    Å RMSD over 417 Cα positions). The furin cleavage site is conserved among 144
    sequenced SARS-CoV-2 isolates but absent in RaTG13. ACE2 usage is confirmed as
    the sole functional entry receptor across tested cell lines.
failed_attempts:
- approach: Direct structural prediction from SARS-CoV spike crystallography via sequence
    homology transfer
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: SARS-CoV and SARS-CoV-2 spike share only ~75% identity in the RBD
    and just 50% identity within the receptor-binding motifs, meaning structural predictions
    from SARS-CoV cannot be assumed to transfer directly to SARS-CoV-2, and antibodies
    targeting the SARS-CoV RBD may not cross-react.
  span: s:011
- approach: X-ray crystallography of the full-length spike trimer
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The conformational heterogeneity of the spike trimer—existing in
    both closed and partially open states with roughly half the particles in each
    conformation—made structural determination by crystallography intractable, requiring
    instead single-particle cryo-EM with a carefully engineered prefusion-stabilized
    construct.
  span: s:021
- approach: Reliance on sequence-only analysis without functional binding or structural
    validation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior to this work, the structural and functional details of SARS-CoV-2
    spike were entirely unknown; no direct measurement of ACE2 binding affinity, no
    resolved three-dimensional architecture, and no functional assay for cross-neutralization
    existed, leaving all three critical questions unanswerable from sequence data
    alone.
  span: s:003
operator_interface:
  requires:
  - A metastable multi-subunit surface complex whose conformational heterogeneity
    prevents direct high-resolution structural determination
  - A candidate receptor-ligand pair with sufficient sequence divergence from known
    homologs to preclude direct structural transfer
  - Ability to express and purify a stabilized ectodomain construct amenable to single-particle
    imaging
  produces:
  - High-resolution (≤3.2 Å) conformational ensemble of the target complex in functionally
    relevant states
  - Quantitative binding affinity (KD, kon, koff) for the receptor-ligand interface
  - Identification and functional validation of lineage-specific structural features
    (e.g., cleavage sites) distinguishing the target from close homologs
  - Cross-reactivity assessment against antibodies elicited by related agents
  conflicts_with:
  - When sequence identity in the functionally critical domain exceeds ~90%, structural
    transfer from homologs is reliable and de novo characterization adds marginal
    value
  - When the complex cannot be stabilized in a homogeneous prefusion state, single-particle
    cryo-EM resolution degrades below interpretable thresholds
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'A metastable multi-component molecular complex is stabilized via
    targeted point mutations, resolved into discrete conformational states by single-particle
    imaging, and its functional interface is quantified through receptor-transduction
    assays and biophysical binding measurements, yielding a structural-functional
    blueprint for rational intervention design.

    '
  before_state: 'A novel multi-subunit surface complex with unknown 3D architecture,
    conformational heterogeneity preventing crystallographic determination, and only
    moderate sequence identity (~76%) to a characterized homolog whose structural
    predictions cannot be reliably transferred.

    '
  obstacle: 'Conformational heterogeneity (coexisting closed and partially open states)
    and insufficient sequence identity in functionally critical sub-domains (~50%
    identity in binding motifs) prevent direct structural transfer from the homolog
    and block crystallographic determination, leaving the molecular entry mechanism
    and antibody cross-reactivity entirely unresolved.

    '
  transformation: '(1) Introduce stabilizing point mutations (proline substitutions)
    and ablate a cleavage site to lock the complex in a homogeneous prefusion state;
    (2) resolve discrete conformational sub-states by single-particle cryo-EM with
    symmetry averaging; (3) confirm receptor usage via pseudovirus transduction into
    receptor-expressing and receptor-null cells; (4) quantify binding kinetics by
    label-free biolayer interferometry; (5) test functional consequences of lineage-specific
    insertions by site-directed mutagenesis and re-assay entry.

    '
  invariant_exploited: 'The conserved fusion machinery (S2 subunit, 88% sequence identity,
    1.2 Å RMSD over 417 Cα positions) persists despite divergence in the receptor-binding
    domain, allowing structural and immunological information from the homolog to
    transfer selectively to the conserved sub-domain while the divergent sub-domain
    requires de novo characterization.

    '
  cost_paid: 'Engineering of a multi-mutation stabilized construct (two proline substitutions
    + furin site ablation + foldon tag) sacrifices native cleavage-site processing
    context; cryo-EM reconstruction requires extensive particle sorting to separate
    conformational sub-states; the C-terminal heptad repeat 2 remains invisible in
    all determined structures; cell lines used were not authenticated or mycoplasma-tested;
    all functional data are in vitro and not clinically validated.

    '
  preconditions:
  - The target complex can be recombinantly expressed as a soluble ectodomain trimer
  - Stabilizing mutations exist or can be identified that lock the complex in a single
    prefusion conformation without perturbing the binding interface
  - A homolog with known structure exists at sufficient sequence identity in at least
    one sub-domain to provide a structural scaffold for model building
  - The host receptor can be heterologously expressed in a permissive cell line for
    transduction assays
  failure_modes:
  - If stabilizing mutations alter the conformational equilibrium or binding interface,
    the resolved structure misrepresents the native functional state
  - If sequence divergence in the functionally critical domain is too high (>60%),
    structural transfer from the homolog fails and de novo model building becomes
    intractable at achievable resolutions
  - If the complex exists in many interconverting states with no dominant prefusion
    form, single-particle averaging produces uninterpretable density maps
  - In vitro binding affinity may not predict in vivo entry efficiency due to missing
    co-factors, glycan shielding, or protease processing context
sources:
- id: PMC-7102599
  title: Structure, Function, and Antigenicity of the SARS-CoV-2 Spike Glycoprotein
  url: https://doi.org/10.1016/j.cell.2020.02.058
solves:
- P-structure-function-and-antigenicity-of-the-sars-cov-2-sp
uses: []
breaks_obstacle:
- targeted-panel-blindness-to-novel-agent
depends_on: []
combines_with:
- PMC-7164637
- PMC-7102627
provenance:
  memory_snapshot_sha: 2378ba650344
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 53.96
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** SARS-CoV-2 uses ACE2 as its entry receptor with binding affinity comparable to SARS-CoV (KD = 1.2 nM vs. 5.0 nM), and its spike glycoprotein harbors a unique furin cleavage site at the S1/S2 boundary that is processed during biosynthesis, setting it apart from SARS-CoV and SARS-related CoVs [s:002][s:009].
- **The Trick:** Cryo-EM structures of the prefusion-stabilized spike ectodomain trimer in closed and partially open conformations, combined with MLV pseudovirus entry assays and biolayer interferometry, provide a structural and functional blueprint for vaccine and therapeutic design [s:021][s:024].
- **Counterfactual:** Without the furin cleavage site (Sfur/mut mutant), spike-mediated entry into VeroE6 or BHK cells was only moderately affected, suggesting the site may expand tropism rather than being absolutely essential for entry [s:009][s:015].

## 1. What Was the Problem?

SARS-CoV-2 emerged in December 2019 in Wuhan, China, causing an outbreak of atypical pneumonia that affected over 90,000 people and killed more than 3,000 across more than 60 countries as of March 3, 2020 [s:004]. No therapeutics or vaccines were approved against any human-infecting coronaviruses at the time [s:005]. The spike (S) glycoprotein, which forms homotrimers on the viral surface, mediates entry into host cells and is the main target of neutralizing antibodies, making it the central focus for therapeutic and vaccine design [s:006][s:008]. The critical unknowns were: (1) whether SARS-CoV-2 uses ACE2 for cell entry and with what affinity, (2) the three-dimensional architecture of the spike trimer, and (3) whether cross-reactive antibodies from prior SARS-CoV exposure could neutralize SARS-CoV-2 [s:003][s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior to this work, the structural and functional details of SARS-CoV-2 spike were entirely unknown. SARS-CoV S and SARS-CoV-2 S share 76% amino acid sequence identity overall, but only ~75% identity in the receptor-binding domain (RBD) and just 50% identity within the receptor-binding motifs (RBMs), meaning structural predictions from SARS-CoV could not be assumed to transfer directly [s:011]. The S1 subunit is more exposed at the viral surface and subject to more stringent immune selection pressure, leading to the highest sequence divergence in the SA and SB domains, while the S2 fusion machinery is more conserved [s:031]. This divergence meant that antibodies targeting the RBD of SARS-CoV might not cross-react with SARS-CoV-2, complicating pan-coronavirus vaccine design [s:036]. Additionally, the conformational heterogeneity of the spike trimer—existing in closed and partially open states—made structural determination by crystallography difficult, requiring single-particle cryo-EM with a carefully engineered prefusion-stabilized construct [s:021][s:035].

## 3. What Solution Worked

The team designed a prefusion-stabilized ectodomain trimer construct with an abrogated furin S1/S2 cleavage site, two consecutive proline-stabilizing mutations, and a C-terminal foldon trimerization domain, enabling high-resolution cryo-EM structure determination [s:021]. They confirmed ACE2 as the functional entry receptor using MLV pseudovirus transduction assays in VeroE6 cells (which express ACE2) and BHK cells transfected with human ACE2 [s:014]. Biolayer interferometry quantified the binding affinity of SARS-CoV-2 RBD to hACE2 at KD = 1.2 ± 0.1 nM, comparable to SARS-CoV RBD at KD = 5.0 ± 0.1 nM [s:018][s:019]. They identified a four-amino-acid insertion at positions 681–684 creating a furin cleavage site (Q677TNSPRRAR↓SV687) absent in SARS-CoV and RaTG13, confirmed by Western blot showing near-complete S1/S2 processing during biosynthesis in HEK293T cells [s:015]. Finally, plasma from four mice immunized with SARS-CoV S reduced SARS-CoV-2 S-MLV transduction to ~10% of control in VeroE6 cells, demonstrating potent cross-neutralization [s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **ACE2 confirmed as entry receptor:** MLV pseudotyped with SARS-CoV-2 S entered VeroE6 cells (endogenous ACE2) equally well as SARS-CoV S-MLV, and transient hACE2 transfection rendered BHK cells susceptible to SARS-CoV-2 S-MLV transduction, proving hACE2 is a functional receptor [s:014].
2. **Binding affinity quantified:** Biolayer interferometry showed SARS-CoV-2 RBD binds hACE2 with KD = 1.2 ± 0.1 nM (kon = 1.4 × 10⁵ M⁻¹s⁻¹, koff = 1.6 × 10⁻⁴ s⁻¹), compared to SARS-CoV RBD at KD = 5.0 ± 0.1 nM (kon = 1.4 × 10⁵ M⁻¹s⁻¹, koff = 7.1 × 10⁻⁴ s⁻¹), indicating tighter binding for SARS-CoV-2 [s:018][s:019].
3. **Furin cleavage site identified and functionally tested:** The four-amino-acid insertion at positions 681–684 creates a furin cleavage site conserved among 144 sequenced SARS-CoV-2 isolates but absent in RaTG13; Western blot confirmed near-complete processing during biosynthesis, and the Sfur/mut mutant (lacking this site) showed moderately reduced entry [s:015][s:009].
4. **Cryo-EM structures resolved:** The closed trimer was reconstructed at 2.8 Å resolution (3-fold symmetry) and the partially open trimer (one RBD up) at 3.2 Å resolution; approximately half of particles showed one RBD open, half showed all three closed [s:024][s:021].
5. **Cross-neutralization demonstrated:** SARS-CoV S murine polyclonal antibodies potently inhibited SARS-CoV-2 S-mediated entry, reducing transduction to ~10% of control, consistent with high conservation of the S2 fusion machinery (88% sequence identity, 1.2 Å RMSD over 417 Cα positions) [s:032][s:026].

## 5. Concrete Walkthrough / Core Equation

We verify the equilibrium dissociation constant relationship KD = koff / kon for SARS-CoV-2 RBD binding to hACE2, using the kinetic parameters reported in the paper [d:toy_check]. The reported values are KD = 1.2 nM, kon = 1.4 × 10⁵ M⁻¹s⁻¹, and koff = 1.6 × 10⁻⁴ s⁻¹ [s:018]. We check that KD computed from koff/kon matches the reported value within experimental tolerance.

```python
# [d:toy_check]
import numpy as np

# Reported kinetic parameters for SARS-CoV-2 RBD binding to hACE2 [s:018]
kon_reported = 1.4e5       # M^-1 s^-1
koff_reported = 1.6e-4     # s^-1
KD_reported_nM = 1.2       # nM

# Compute KD from kinetic rates: KD = koff / kon
KD_computed_M = koff_reported / kon_reported   # in M
KD_computed_nM = KD_computed_M * 1e9           # convert to nM

# Verify consistency with reported KD
assert abs(KD_computed_nM - KD_reported_nM) < 0.2, \
    f"KD computed {KD_computed_nM:.2f} nM inconsistent with reported {KD_reported_nM} nM"

# Also verify SARS-CoV RBD KD for comparison [s:018]
kon_sars = 1.4e5
koff_sars = 7.1e-4
KD_sars_computed_nM = (koff_sars / kon_sars) * 1e9
assert abs(KD_sars_computed_nM - 5.0) < 0.5, \
    f"SARS-CoV KD computed {KD_sars_computed_nM:.2f} nM inconsistent with reported 5.0 nM"

print(f"SARS-CoV-2 KD: computed {KD_computed_nM:.2f} nM vs reported {KD_reported_nM} nM")
print(f"SARS-CoV KD:   computed {KD_sars_computed_nM:.2f} nM vs reported 5.0 nM")
```

## 6. Verification & Where It Breaks

The cryo-EM structures were validated by gold-standard Fourier shell correlation curves with the 0.143 cutoff, and local resolution maps were calculated using cryoSPARC [s:023]. The atomic model comprises residues 27–1147, with internal breaks at flexible regions including part of the RBM, and lacks the C-terminal heptad repeat 2, which is not visible in the map—as is the case for all S structures determined to date [s:024]. The binding affinity measurements were replicated across five independent protein preparations for SARS-CoV-2 RBD and four for SARS-CoV RBD [s:018]. However, several limitations exist: the furin cleavage site abrogation only moderately affected entry in VeroE6 or BHK cells, so its precise role in vivo tropism expansion remains inferred rather than directly demonstrated [s:009]. The cross-neutralization data used murine polyclonal plasma, and most SARS-CoV neutralizing antibodies isolated to date target the RBD, which shares only 50% identity in RBMs with SARS-CoV-2, meaning RBD-directed antibodies may not cross-neutralize [s:036][s:011]. Cell lines were not tested for mycoplasma contamination nor authenticated [s:039], and the study was conducted before clinical validation, so all findings are structural and in vitro mechanistic rather than clinical efficacy data.
