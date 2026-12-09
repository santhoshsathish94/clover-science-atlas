---
schema_version: '2.1'
id: PMC-6323926
kind: solved_problem
title: 'iProX: an integrated proteome resource'
year: 2018
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: f7ddab15692f818bec4be439f8a9e5ae6ae624891aaf0eefecadcf1cd61c7f59
one_sentence_insight: iProX solves proteomics big-data sharing by decoupling centralized
  metadata search from distributed raw-data storage across a hyper-converged four-site
  architecture.
the_trick: The platform separates metadata centralization (via ProteomeCentral with
  standardized ontologies) from raw-data distribution (residing in geographically
  dispersed repositories), so no single site must store or serve all petabytes. High-speed
  Aspera-based transfer with resumable sessions handles individual files exceeding
  140 GB, while hyper-converged virtualization integrates compute, storage, and networking
  into a scale-out resource pool that replicates data to three offsite backups within
  24 hours.
counterfactual: Without distributed storage and hyper-converged virtualization, the
  46 TB across 417 datasets—with individual experiments exceeding 100 GB—would overwhelm
  any single-site infrastructure, making long-term secure public sharing infeasible.
  Without Aspera's resumable high-speed protocol, uploading multi-gigabyte raw MS
  files over standard web protocols would be impractical and error-prone.
enabling_conditions:
- Hyper-converged infrastructure integrating server, storage, and network virtualization
  into a unified scale-out resource pool
- Aspera-based high-speed transfer protocol supporting resumable uploads with virtually
  no file-size restriction
- Four-site geographic distribution (Beijing main plus three offsite backups) with
  24-hour replication and global load-balanced downloads
- Standardized metadata collection using controlled vocabularies from Ontology Lookup
  Service (OLS)
- Dual submission workflows (Complete and Partial) accommodating both standard and
  non-standard data formats
- ProteomeXchange consortium guidelines providing a shared framework for metadata
  exchange and identifier assignment
problem_structure:
  objects: Raw mass-spectrometry proteomics datasets (individual files up to 142 GB,
    experiments up to hundreds of GB), standardized metadata records with ontology-annotated
    terms, and submission workflows linking data to public/private access controls.
  unknown: The optimal architecture for centralized metadata indexing combined with
    distributed raw-data storage that scales to petabyte volumes while guaranteeing
    data security, high availability, and searchable reuse.
  constraints: Individual proteomics experiments generate hundreds of MS files totaling
    tens to hundreds of GB; network bandwidth at typical lab sites (~45 Mbps) limits
    upload throughput; data must be replicated across geographically separated sites
    within 24 hours; metadata must conform to PX consortium controlled vocabularies;
    private datasets carry fixed sharing-window validity periods.
  objective: Maximize the volume of proteomics data that can be securely stored, efficiently
    transferred, reliably replicated, and effectively searched and reused by the global
    research community.
  regime: Petabyte-scale data accumulation regime where individual datasets exceed
    100 GB and total repository volume reaches tens of terabytes, far beyond single-site
    storage and standard-protocol transfer capabilities.
  invariants: Every dataset receives both an iProX identifier (IPX) and a PX identifier
    (PXD); metadata is always centrally indexed regardless of where raw data resides;
    all four deployment sites provide simultaneous download service; datasets are
    locked upon submission and curator-verified within 24 hours.
failed_attempts:
- approach: Single-site centralized data repository (e.g., early PRIDE, MassIVE, jPOST
    architectures)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: A single-site architecture could not guarantee long-term data security
    or high availability as data volumes grew; any hardware failure or network outage
    would disrupt service and risk data loss, and the sheer scale of data creation
    exposed infrastructure limitations that a monolithic deployment could not absorb.
  span: s:020
- approach: Standard web-protocol upload for large raw MS data files
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Uploading very large files (e.g., 142.1 GB single files) over standard
    web protocols was impractical, and no existing system provided reliable, resumable,
    high-speed transfer for the multi-gigabyte files common in proteomics, causing
    transfers to fail or stall at scale.
  span: s:017
- approach: Fragmented repository landscape with separate platforms for different
    data types (PRIDE/MassIVE/jPOST for tandem MS, PASSEL/Panorama Public for targeted
    proteomics)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The existing repositories primarily supported tandem MS data submission
    while targeted proteomics data went to separate platforms, leaving a fragmented
    landscape with no unified system for comprehensive proteomics data sharing and
    standardized metadata search.
  span: s:005
