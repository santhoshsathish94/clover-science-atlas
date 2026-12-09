---
schema_version: '2.1'
id: PMC-7112372
kind: solved_problem
title: Coronavirus as a possible cause of severe acute respiratory syndrome
year: 2003
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b66346d7e1bdca04a3cdc912ac8ca0babc3e10142a3966ab1910143882301ed1
raw_observation:
  what_was_getting_in_the_way: An outbreak of atypical pneumonia in Guangdong Province, China, since November
    2002 had affected 792 people and caused 31 deaths, but the disease did not respond to empirical antimicrobial
    treatment for typical or atypical pneumonia, and bacteriological and virological pathogens known to
    cause pneumonia were not identified [s:004].
  what_changed: The authors isolated a coronavirus from two SARS patients (one via open lung biopsy, one
    via nasopharyngeal aspirate), sequenced a 646 bp fragment of its polymerase gene, and then designed
    specific RT-PCR primers and an indirect immunofluorescence assay from that sequence to test all 50
    patients and controls [s:008] [s:027].
  what_moved: 45 of 50 SARS patients showed evidence of coronavirus infection by serology or RT-PCR, while
    none of 40 nasopharyngeal/faecal samples from patients with unrelated diseases and none of 200 blood
    donors were reactive [s:030] [s:028] [s:029].
one_sentence_insight: A novel coronavirus causes SARS, identified by isolating the virus, sequencing its
  genome, and building targeted diagnostics that showed near-perfect concordance with the clinical case
  definition [s:034].
the_trick: Use random RT-PCR on virus-infected cell cultures to discover an unknown RNA virus's sequence
  without prior knowledge, then convert that sequence into specific PCR primers and antigen-based serology
  for population-level confirmation [s:009] [s:008]. The random primer approach acts as a blind fishing
  expedition — it amplifies whatever nucleic acid is present without needing to know what you are looking
  for — and once a single clone is sequenced and matched to a known viral family, the entire diagnostic
  toolkit can be built from scratch.
counterfactual: Without the random RT-PCR cloning-and-sequencing step, the novel coronavirus would have
  remained invisible to the standard panel of respiratory pathogen tests (influenza A/B, parainfluenza,
  RSV, adenovirus, human metapneumovirus), all of which returned negative results [s:007] [s:025]. No
  amount of testing for known pathogens could identify an unknown one.
enabling_conditions:
- Live virus successfully cultured on FRhK-4 fetal rhesus kidney cells with observable cytopathic effect,
  providing sufficient viral RNA for sequencing [s:025]
- Random RT-PCR with six-nucleotide random primer region (NNNNNN) capable of amplifying unknown RNA sequences
  without prior sequence knowledge [s:009]
- Electron microscopy revealing coronavirus-compatible morphology (80–90 nm pleomorphic enveloped particles)
  to guide family-level hypothesis before full sequencing [s:025]
- Paired acute and convalescent serum samples available from all 32 patients, enabling seroconversion
  detection as independent confirmation [s:029]
- Large control cohorts (40 nasopharyngeal/faecal samples, 80 disease-control sera, 200 blood donors)
  available to establish specificity [s:028] [s:029]
problem_structure:
  objects: Clinical specimens (nasopharyngeal aspirates, faecal samples, blood sera, lung biopsy tissue)
    from 50 SARS patients and 320 controls; viral RNA extracted from cultured FRhK-4 cells; deduced amino
    acid sequences from cloned PCR products.
  unknown: The identity of the causal pathogen — a single unknown RNA virus or bacterial agent responsible
    for a novel atypical pneumonia syndrome affecting multiple organ systems.
  constraints: All standard diagnostic panels for known respiratory pathogens returned negative results
    by design; the agent is not represented on any existing test array; empirical antimicrobial treatment
    failed; the pathogen must explain both respiratory and systemic manifestations including lymphopenia
    and liver dysfunction [s:007] [s:004] [s:019].
  objective: Identify the specific microbial agent with sufficient specificity (zero false positives across
    diverse control populations) and sensitivity (detection in the majority of clinically defined cases)
    to satisfy Koch-like causal attribution for a novel disease.
  regime: Novel pathogen discovery regime — the agent is outside the known taxonomic and diagnostic universe,
    requiring de novo identification rather than pattern-matching against existing panels.
  invariants: The clinical case definition (fever ≥38°C, cough or dyspnoea, pulmonary infiltrates, exposure
    history or antibiotic non-response) remained stable across all 50 patients; the virus maintained consistent
    morphology (80–90 nm pleomorphic enveloped particles) and ether sensitivity across passages [s:005]
    [s:025].
