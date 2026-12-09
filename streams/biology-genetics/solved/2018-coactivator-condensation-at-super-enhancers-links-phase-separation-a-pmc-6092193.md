---
schema_version: '2.1'
id: PMC-6092193
kind: solved_problem
title: Coactivator condensation at super-enhancers links phase separation and gene control
year: 2018
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 01b91b39fbd9fe658b8633df585efc75af6c5bba9989fbba96123e9238baff05
one_sentence_insight: Coactivators BRD4 and MED1 undergo liquid-liquid phase separation at super-enhancers
  via their intrinsically disordered regions, concentrating transcription machinery through a physicochemical
  condensate mechanism.
the_trick: The authors show that the intrinsically disordered regions (IDRs) of BRD4 and MED1 are sufficient
  to drive reversible, concentration-dependent phase separation both in purified in vitro systems and
  in living cells via an optoIDR assay. MED1-IDR droplets selectively incorporate BRD4 and RNA polymerase
  II from nuclear extract, squelching them from the surrounding solution, thereby demonstrating that IDR-driven
  condensates can functionally compartmentalize transcription machinery. A conserved serine compositional
  bias in the MED1 IDR is necessary for droplet formation, linking amino-acid sequence to condensate function.
counterfactual: Without IDR-driven phase separation, the sharp, switch-like assembly and dissolution of
  super-enhancers would lack a biophysical mechanism, and the selective concentration of transcription
  machinery at these loci would remain an unexplained phenomenological observation. If the serine bias
  in MED1-IDR were dispensable, the causal chain from sequence composition to condensate assembly to transcriptional
  output would be severed.
enabling_conditions:
- Endogenous tagging of BRD4 and MED1 with mEGFP via CRISPR/Cas9 in mouse embryonic stem cells, enabling
  live-cell puncta imaging without overexpression artifacts.
- Multi-tiered experimental toolkit spanning fixed and live imaging, FRAP, 1,6-hexanediol sensitivity,
  ChIP-seq, DNA-FISH, nascent RNA-FISH, in vitro droplet reconstitution, and nuclear-extract squelching
  assays.
- Purification of minimal IDR constructs (BRD4-IDR, MED1-IDR) that retain phase-separation capacity independent
  of full-length protein context.
- Availability of a known super-enhancer locus (Nanog) with orthogonal FISH probes to anchor puncta identity
  to a specific genomic site.
problem_structure:
  objects: Transcriptional coactivator proteins (BRD4, MED1) with intrinsically disordered regions; super-enhancer
    loci on chromatin; RNA polymerase II; nuclear extract containing transcription machinery; purified
    IDR fusion proteins in solution.
  unknown: Whether the high-density, switch-like assembly of coactivators at super-enhancers is driven
    by liquid-liquid phase separation, and whether IDR composition is necessary and sufficient for this
    condensate formation and its transcriptional function.
  constraints: Coactivator puncta must exhibit liquid-like dynamics (rapid FRAP recovery), sensitivity
    to weak-interaction disruptors (1,6-hexanediol), and reversible concentration-dependent droplet formation
    in vitro. IDR-driven condensation must be distinguishable from irreversible aggregation or simple
    high-affinity binding.
  objective: Establish a causal, mechanistic link between IDR composition, phase-separation capacity,
    selective concentration of transcription machinery, and robust gene expression at super-enhancers.
  regime: Mammalian gene regulatory context at endogenous super-enhancer loci in mouse embryonic stem
    cells; in vitro reconstitution at micromolar protein concentrations (0.625–20 μM) with PEG-8000 crowding
    agent.
  invariants: Super-enhancer puncta are all-or-none (cooperative nucleation and dissolution); BRD4 and
    MED1 puncta co-localize with each other and with SE-driven transcription loci; loss of BRD4 from SEs
    correlates positively with loss of MED1; dense-phase volume fraction scales linearly with total concentration
    above a saturation threshold.
failed_attempts:
- approach: Phenomenological description of super-enhancer assembly via ChIP-seq co-occupancy mapping
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: ChIP-seq revealed massive co-occupancy of BRD4, MED1, and RNAPII at super-enhancers but
    provided no biophysical model explaining how these components were concentrated or why SEs exhibited
    cooperative, switch-like behavior, leaving the underlying assembly mechanism unexplained.
  span: s:004