- approach: Non-standardized metadata collection without controlled vocabularies
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without standardized metadata collection using controlled vocabularies
    and ontologies, searching and reusing published proteomic datasets remained difficult
    because queries with particular terms would not reliably retrieve all relevant
    data across heterogeneous submissions.
  span: s:015
operator_interface:
  requires:
  - A heterogeneous collection of large binary artifacts (each potentially exceeding
    single-node storage or bandwidth limits) that must be made publicly searchable
    and retrievable
  - A standardized controlled-vocabulary metadata schema to enable cross-dataset querying
  - A distributed multi-site deployment topology with replication bandwidth sufficient
    for 24-hour synchronization
  produces:
  - A unified queryable metadata index over globally distributed raw-data stores,
    with dual-identifier assignment (local + consortium) for cross-repository interoperability
  - Guaranteed high-availability read access via global load balancing across N geographically
    dispersed sites
  - Resumable, protocol-optimized transfer of arbitrarily large files without single-site
    bandwidth saturation
  conflicts_with:
  - Single-site infrastructure where any hardware or network failure causes total
    service disruption
  - Submission workflows requiring real-time interactive analysis of raw data (the
    platform is archival, not computational)
  - Data formats outside the consortium-standard schema, which degrade to download-only
    partial submission with no browsable metadata
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a heterogeneous large-scale data-sharing problem to a two-tier
    architecture that decouples centralized metadata indexing from distributed raw-data
    storage, connected by a standardized controlled-vocabulary interface and a high-throughput
    resumable transfer protocol, with multi-site replication ensuring availability.

    '
  before_state: 'A growing collection of very large data artifacts (individual items
    ranging from gigabytes to hundreds of gigabytes, total volume in tens of terabytes)
    produced by heterogeneous sources, with no unified submission workflow, fragmented
    metadata across incompatible schemas, and no infrastructure capable of sustained
    high-volume transfer or fault-tolerant long-term storage.

    '
  obstacle: 'Single-site infrastructure cannot absorb the aggregate volume or guarantee
    availability under hardware/network failure; standard web transfer protocols cannot
    sustainably move multi-gigabyte files; and heterogeneous metadata schemas prevent
    cross-dataset discovery and reuse.

    '
  transformation: '(1) Integrate compute, storage, and network virtualization into
    a hyper-converged distributed resource pool (scale-out design). (2) Decouple metadata
    centralization (controlled-vocabulary index with ontology-anchored queries) from
    raw-data distribution (multi-site replicated stores). (3) Insert a protocol-optimized
    high-speed transfer layer (resumable, bandwidth-adaptive) between submitters and
    the distributed store. (4) Apply a dual-submission workflow (complete vs. partial)
    with automated curation and dual-identifier assignment to unify heterogeneous
    inputs under one interface.

    '
  invariant_exploited: 'Separability of metadata (small, structured, queryable) from
    raw payload (large, unstructured, archival): the metadata index is O(vocabulary
    × dataset) while raw data is O(volume), so centralizing only the metadata tier
    keeps the queryable layer tractable while distributing the volume tier horizontally.

    '
  cost_paid: '24-hour replication latency for new data across all backup sites; mandatory
    conformance to consortium-standard file formats for full browsability (non-conforming
    data degrades to download-only); fixed-duration validity windows for private sharing
    URLs; single primary submission site remains a write-side single point of failure
    despite distributed read-side redundancy.

    '
  preconditions:
  - Existence of a consortium-level metadata standard with controlled vocabularies
    and ontologies (e.g., community-curated term sets)
  - Network infrastructure supporting high-throughput, resumable, bandwidth-adaptive
    file transfer protocols
  - Multi-site deployment with sufficient inter-site bandwidth for 24-hour full replication
  - A hyper-converged or equivalently elastic infrastructure capable of horizontal
    scale-out
  failure_modes:
  - Resource pool reaches expansion limit, degrading performance under continued volume
    growth
  - Primary submission site failure blocks all new submissions despite distributed
    backup read availability
  - Private sharing URL expiration before peer review completion causes access loss
    for intended recipients
  - Non-standard data formats bypass metadata indexing, creating undiscoverable data
    silos within the platform
sources:
- id: PMC-6323926
  title: 'iProX: an integrated proteome resource'
  url: https://doi.org/10.1093/nar/gky869