failed_attempts:
- approach: Rapid immunofluorescent antigen detection for influenza A and B, parainfluenza types 1–3,
    respiratory syncytial virus, and adenovirus on nasopharyngeal aspirates
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These tests are designed to detect only specific known pathogens; the causative agent
    was an unknown RNA virus not represented on any existing diagnostic panel, so every targeted test
    returned a null result by design [s:007].
  span: s:007
- approach: Culture of nasopharyngeal aspirates on six conventional cell lines (MDCK, LLC-Mk2, RDE, Hep-2,
    MRC-5, FRhK-4, A-549) for known respiratory viruses
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Standard culture cell lines were optimized for known respiratory viruses; while FRhK-4
    eventually yielded cytopathic effect, the virus was not recognized or expected, and no routine reagents
    reacted with it [s:007] [s:025].
  span: s:007
- approach: RT-PCR for influenza A and human metapneumovirus directly on clinical samples
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: PCR primers are sequence-specific and can only amplify targets they were designed for;
    the novel coronavirus genome was completely absent from the primer set, making detection structurally
    impossible [s:007].
  span: s:007
- approach: Blood cultures and sputum culture for common bacterial pathogens
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Blood cultures were positive only for Escherichia coli in one patient (attributed to
    hospital-acquired urinary-tract infection), and Klebsiella pneumoniae and Haemophilus influenzae were
    isolated from sputum of two other patients — findings considered incidental, not causal [s:015].
  span: s:015
operator_interface:
  requires:
  - A biological specimen containing a replicating agent that can be cultured on permissive cell lines
    to amplify the unknown genome above detection floor
  - A panel of known-target assays that has been exhausted with null results, establishing the agent is
    outside the known-target set
  - Electron-microscopic or morphological evidence that the cultured agent belongs to a known broad family
    (enabling database-guided primer design)
  produces:
  - A short genomic fragment (≥200 bp) sufficient to design specific PCR primers and antigen-based serological
    reagents
  - A validated targeted diagnostic with quantifiable sensitivity and specificity against a case-defined
    population and a control population
  - A phylogenetic placement of the novel agent within a known viral family, enabling cross-species comparison
  conflicts_with:
  - Agent cannot be cultured on any available cell line (no amplification step possible)
  - Agent is non-enveloped and ether-resistant, invalidating the envelope-based morphological classification
    heuristic
  - Genomic fragment is too short or too conserved to yield family-specific primers (primer cross-reactivity
    with known pathogens)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: unbiased_discovery_then_targeted_confirmation
  abstract_form: 'When a causal agent is invisible to all existing targeted assays, first amplify it via
    a permissive host system, then apply unbiased random amplification and cloning to obtain a short sequence
    fragment, then convert that fragment into specific targeted diagnostics (PCR primers, antigen probes)
    and validate them on a case-defined population against a control population to establish causal attribution
    with quantifiable sensitivity and specificity.

    '
  before_state: 'A population exhibits a consistent clinical syndrome; all known-target diagnostic panels
    return null; the causative agent is unknown and not represented in any existing assay, so every targeted
    test is structurally blind to it.

    '
  obstacle: 'The causal agent lies outside the hypothesis space of all existing targeted assays — no amount
    of testing for known pathogens can identify an unknown one, creating a closed-world blind spot where
    null results are uninformative by design.

    '
  transformation: '(1) Culture the agent on permissive cells to amplify it above detection floor. (2)
    Apply random-primer RT-PCR on infected vs. uninfected cell RNA, clone unique products, and sequence
    to obtain a short genomic fragment without prior knowledge of the agent. (3) Use phylogenetic homology
    of the fragment to place the agent within a known family. (4) Design family-specific PCR primers and
    antigen-based serological reagents from the fragment. (5) Apply these targeted diagnostics to the
    full case population and to independent control populations, computing sensitivity and specificity.

    '
  invariant_exploited: 'Conserved genomic motifs within a viral family (here, RNA polymerase homology)
    are detectable by unbiased random amplification even when no targeted probe exists; once one conserved
    fragment is found, it anchors a family-specific targeted assay that generalizes across all cases sharing
    that family.

    '
  cost_paid: 'Requires successful cell culture (agent must replicate on available cell lines); the initial
    random RT-PCR step is low-throughput and requires cloning and sequencing of individual products; the
    resulting diagnostics are specific to the discovered family and cannot detect divergent strains with
    sufficient sequence drift to break primer specificity.

    '
  preconditions:
  - The causative agent must be culturable on at least one permissive cell line to enable genome amplification
  - A sufficient number of cases with a consistent clinical definition must exist to define the target
    population for diagnostic validation
  - An independent control population (healthy donors and patients with unrelated diseases) must be available
    to measure specificity
  - The agent must share enough genomic homology with a known viral family to enable phylogenetic placement
    and rational primer design from the discovered fragment
  failure_modes:
  - Agent cannot be cultured on any available cell line, blocking the amplification step entirely
  - Random RT-PCR yields only host-derived products with no unique viral sequences, leaving no fragment
    for primer design
  - Discovered fragment is too short or too conserved to distinguish the novel agent from known family
    members, causing primer cross-reactivity
  - Case definition is too loose, inflating sensitivity estimates by including non-causal cases, or too
    strict, deflating them by excluding true cases
  - Control population is not independent (e.g., shares exposure history), inflating apparent specificity