- approach: Speculative proposal that phase separation underlies super-enhancer assembly without direct
    experimental evidence
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The phase-separation hypothesis remained untestable because the field lacked tools to
    distinguish genuine liquid-liquid phase separation from irreversible aggregation or simple high-affinity
    binding, making it impossible to elevate the model from plausible speculation to experimentally supported
    mechanism.
  span: s:004
- approach: Absence of validated biophysical assays for condensate characterization in living cells
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without demonstrating that coactivator puncta exhibit hallmark condensate features—rapid
    fluorescence recovery after photobleaching, sensitivity to condensate-disrupting chemicals, and reversible
    droplet formation by purified components in vitro—the phase-separation hypothesis could not be confirmed
    or falsified.
  span: s:009
operator_interface:
  requires:
  - A multivalent component whose intrinsically disordered region mediates weak, reversible, concentration-dependent
    interactions
  - A measurable concentration threshold (saturation concentration) above which a dense phase spontaneously
    emerges
  - An orthogonal probe capable of distinguishing liquid-like reversible assemblies from irreversible
    aggregates (e.g., FRAP, chemical-disruption sensitivity)
  - A readout linking dense-phase formation to a functional output (e.g., selective concentration of a
    downstream component)
  produces:
  - A dense phase that selectively concentrates specific components from a surrounding dilute phase above
    a sharp concentration threshold
  - Switch-like, all-or-none assembly/disassembly behavior governed by proximity to the saturation concentration
  - A testable mechanistic link between component composition (e.g., specific amino-acid bias) and condensate
    formation
  conflicts_with:
  - Systems where assembly is driven by high-affinity stoichiometric binding rather than weak multivalency
  - Conditions where the dense phase is kinetically trapped as an irreversible aggregate rather than a
    reversible condensate
  - Environments where post-translational modifications or competing interactions override IDR-mediated
    multivalency
operator_card:
  operator_class: density_increment
  abstract_form: 'A multivalent component with compositionally biased disordered segments undergoes spontaneous,
    reversible concentration-driven phase separation above a saturation threshold, producing a dense phase
    that selectively concentrates specific partners from a dilute phase while excluding others.

    '
  before_state: 'A homogeneous dilute solution of multivalent components with compositionally biased disordered
    regions, distributed uniformly with no concentrated assemblies or compartmentalized sub-regions.

    '
  obstacle: 'A system exhibiting cooperative, all-or-none assembly of multiple components at specific
    sites, where the high local density cannot be explained by pairwise high-affinity binding alone, and
    no biophysical mechanism accounts for the switch-like threshold behavior or the selective concentration
    of specific partners.

    '
  transformation: 'The compositionally biased disordered regions of the multivalent component mediate
    weak, reversible, multivalent interactions that drive spontaneous phase separation when total concentration
    exceeds a saturation threshold C_sat. Above C_sat, a dense phase forms whose volume fraction scales
    as (C_tot − C_sat)/(C_dense − C_sat). The dense phase selectively incorporates specific partners via
    complementary multivalent interactions while excluding non-specific components, creating a compartmentalized
    microenvironment that concentrates functional machinery.

    '
  invariant_exploited: 'The conservation of total component mass across two coexisting phases (dilute
    and dense) at thermodynamic equilibrium, combined with the sharp phase boundary at C_sat, converts
    a continuous concentration variable into a binary (assembled vs. unassembled) output—a density increment
    that acts as a switch.

    '
  cost_paid: 'Requires maintaining total concentration above C_sat (energy or synthesis cost of component
    production); dense-phase formation reduces the effective free concentration of components available
    in the dilute phase (squelching); sensitivity to environmental conditions (salt, temperature, competitive
    binders) that shift C_sat; loss of spatial uniformity means components are unavailable for reactions
    outside condensate sites.

    '
  preconditions:
  - Component must possess intrinsically disordered regions capable of mediating weak, multivalent, reversible
    interactions
  - Component concentration must be tunable or locally enrichable above a saturation threshold
  - Specific amino-acid compositional bias (e.g., serine bias) must be present and necessary for multivalency
  - A measurable functional output must be linkable to dense-phase concentration (e.g., selective partner
    incorporation)
  failure_modes:
  - If the compositional bias is disrupted (e.g., serine-to-alanine mutation), phase separation is abolished
    entirely despite the component still being present
  - If environmental conditions (ionic strength, pH, competing interactors) shift C_sat above achievable
    concentrations, no dense phase forms
  - Hexanediol or similar disruptors that interfere with weak hydrophobic interactions dissolve the dense
    phase non-specifically, confounding attribution to phase separation alone
  - If the dense phase transitions kinetically to an irreversible aggregate, reversibility and selective
    concentration are lost
  - In vitro buffer conditions (e.g., PEG crowding agents) may not recapitulate the native environment,
    limiting extrapolation of in vitro droplet behavior to in vivo function