solves:
- P-iprox-an-integrated-proteome-resource
uses:
- hyperconverged-resource-pooling
breaks_obstacle:
- single-site-infrastructure-overload
- large-file-transfer-bottleneck
- metadata-fragmentation-across-repositories
depends_on:
- id: ARXIV-1812.10647
  span: s:004
- id: ARXIV-0706.0687
  span: s:015
- id: W1969360633
  span: s:003
- id: PMC-4506746
  span: s:015
- id: PMC-5431875
  span: s:015
- id: PMC-4159666
  span: s:003
combines_with:
- PMC-5210571
provenance:
  memory_snapshot_sha: 4e540d7b6378
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 65.75
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** iProX solves the proteomics big-data sharing bottleneck by implementing a "physical centralized and distributed shared" platform built on a hyper-converged architecture with high scalability, enabling efficient collection and sharing of raw MS data and standardized metadata worldwide [s:023][s:024].
- **The Trick:** The platform decouples metadata centralization from raw-data distribution—centralized metadata search via ProteomeCentral while raw data resides in distributed repositories—combined with Aspera-based high-speed transfer that sustained continuous uploading of ~1.9 TB over 96 hours at 45 Mbps bandwidth [s:005][s:017].
- **Counterfactual:** Without distributed storage and hyper-converged virtualization, the 46 TB of data across 417 datasets submitted by July 2018—with individual experiments exceeding 100 GB—would overwhelm any single-site infrastructure, making long-term secure public sharing infeasible [s:010][s:020].

## 1. What Was the Problem?

The rapid development of proteomics has produced massive volumes of data, with hundreds of MS raw data files generated in a single experiment and individual datasets ranging from several to hundreds of gigabytes [s:023][s:010]. With the accumulation of these massive datasets, requirements for network bandwidth and storage have rapidly increased, creating a critical bottleneck for open data sharing [s:023]. The challenges to rapid proteomic data release were divided into three categories: technical, infrastructural, and policy, as identified at the 2008 International Summit on Proteomics Data Release and Sharing Policy [s:004]. China's proteomics research, particularly the Chinese Human Proteome Project (CNHPP) focusing on the ten most prevalent cancers, had achieved fast proteome sequencing and produced large-scale datasets of several human tissues and body fluids, but lacked a dedicated public platform for open access worldwide [s:006]. A unified repository was needed to collect and share raw data, analysis results, and standardized metadata obtained from proteomics experiments, supporting both public and private submission modes with eventual open access [s:006][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The ProteomeXchange (PX) consortium had already established a mode of centralized metadata and distributed raw data management, but the sheer scale of data creation exposed infrastructure limitations [s:002][s:023]. Existing repositories like PRIDE archive, MassIVE, and jPOST primarily supported tandem MS data submission, while targeted proteomics data went to PASSEL and Panorama Public, leaving a fragmented landscape [s:005]. The technical bottleneck was network data transmission: uploading very large files (e.g., 142.1 GB single files) over standard web protocols was impractical, and no system provided reliable, resumable, high-speed transfer for the multi-gigabyte files common in proteomics [s:017][s:023]. Additionally, a single-site architecture could not guarantee long-term data security or high availability—any hardware failure or network outage would disrupt service and risk data loss [s:020][s:022]. Without standardized metadata collection using controlled vocabularies and ontologies, searching and reusing published proteomic datasets remained difficult [s:015].

## 3. What Solution Worked