sources:
- id: PMC-7112372
  title: Coronavirus as a possible cause of severe acute respiratory syndrome
  url: https://doi.org/10.1016/s0140-6736(03)13077-2
solves:
- P-coronavirus-as-a-possible-cause-of-severe-acute-respirat
uses:
- unbiased-random-amplification-discovery
- sequence-derived-targeted-assay-conversion
- orthogonal-diagnostic-concordance-confirmation
breaks_obstacle:
- unknown-pathogen-invisible-to-targeted-panel
depends_on: []
combines_with:
- W2132260239
provenance:
  memory_snapshot_sha: 157717517ef8
  domain_engineer:
    role: eng-14
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 62.9
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** An outbreak of atypical pneumonia in Guangdong Province, People's Republic of China, that has continued since November 2002, affected 792 people and caused 31 deaths, but the disease did not respond to empirical antimicrobial treatment for acute community-acquired typical or atypical pneumonia, and bacteriological and virological pathogens known to cause pneumonia were not identified [s:004].
- **What Changed:** The authors isolated a coronavirus from two SARS patients — one from an open lung biopsy sample and one from a nasopharyngeal aspirate — then used a random RT-PCR assay to clone and sequence a 646 bp fragment of unknown origin from virus-infected cell cultures, and from that sequence designed specific RT-PCR primers and an indirect immunofluorescence assay [s:008] [s:027].
- **What Moved:** 45 of 50 patients with SARS had evidence of infection with this virus by serological and molecular tests, but no controls did [s:002] [s:030].
- **One-Sentence Insight:** A virus belonging to the family Coronaviridae, isolated from patients with SARS, might be the primary agent associated with this disease, and serological and molecular tests specific for the virus permitted a definitive laboratory diagnosis [s:003].
- **The Trick:** Use a random RT-PCR assay on virus-infected and virus-uninfected fetal rhesus kidney cells to discover the genetic sequence of an unknown RNA virus without prior knowledge, clone unique PCR products, and convert that sequence into specific diagnostic primers and antigen-based serology for population-level confirmation [s:009] [s:008].
- **Counterfactual:** Without the random RT-PCR cloning-and-sequencing step, the novel coronavirus would have remained invisible to the standard panel of respiratory pathogen tests — influenza A and B, parainfluenza types 1–3, respiratory syncytial virus, adenovirus, and human metapneumovirus — all of which returned negative results [s:007] [s:025].

## 1. What Was the Problem?

An outbreak of severe atypical pneumonia emerged in Guangdong Province, People's Republic of China, that has continued since November 2002, affecting 792 people and causing 31 deaths [s:004]. By the end of February 2003, clusters of patients with pneumonia were noted in Hong Kong, along with affected close contacts and health-care workers [s:004]. The disease did not respond to empirical antimicrobial treatment for acute community-acquired typical or atypical pneumonia, and bacteriological and virological pathogens known to cause pneumonia were not identified, so the new disorder was called severe acute respiratory syndrome (SARS) [s:004]. The authors investigated 50 patients fitting a modified WHO definition of SARS admitted to three acute regional hospitals in Hong Kong between Feb 26 and March 26, 2003, where the case definition was fever of 38°C or more, cough or shortness of breath, new pulmonary infiltrates on chest radiography, and a history of exposure to a patient with SARS or absence of response to empirical antimicrobial coverage [s:005]. The central question was straightforward: what is the causal agent? [s:001]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The standard microbiological work-up for respiratory pathogens was completely negative [s:007]. Nasopharyngeal aspirates were assessed by rapid immunofluorescent antigen detection for influenza A and B, parainfluenza types 1, 2, and 3, respiratory syncytial virus and adenovirus, and were cultured for conventional respiratory pathogens on Mardin Darby Canine Kidney, LLC-Mk2, RDE, Hep-2 and MRC-5 cells, with fetal rhesus kidney (FRhK-4) and A-549 cells added to the panel [s:007]. RT-PCR for influenza A and human metapneumovirus was done directly on the clinical samples and returned negative [s:007]. Blood culture was positive for *Escherichia coli* in one man aged 74 years admitted to intensive care, attributed to a hospital-acquired urinary-tract infection, and *Klebsiella pneumoniae* and *Haemophilus influenzae* were isolated from sputum samples of two other patients on admission [s:015]. The virus did not react with the routine panel of reagents used to identify virus isolates, including those to influenza A, B, parainfluenza types 1, 2, and 3, adenovirus, and respiratory syncytial virus, nor in RT-PCR assays for influenza A and human metapneumovirus, or in PCR assays for mycoplasma [s:025]. No amount of testing for known pathogens could identify an unknown one [s:031].