sources:
- id: PMC-6092193
  title: Coactivator condensation at super-enhancers links phase separation and gene control
  url: https://doi.org/10.1126/science.aar3958
solves:
- P-coactivator-condensation-at-super-enhancers-links-phase-
uses:
- intrinsically-disordered-region-multivalency
- liquid-liquid-phase-separation
- fluorescence-recovery-after-photobleaching
- hexanediol-sensitivity-assay
- crispr-endogenous-tagging
breaks_obstacle:
- phenomenological-description-without-biophysical-mechanism
- inability-to-distinguish-phase-separation-from-aggregation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bd9d592789d1
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 63.13
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The super-enhancer–enriched coactivators BRD4 and MED1 form nuclear puncta that exhibit properties of liquid-like condensates, and their intrinsically disordered regions (IDRs) can phase-separate in vitro and concentrate transcription apparatus, linking coactivator condensation directly to gene control. [s:002]
- **The Trick:** Rather than assuming phase separation, the authors test it tier by tier: live-cell puncta for endogenously tagged BRD4 and MED1, FRAP kinetics, sensitivity to the condensate-perturbing chemical 1,6-hexanediol, and purified IDR droplets that reversibly concentrate BRD4 and RNAPII from nuclear extract. [s:006][s:010][s:011][s:024]
- **Counterfactual:** If the conserved serine bias in the MED1 IDR were dispensable, the all-serine-to-alanine mutant would still form droplets and still concentrate transcription machinery, breaking the causal chain from IDR composition to condensate function to transcriptional output. [s:021][s:025]

## 1. What Was the Problem?

Super-enhancers (SEs) are clusters of enhancers that cooperatively assemble a high density of transcriptional apparatus to drive robust expression of genes with prominent roles in cell identity. [s:002] Enhancers are gene regulatory elements bound by transcription factors and other components of the transcription apparatus, and SEs are occupied by exceptionally high densities of that machinery, including the coactivators BRD4 and MED1. [s:004][s:006] DNA interaction data show that enhancer elements within the clusters are in close spatial proximity to each other and to the promoters of the genes they regulate, consistent with a dense assembly of transcriptional machinery at these sites. [s:004] This high-density assembly exhibits sharp transitions of formation and dissolution, forming as the consequence of a single nucleation event and collapsing when concentrated factors are depleted from chromatin or when nucleation sites are deleted. [s:004] Those cooperative properties led to the proposal that the assembly at active SEs is due to phase separation of enriched factors, but the proposal had no direct evidence behind it. [s:004][s:026] The problem was therefore to establish whether coactivators genuinely form condensates at SEs, and whether such condensates can compartmentalize and concentrate the transcription apparatus. [s:002][s:026]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was evidentiary, not conceptual: SEs and their components had been proposed to form phase-separated condensates, but with no direct evidence. [s:026] ChIP-seq occupancy and DNA interaction data described the dense assembly and its spatial clustering, but occupancy alone cannot distinguish a condensate from ordinary high-affinity binding at a cluster of enhancers. [s:004][s:008] Phase-separated biomolecular condensates such as the nucleolus, nuclear speckles, and stress granules are defined by dynamic and cooperative multivalent interactions among molecules, including those produced by certain intrinsically disordered regions of proteins, so demonstrating the phenomenon requires showing liquid-like behavior rather than mere co-localization. [s:003] The needed tests were therefore specific: liquid-like internal reorganization and rapid exchange kinetics, sensitivity to chemicals that perturb condensates, and the capacity of purified components to form reversible dense phases. [s:003][s:009][s:011] Without those measurements, the phase-separation model of SE assembly could not be separated from the prior proposal it was meant to explain. [s:004][s:026]

## 3. What Solution Worked