iProX was built as a public platform implementing the PX consortium's data sharing guidelines, with a hyper-converged architecture integrating server, storage, and network virtualization into a unified resource pool [s:007][s:020]. The platform supports two submission workflows: "Complete submission" with community-standard file formats (mzTab, mzIdenML, peak files, prideXML) browsable through the web interface, and "Partial submission" for non-standard formats available for download only [s:013][s:016]. Data transfer uses both web-based upload for small files and Aspera-based transfer for large files, with virtually no restriction on file size or number [s:017]. The system deploys across four sites—the main site at the National Center for Protein Sciences (Beijing) and three offsite backups in Beijing (Northern China), Shanghai (Eastern China), and Changsha (Southern China)—with newly submitted data transformed to all three deployments within 24 hours [s:022]. Standardized metadata is collected using controlled vocabularies from the Ontology Lookup Service (OLS), including NCBITAXON, DOID, BTO, CL, PRIDE CV, PSI-MS CV, MOD, and SEP ontologies [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Hyper-converged infrastructure deployment:** The platform integrates computing, storage, and network virtualization into a unified resource pool with distributed scale-out design, ensuring continuous service and localizable backup for data security [s:020][s:021].
2. **Four-site distributed architecture:** The main submission site at Beijing is complemented by three offsite backup deployments, with data replicated within 24 hours and all four sites providing simultaneous download service via global load balancing [s:022].
3. **High-speed Aspera transfer protocol:** Multi-person data transmission tests demonstrated continuous uploading of ~1.9 TB over 96 hours at 45 Mbps bandwidth, with a single 142.1 GB file requiring ~7.5 hours, and interrupted transfers resumable without duplicating file selection [s:017].
4. **Standardized metadata collection:** Extensive use of controlled vocabularies and ontologies embedded in OLS ensures that queries with particular terms include all relevant data, enabling effective searching and reuse [s:015].
5. **Dual submission workflows:** Complete submissions require standard formats (mzTab, mzIdenML with peak files or prideXML files) and are fully browsable; partial submissions accept non-standard formats for download only [s:013][s:016].
6. **Automated curation pipeline:** Datasets are locked upon submission, checked by curators within 24 hours against PX consortium criteria, with real-time email and internal message notifications upon completion [s:018].
7. **Dual identifier assignment:** Both iProX identifier (IPX) and PX identifier (PXD) are assigned to every dataset, with automatic XML summary generation for metadata exchange to ProteomeCentral and Omics Discovery Index [s:009].
8. **Scalable results:** By end of July 2018, 417 datasets (162 public, 255 private) totaling 46 TB had been submitted, with 65% generated by Q Exactive, TripleTOF 5600, and Orbitrap Fusion instruments [s:010].

## 5. Concrete Walkthrough / Core Equation

Consider a toy verification of the dataset composition and data volume distribution reported by iProX. The paper states that by end of July 2018, 417 total datasets were submitted, comprising 162 public and 255 private datasets, totaling 46 TB of data [s:010]. We verify the arithmetic consistency of these reported figures and compute the public dataset fraction as a derived ratio [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Reported figures from [s:010]
total_datasets = 417
public_datasets = 162
private_datasets = 255
total_tb = 46

# Verify partition consistency
assert public_datasets + private_datasets == total_datasets, "Partition mismatch"

# Derived ratio: fraction of public datasets
public_fraction = public_datasets / total_datasets
assert np.isclose(public_fraction, 162 / 417), "Public fraction mismatch"

# Average data per dataset in TB
avg_tb_per_dataset = total_tb / total_datasets
assert np.isclose(avg_tb_per_dataset, 46 / 417), "Average volume mismatch"

# Verify: 65% of datasets from three instrument types
instruments_pct = 0.65
datasets_from_top_instruments = int(round(instruments_pct * total_datasets))
assert datasets_from_top_instruments == 271, "Instrument count mismatch"

print(f"Public fraction: {public_fraction:.4f}")
print(f"Avg TB/dataset: {avg_tb_per_dataset:.4f}")
print(f"Datasets from top 3 instruments: {datasets_from_top_instruments}")
```

The public dataset fraction is 162/417 ≈ 0.3885, the average data volume per dataset is 46/417 ≈ 0.1103 TB, and approximately 271 datasets were generated by the three most frequent instrument types (Q Exactive, TripleTOF 5600, Orbitrap Fusion) at the reported 65% rate [s:010][d:toy_check].

## 6. Verification & Where It Breaks

The iProX platform was verified through multi-person data transmission tests demonstrating sustained throughput of ~1.9 TB over 96 hours at 45 Mbps bandwidth, and successful handling of a single 142.1 GB file in ~7.5 hours [s:017]. The curator verification process checks both data and metadata within 24 hours of submission, with automated notification upon completion [s:018]. The four-site deployment with 24-hour replication ensures data security and high availability, with all sites providing simultaneous download service [s:022]. However, the platform's scalability depends on the hyper-converged architecture's distributed scale-out design—if the virtualized resource pool reaches its expansion limit, performance could degrade [s:020]. The system currently supports only the submission workflows defined by PX consortium standards; datasets in formats outside mzTab, mzIdenML, peak files, or prideXML are restricted to "Partial submission" with download-only access, limiting web-based browsing for non-standard data [s:013][s:016]. Private dataset sharing URLs have fixed validity periods (30, 90, 180, or 360 days), which may expire before peer review is complete [s:019]. The platform's deployment as part of China's proteomics infrastructure ensures long-term IT resource support, but its primary submission site is a single location, creating a potential single point of failure for new submissions despite the distributed backup architecture [s:022].