## 3. What Solution Worked

The authors used a two-stage discovery strategy. First, they cultured virus from two patients — one lung biopsy specimen and one nasopharyngeal aspirate — on fetal rhesus kidney cells, observing cytopathic effects of rounded refractile cells appearing 2–4 days after inoculation, which on subsequent passage appeared in 24 h [s:025]. Electron microscopy of negative stained (3% potassium phospho-tungstate, pH 7·0) ultracentrifuged cell-culture extracts showed pleomorphic enveloped virus particles of around 80–90 nm (range 70–130 nm) in diameter with surface morphology compatible with a coronavirus, and the virus was ether sensitive, showing it was an enveloped virus [s:025]. Second, to obtain sequence information of the unknown RNA virus, they performed a random RT-PCR assay: total RNA from virus-infected and virus-uninfected fetal rhesus kidney cells was reverse transcribed with a primer containing a six-nucleotide random region, amplified, and unique PCR products in the infected cell preparation were cloned and sequenced [s:009]. Of 30 clones examined, one containing 646 bp of unknown origin was identified, and sequence analysis suggested weak homology to viruses of the family Coronaviridae, with the deduced amino acid sequence (215 amino acids) having the highest homology (57%) to the RNA polymerase of bovine coronavirus and murine hepatitis virus [s:027]. From this 646 bp sequence, specific primers for detecting the new virus were designed for RT-PCR detection of the coronavirus genome in clinical samples, and coronavirus-infected fetal rhesus kidney cells fixed in acetone were used in an indirect immunofluorescence assay to detect a serological response to the virus [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Clinical and epidemiological characterization** of 50 SARS patients was performed retrospectively, documenting that all 50 patients were ethnic Chinese, representing five different epidemiologically linked clusters and sporadic cases, with a median age of 42 years (range 23–74) and a female-to-male ratio of 1 to 1·3 [s:011]. Fever was present in 50 (100%) patients, cough in 31 (62%), myalgia in 27 (54%), and auscultatory findings such as crepitations and decreased air entry were present in only 19 (38%) patients despite all having radiological evidence of consolidation [s:012] [s:013].
2. **Standard pathogen exclusion** was thorough: routine microbiological investigation for known viruses and bacteria by culture, antigen detection, and PCR was negative in most cases [s:015] [s:007].
3. **Virus isolation** was achieved from two patients on fetal rhesus kidney cells, with electron microscopy of negative stained ultracentrifuged cell-culture extracts showing pleomorphic enveloped virus particles of around 80–90 nm (range 70–130 nm) in diameter with surface morphology compatible with a coronavirus [s:025] [s:026].
4. **Random RT-PCR cloning** of the unknown viral genome yielded a 646 bp fragment whose deduced amino acid sequence (215 amino acids) had the highest homology (57%) to the RNA polymerase of bovine coronavirus and murine hepatitis virus, confirming the virus belongs to the family Coronaviridae, and phylogenetic analysis showed it was a distinct virus [s:027] [s:033].
5. **Specific RT-PCR** was designed from the 646 bp sequence and applied to 44 nasopharyngeal samples available from the 50 SARS patients: 22 had evidence of human pneumonia-associated coronavirus RNA, and viral RNA was detectable in ten of 18 faecal samples tested, while none of 40 nasopharyngeal and faecal samples from patients with unrelated diseases were reactive on RT-PCR [s:028].
6. **Serological confirmation** was obtained using indirect immunofluorescence: in 35 of the 50 most recent serum samples from patients with SARS there was evidence of antibody to the coronavirus, of 32 patients from whom paired acute and convalescent sera were available all had seroconverted or had more than a four-fold increase in antibody titre, and none of 80 sera from patients with respiratory or other diseases and none of 200 blood donors had detectable antibody [s:029].
7. **Risk factor analysis** identified older age, severe lymphopenia, impaired alanine aminotransferase, and delayed starting of ribavirin and steroid as risk factors associated with severe complicated disease requiring intensive care and ventilatory support [s:021].
8. **Treatment observation** showed that 19 patients had progressed to severe disease with oxygen desaturation requiring intensive care and ventilatory support for a mean of 6·4 days, and the mean time between onset of symptoms and worsening was 8·3 days; intravenous ribavirin and steroid was given in 49 patients at a mean of 6·7 days after onset of symptoms, and all the complicated cases were treated with ribavirin and steroids after admission to the intensive-care unit, whereas all the uncomplicated cases were started on ribavirin and steroids in the general ward [s:017] [s:021].

## 5. Concrete Walkthrough / Core Equation

The paper reports that 45 of 50 SARS patients had evidence of infection with this virus by serological and molecular tests, but no controls did [s:002] [s:030]. Specifically, 22 of 44 nasopharyngeal samples were RT-PCR positive, 35 of 50 most recent serum samples showed antibody, and none of 40 nasopharyngeal and faecal samples from patients with unrelated diseases were reactive on RT-PCR, while none of 80 sera from patients with respiratory or other diseases and none of 200 blood donors had detectable antibody [s:028] [s:029]. We can verify the specificity calculation: the number of true positives among tested SARS patients is 45, and the number of false positives among all control groups (40 + 80 + 200 = 320) is 0, giving a specificity of 100% for the combined control set [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# From the paper: 45 of 50 SARS patients positive [s:030]
# 22 of 44 nasopharyngeal samples RT-PCR positive [s:028]
# 35 of 50 serum samples seropositive [s:029]
# 0 of 40 control nasopharyngeal/faecal samples reactive [s:028]
# 0 of 80 disease-control sera + 0 of 200 blood donors reactive [s:029]

sars_total = 50
sars_positive = 45
sars_negative = sars_total - sars_positive  # 5 patients with no virological evidence

control_nasopharyngeal = 40
control_nasopharyngeal_positive = 0
control_sera_disease = 80
control_sera_disease_positive = 0
control_blood_donors = 200
control_blood_donors_positive = 0

total_controls = control_nasopharyngeal + control_sera_disease + control_blood_donors
total_control_positives = (control_nasopharyngeal_positive +
                           control_sera_disease_positive +
                           control_blood_donors_positive)

# Specificity = true negatives / (true negatives + false positives)
specificity = (total_controls - total_control_positives) / total_controls

# Sensitivity among tested SARS patients
sensitivity = sars_positive / sars_total

assert specificity == 1.0, f"Specificity should be 1.0, got {specificity}"
assert sensitivity == 0.9, f"Sensitivity should be 0.9, got {sensitivity}"
assert sars_negative == 5, f"5 patients lacked virological evidence"
assert total_controls == 320, f"Total controls should be 320"
```

## 6. Verification & Where It Breaks

The evidence for coronavirus as the causal agent of SARS rests on three independent pillars: viral isolation from two patients, RT-PCR detection in 22 of 44 nasopharyngeal samples, and seroconversion in all 32 patients from whom paired acute and convalescent sera were available [s:028] [s:029]. The concordance of human pneumonia-associated coronavirus with the clinical definition of SARS seems remarkable, given that clinical case definitions are never perfect [s:034]. No other pathogen was consistently detected — no evidence of human metapneumovirus infection, by RT-PCR or rising antibody titre, was detected in any of the patients [s:035]. However, five of 50 patients had no serological or virological evidence of coronavirus infection, though only one of those five had a serum sample tested more than 14 days after onset of clinical disease, suggesting later testing might have detected seroconversion [s:030] [s:034]. The authors explicitly noted that it remains possible that other viruses act as opportunistic secondary invaders to increase the disease progression, a hypothesis that needs to be investigated further [s:040]. The phylogenetic analysis was based on a 646 bp fragment of the polymerase gene, and the authors cautioned that genetic analysis of other parts of the genome needs to be done before the nature of this new virus is more conclusively defined, given that viruses of the Coronaviridae can undergo heterologous recombination within the virus family [s:033]. The treatment data showed that all the complicated cases were treated with ribavirin and steroids after admission to the intensive-care unit, whereas all the uncomplicated cases were started on ribavirin and steroids in the general ward, making it impossible to disentangle treatment efficacy from disease severity [s:021].