The authors combined in-cell biophysics with reconstituted biochemistry. Fixed-cell immunofluorescence against BRD4 and MED1 in murine embryonic stem cells (mESC) revealed nuclear puncta for both factors, and mESCs engineered with CRISPR/Cas9 to tag endogenous BRD4 and MED1 with mEGFP showed discrete nuclear puncta in live cells, with 1034 ± 130 (SEM) BRD4 and 983 ± 102 (SEM) MED1 puncta per nucleus. [s:006] BRD4 and MED1 puncta consistently overlapped DNA-FISH foci or nascent RNA-FISH foci for the Nanog locus and its super-enhancers, with fluorescence intensities most enriched at the center of FISH foci. [s:008] FRAP on endogenously tagged puncta showed recovery on a time-scale of seconds, with approximate apparent diffusion coefficients of 0.37 ± 0.13 μm²/s for mEGFP-BRD4 and 0.14 ± 0.04 μm²/s for mEGFP-MED1, values similar to previously described components of liquid-like condensates. [s:010] Treatment with 1,6-hexanediol reduced the number of BRD4 and MED1 puncta and reduced BRD4, MED1, and RNAPII occupancy at enhancers, most profoundly at super-enhancers. [s:011][s:012] In parallel, purified mEGFP-IDR fusion proteins BRD4-IDR and MED1-IDR formed phase-separated droplets in vitro, and MED1-IDR droplets incorporated BRD4 and RNAPII from a transcription-competent nuclear extract. [s:014][s:024]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Puncta are real and endogenous.** Fixed-cell IF with antibodies against BRD4 and MED1 in mESC revealed nuclear puncta, and CRISPR/Cas9 tagging of endogenous BRD4 and MED1 with mEGFP confirmed discrete puncta in live cells, quantified as 1034 ± 130 (SEM) BRD4 and 983 ± 102 (SEM) MED1 puncta per nucleus. [s:006]
2. **Puncta mark super-enhancers.** Co-localization of BRD4 or MED1 IF with DNA-FISH or nascent RNA-FISH for the Nanog locus and its super-enhancers showed consistent overlap, with average signal most enriched at the center of FISH foci (N=137 for BRD4 and N=125 for MED1 at DNA-FISH foci; N=121 for BRD4 and N=181 for MED1 at RNA-FISH foci). [s:008]
3. **Puncta behave like liquids.** FRAP on endogenously tagged mEGFP-BRD4 and mEGFP-MED1 puncta showed fluorescence recovery on a time-scale of seconds, with apparent diffusion coefficients of 0.37 ± 0.13 μm²/s and 0.14 ± 0.04 μm²/s; ATP depletion by glucose deprivation and oligomycin treatment altered recovery for both factors. [s:010]
4. **Puncta are condensate-sensitive.** 1,6-hexanediol, a compound known to disrupt liquid-like condensates putatively through disruption of hydrophobic interactions, reduced the number of BRD4 and MED1 puncta in live mESCs. [s:011]
5. **Occupancy loss is SE-selective.** ChIP-seq after 1,6-hexanediol treatment showed reductions in BRD4, MED1, and RNAPII at enhancers, with the most profound effects at super-enhancers; at the Klf4 super-enhancer BRD4 was reduced by 44%, MED1 by 80%, and RNAPII by 56%, and genome-wide reductions were substantially larger at SEs than typical enhancers, with BRD4 and MED1 losses positively correlated. [s:012]
6. **Condensate loss hurts transcription.** Reduction of BRD4 and MED1 occupancy at SEs was associated with loss of RNAPII occupancy across SE-associated gene bodies, and genes ranked by RNAPII loss were highly enriched for SE association. [s:013]
7. **IDRs are sufficient for droplets.** BRD4 and MED1 contain large IDRs sharing features with IDRs of known condensate-forming proteins, including high proline and glutamine content (BRD4), high serine content (MED1), and acidic and basic regions; purified mEGFP-BRD4-IDR and mEGFP-MED1-IDR turned solutions opaque with 10% PEG-8000 while mEGFP alone stayed clear, forming micron-sized spherical droplets that wetted the coverslip, with concentration-dependent size distributions down to 0.625 μM and reversibility to dilution and elevated salt. [s:014][s:015][s:016][s:017]
8. **Composition is required.** The MED1 IDR contains a striking compositional bias for serine that is conserved among vertebrates, and an all-serine-to-alanine mutant MED1-IDR was incapable of forming phase-separated droplets under conditions where wild type readily formed them. [s:021]
9. **Condensates concentrate transcription machinery.** MED1-IDR droplets incorporated mEGFP-fused BRD4-IDR but not mEGFP alone, incorporated 4 kDa dextrans fully, 10 kDa with less efficiency, and excluded 40 kDa dextrans, and in transcription-competent nuclear extract wild-type MED1-IDR (not the S-to-A mutant) formed droplets that enriched BRD4 and RPB1 dose-dependently while squelching transcription. [s:023][s:024][s:025]

## 5. Concrete Walkthrough / Core Equation

The paper reports that BRD4-IDR and MED1-IDR droplets form with concentration-dependent size distributions across 0.625 μM to 20 μM, and that pre-formed droplets are reduced in size and number upon dilution and further reduced at elevated salt, which is the behavior expected of a dense phase in equilibrium with a dilute phase at fixed saturation concentration. [s:015][s:017] A minimal deterministic partition model captures that behavior: with total concentration $C_{\text{tot}}$, saturation concentration $C_{\text{sat}}$, and dense-phase concentration $C_{\text{dense}}$, the dense-phase volume fraction is $\phi = (C_{\text{tot}} - C_{\text{sat}}) / (C_{\text{dense}} - C_{\text{sat}})$ for $C_{\text{tot}} > C_{\text{sat}}$ and $0$ otherwise. [d:toy_check] The toy numbers below are constructed for the algebra check only and are not measurements from the paper. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Constructed toy parameters (NOT paper measurements)
C_sat, C_dense = 2.0, 20.0
C_tot = np.array([0.625, 1.0, 2.0, 5.0, 10.0, 20.0])

# Piecewise dense-phase volume fraction
phi = np.where(C_tot > C_sat,
               (C_tot - C_sat) / (C_dense - C_sat),
               0.0)

# Below saturation: no dense phase
assert np.all(phi[:2] == 0.0), "no dense phase below C_sat"

# Exactly at saturation: dense fraction is zero
assert phi[2] == 0.0, "dense fraction zero at C_sat"

# At C_dense: dense phase fills the system
assert np.isclose(phi[-1], 1.0), "dense fraction is 1 at C_dense"

# Monotonic increase above saturation
assert np.all(np.diff(phi[2:]) > 0), "monotonic above C_sat"

# Dilution reduces dense fraction (paper's dilution behavior)
assert phi[3] < phi[4], "dilution reduces dense-phase fraction"

# Closed form check: phi = (C_tot - C_sat)/(C_dense - C_sat)
assert np.isclose(phi[4], (10.0 - 2.0) / (20.0 - 2.0)), "formula holds"

print("All assertions passed.")
```

## 6. Verification & Where It Breaks

The in-cell evidence is biophysical rather than structural: FRAP recovery on a time-scale of seconds and apparent diffusion coefficients of 0.37 ± 0.13 μm²/s (BRD4) and 0.14 ± 0.04 μm²/s (MED1) are compared against previously described components of liquid-like condensates, and ATP depletion by glucose deprivation and oligomycin altered recovery, so fluidity is ATP-sensitive rather than purely passive. [s:010] 1,6-hexanediol is described as a compound known to disrupt liquid-like condensates putatively through disruption of hydrophobic interactions, and the puncta-count reduction and SE-selective ChIP-seq losses are consistent with condensate disruption without excluding other targets of the compound. [s:011][s:012] The in vitro droplet assays depend on buffer conditions, since droplet formation used 10% PEG-8000 and droplet size distributions shifted toward smaller droplets with increasing NaCl from 50 mM to 350 mM or in 10% 1,6-hexanediol, indicating that a variety of molecular interactions contribute to droplet formation. [s:014][s:016] The optoIDR result showing MED1-IDR participates in phase separation in cells relies on a blue-light-inducible increase in local IDR concentration via a Cry2-mCherry fusion, which is a manipulated concentration regime rather than the native SE context. [s:019] The serine-to-alanine mutant establishes that the conserved serine bias is necessary for droplet formation in the assay tested, and the client-selectivity and squelching results show MED1-IDR droplets can incorporate BRD4 and RPB1 and squelch transcription in extract, but the exact client-scaffold relationship between master transcription factors, coactivators, and RNAPII at SEs remains an open question. [s:021][s:024][s:025][s:027]
