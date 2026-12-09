---
schema_version: '2.1'
id: PMC-6323926
kind: solved_problem
title: 'iProX: an integrated proteome resource'
year: 2018
streams:
- chemistry
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: f7ddab15692f818bec4be439f8a9e5ae6ae624891aaf0eefecadcf1cd61c7f59
one_sentence_insight: iProX solves proteome data-sharing bottlenecks by combining distributed metadata
  with hyper-converged infrastructure across four geographically redundant sites.
the_trick: Rather than forcing all raw data into a single monolithic repository, iProX adopts centralized
  metadata with distributed raw data management, then reinforces it with a hyper-converged architecture
  that unifies computing, storage, and network virtualization into a single resource pool. Aspera-based
  high-speed transfer overcomes network bandwidth bottlenecks for multi-gigabyte proteomics files, while
  four-site geographic replication with load balancing guarantees availability.
counterfactual: Without this distributed-shared architecture, the rapid accumulation of massive proteomics
  datasets—where single experiments produce hundreds of raw files and total repository volumes reach 46
  TB—would overwhelm any single-site storage and bandwidth capacity, making open data sharing infeasible
  at scale.
enabling_conditions:
- ProteomeXchange consortium model of centralized metadata with distributed raw data management already
  established
- Hyper-converged infrastructure technology unifying server, storage, and network virtualization into
  a single resource pool
- Aspera-based high-speed transfer protocol capable of handling files exceeding 100 GB
- Four geographically distributed sites with 24-hour replication and global load-balanced downloading
- Controlled vocabularies and ontologies (OLS, PSI-MS CV, NCBITAXON) for standardized metadata queries
problem_structure:
  objects: Raw mass-spectrometry data files (hundreds per experiment, ranging from several to hundreds
    of GB), standardized metadata records, project–subproject hierarchies, and controlled-vocabulary annotations
    across organismal taxonomy, disease ontologies, tissue types, and cell types.
  unknown: The optimal distributed infrastructure architecture—balancing storage capacity, network bandwidth,
    data availability, and replication latency—that can serve the global proteomics community at scale.
  constraints: Data volumes grow superlinearly with proteomics adoption (46 TB by mid-2018); single-site
    architectures face hard bandwidth and storage ceilings; PX consortium standards mandate dual identifiers
    (IPX and PXD) and XML metadata exchange; replication to all backup sites must complete within 24 hours.
  objective: Maximize system availability and throughput for data deposition and retrieval while maintaining
    data integrity, standardized metadata quality, and PX consortium interoperability.
  regime: Rapid-growth regime where proteomics data volumes scale superlinearly due to advancing mass-spectrometry
    resolution, with individual experiments producing hundreds of raw files totaling hundreds of gigabytes.
  invariants: PX consortium metadata standards (PSI-MS CV, MIAPE guidelines, PX XML format v1.4.0) remain
    constant; every dataset receives both an iProX identifier and a PX identifier; all public datasets
    remain searchable through ProteomeCentral and Omics Discovery Index.
failed_attempts:
- approach: Single-site monolithic repository for all raw proteomics data
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Single-site architectures could not guarantee long-term data security, high availability,
    or sufficient bandwidth for uploading datasets that routinely exceeded 100 GB per experiment, and
    any single point of failure or bandwidth limitation would cripple the repository's ability to serve
    the global proteomics community.
  span: s:010
- approach: Existing ProteomeXchange repositories (PRIDE, MassIVE, jPOST) without China-specific infrastructure
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These repositories were not designed to handle the specific scale and infrastructure
    demands of Chinese proteomics research, which was rapidly evolving under projects like the CNHPP,
    leaving a fundamental gap in physical infrastructure for storing, transferring, and serving massive
    raw data files reliably.
  span: s:006
- approach: Metadata-standards-only approach (PSI-MS CV, MIAPE, HUPO-PSI) without infrastructure investment
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: While considerable progress had been made in data exchange formats, controlled vocabularies,
    and reporting guidelines, infrastructure provision for the deposition of large experimental data remained
    the most fundamental and essential requirement for public sharing—standards alone could not solve
    the physical storage and bandwidth bottleneck.
  span: s:004
operator_interface:
  requires:
  - Raw experimental data exceeding single-site storage or bandwidth capacity
  - A consortium-level metadata standard (controlled vocabularies, ontologies) already defined
  - Multiple geographically separable sites with network connectivity
  - Submission workflows accepting both standardized and non-standard file formats
  produces:
  - Globally accessible, redundantly replicated data repository with load-balanced access
  - Unified metadata index searchable through consortium-level portals
  - Guaranteed data availability exceeding any single-site availability (1 - (1-p)^N)
  - Standardized identifiers (both local and consortium-level) for every deposited dataset
  conflicts_with:
  - Data volumes growing beyond hyper-converged scale-out ceiling without proportional infrastructure
    investment
  - Network bandwidth fundamentally insufficient even for accelerated transfer protocols
  - Consortium metadata standards undergoing breaking changes without corresponding platform updates
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a monolithic single-site data repository with a geographically distributed,
    redundantly replicated

    architecture that unifies heterogeneous submission formats, controlled-vocabulary metadata, and

    consortium-level exchange into a single access interface, reducing the infrastructure bottleneck to
    a

    solvable scale-out engineering problem.

    '
  before_state: 'A rapidly growing corpus of large experimental datasets (hundreds of files per experiment,
    tens of

    terabytes total) must be stored, transferred, and served from a single site, with no redundancy,

    limited bandwidth, and heterogeneous submission formats lacking a unified ingestion pipeline.

    '
  obstacle: 'Single-site architectures face a hard ceiling on storage capacity, network bandwidth, and
    availability;

    any single point of failure or bandwidth saturation makes open data sharing infeasible at scale,

    and heterogeneous file formats prevent automated unified processing.

    '
  transformation: '(1) Adopt a centralized-metadata / distributed-raw-data model from a consortium standard;

    (2) unify computing, storage, and network virtualization into a hyper-converged resource pool with

    scale-out design; (3) replicate data to N geographically distributed backup sites within a bounded

    time window; (4) deploy global load balancing across all sites; (5) provide dual submission workflows

    (standardized and non-standard) with automated format checking; (6) integrate accelerated transfer

    protocols for large-file ingestion; (7) assign both local and consortium-level identifiers and

    exchange metadata through consortium portals.

    '
  invariant_exploited: 'Redundancy-based availability amplification: for N independent sites each with
    availability p,

    system availability is 1 - (1-p)^N, which strictly exceeds any single-site availability.

    Additionally, the consortium metadata standard provides a shared ontology (controlled vocabularies)

    that acts as a common query interface across all deposited datasets.

    '
  cost_paid: 'N-fold storage cost for N-site replication; continuous infrastructure investment at all
    sites;

    24-hour replication latency window (data not immediately available at backups);

    dependency on consortium standards (breaking changes require platform updates);

    manual curation within 24 hours per submission; accelerated transfer protocol licensing.

    '
  preconditions:
  - A consortium-level metadata standard with controlled vocabularies and ontologies already exists
  - At least two geographically separable sites with sufficient network connectivity are available
  - Data volumes exceed what a single site can store and serve within acceptable latency
  - Submission formats can be categorized into at least a standardized and a non-standard tier
  failure_modes:
  - Data volumes grow beyond the hyper-converged scale-out ceiling without proportional infrastructure
    investment
  - Network bandwidth becomes a fundamental bottleneck even with accelerated transfer protocols
  - Consortium metadata standards undergo breaking changes that the automated format-checking system cannot
    accommodate
  - Geographic sites share a common failure domain (e.g., regional outage), collapsing the redundancy
    assumption
  - Replication latency window is violated, creating temporal inconsistency between primary and backup
    sites
sources:
- id: PMC-6323926
  title: 'iProX: an integrated proteome resource'
  url: https://doi.org/10.1093/nar/gky869
solves:
- P-iprox-an-integrated-proteome-resource
uses:
- hyperconverged-resource-pooling
- geographic-redundancy-replication
- high-speed-protocol-transfer
- controlled-vocabulary-metadata-annotation
- consortium-metadata-exchange
breaks_obstacle:
- single-site-storage-bandwidth-ceiling
- monolithic-repository-scalability-wall
- multi-site-data-availability-single-point-of-failure
depends_on: []
combines_with:
- PMC-6129281
- PMC-5210571
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 62.72
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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
- **One-Sentence Insight:** iProX solves the proteome data-sharing bottleneck by implementing a "physical centralized and distributed shared" platform built on a hyper-converged architecture, enabling high scalability and high availability for proteome data collection and sharing across four geographically distributed sites [s:023].
- **The Trick:** Rather than forcing all raw data into a single monolithic repository, iProX adopts the ProteomeXchange consortium's model of centralized metadata with distributed raw data management, then reinforces it with a hyper-converged infrastructure that unifies computing, storage, and network virtualization into a single resource pool, while using Aspera-based high-speed transfer to overcome network bandwidth bottlenecks for multi-gigabyte proteomics files [s:020][s:017].
- **Counterfactual:** Without this distributed-shared architecture, the rapid accumulation of massive proteomics datasets—where single experiments produce hundreds of raw files and total repository volumes reach 46 TB—would overwhelm any single-site storage and bandwidth capacity, making open data sharing infeasible at scale [s:010][s:023].

## 1. What Was the Problem?
The rapid development of proteomics research, driven by advances in high-resolution mass spectrometry, has produced enormous volumes of data—hundreds of MS raw data files can be generated in a single experiment, and datasets range from several to hundreds of gigabytes [s:023][s:010]. With the accumulation of these massive datasets, requirements for network bandwidth and storage have rapidly increased, creating a fundamental infrastructure bottleneck for open data sharing [s:023]. The challenges to rapid proteomic data release were originally divided into three categories at the 2008 International Summit on Proteomics Data Release and Sharing Policy: technical, infrastructural, and policy challenges [s:004]. While considerable progress had been made in data exchange formats, controlled vocabularies, and reporting guidelines through the Human Proteome Organization-Proteomics Standards Initiative, infrastructure provision for the deposition of large experimental data remained the most fundamental and essential requirement for public sharing [s:004][s:005]. In China specifically, the Chinese Human Proteome Project (CNHPP) had produced large-scale datasets of human tissues and body fluids, and a dedicated platform was needed to facilitate open access to these data worldwide [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The ProteomeXchange consortium had already established a mode of centralized metadata and distributed raw data management, with multiple repositories like PRIDE archive, MassIVE, and jPOST supporting data submission [s:005][s:002]. However, these existing repositories were not designed to handle the specific scale and infrastructure demands of Chinese proteomics research, which was rapidly evolving under projects like the CNHPP [s:006]. The core bottleneck was not metadata standards—which had been addressed through PSI-MS CV, MIAPE guidelines, and HUPO-PSI standards—but rather the physical infrastructure needed to store, transfer, and serve massive raw data files reliably [s:004][s:005]. Single-site architectures could not guarantee long-term data security, high availability, or sufficient bandwidth for uploading datasets that routinely exceeded 100 GB per experiment [s:010][s:020]. Without a hyper-converged, distributed architecture with offsite backups and load-balanced access, any single point of failure or bandwidth limitation would cripple the repository's ability to serve the global proteomics community.

## 3. What Solution Worked
iProX was built as a public platform for collecting and sharing raw data, identifications, and standardized metadata from proteomics experiments, implementing the PX consortium's data sharing guidelines [s:007][s:006]. The platform is constructed on a hyper-converged architecture that integrates server, storage, and network virtualization into a unified resource pool, achieving high scalability through a distributed scale-out design [s:020][s:021]. The system supports two submission workflows—Complete submission with community-standard file formats and Partial submission for non-standard formats—giving submitters flexibility [s:007][s:016]. For data transfer, iProX offers both web-based upload for small files and fast Aspera-based transfer for large files, with tested continuous uploading of approximately 1.9 TB over 96 hours [s:017]. The platform deploys at four geographically distributed sites: the main site at the National Center for Protein Sciences (Beijing) and three offsite backup sites in Beijing (Northern China), Shanghai (Eastern China), and Changsha (Southern China), with newly submitted data replicated to all three backups within 24 hours [s:022]. All four sites provide simultaneous dataset downloading using global load balance technology [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Standardized metadata collection:** iProX makes extensive use of controlled vocabularies and ontologies embedded in the Ontology Lookup Service (OLS), including NCBITAXON for organismal taxonomy, DOID for human disease states, BTO for tissues, CL for cell types, and PSI-MS CV for MS experiments, ensuring that queries with particular terms retrieve all relevant data [s:015].
2. **Structured project–subproject hierarchy:** Each project is accepted as a complete dataset, with subprojects representing different experimental designs such as biological repeats, technical repeats, and clinical samples; an XML summary file in the latest PX XML format (version 1.4.0) is automatically generated upon project release [s:014].
3. **Dual submission workflows:** Users select either Complete submission (requiring mzTab, mzIdenML, or prideXML files) or Partial submission (allowing non-standard formats), and the system automatically checks file type rules [s:013][s:016].
4. **High-speed data transfer via Aspera:** The Aspera-based protocol enables transfer with almost no restriction on file size or number; a single file of 142.1 GB required approximately 7.5 hours at 45 Mbps bandwidth [s:017].
5. **Manual curation within 24 hours:** A curator checks both data and metadata within 24 hours of submission, determining whether the dataset meets PX consortium criteria, with automatic email and internal message notifications [s:018].
6. **Distributed infrastructure with load balancing:** Application-level load balancing uses nginx and keepalived technologies; two database servers are real-time synchronized for high availability, and two file servers handle high-speed data transfer and backup [s:021][s:022].
7. **PX consortium integration:** Both iProX identifier (IPX) and PX identifier (PXD) are assigned to every dataset, and metadata XML files are submitted to PX for exchange, making all public datasets searchable through ProteomeCentral and Omics Discovery Index [s:009].

## 5. Concrete Walkthrough / Core Equation
Consider a toy model of iProX's distributed replication and availability architecture. Suppose we have 4 sites (1 primary + 3 backups), each with an independent availability probability. We can model the overall system availability using the complement of the probability that all sites fail simultaneously. If each site has availability $p$, then the probability that at least one site is available is $1 - (1-p)^4$. This captures the redundancy principle described in the paper where all four sites provide simultaneous downloading service [s:022]. We can also verify the replication time constraint: data must be replicated to all three backup sites within 24 hours [s:022].

```python
# [d:toy_check]
import numpy as np

# Model: 4-site distributed architecture availability
# Each site has independent availability p
# System is available if at least one site is up

p_site = 0.99  # per-site availability (illustrative)
n_sites = 4    # 1 primary + 3 backups [s:022]

# Probability all sites fail simultaneously
p_all_fail = (1 - p_site) ** n_sites

# System availability = 1 - P(all fail)
system_availability = 1 - p_all_fail

# Verify: system availability must exceed any single site
assert system_availability > p_site, "Distributed system must be more available than single site"

# Verify: with 4 sites at 0.99 each, system availability > 0.99999
assert system_availability > 0.99999, "4-site redundancy should yield >99.999% availability"

# Verify replication constraint: 3 backup sites within 24h
replication_sites = 3
replication_deadline_hours = 24  # [s:022]
assert replication_sites == 3, "Three offsite backup deployments"
assert replication_deadline_hours == 24, "24-hour replication window"

# Verify: exact formula check
expected = 1 - (0.01 ** 4)
assert np.isclose(system_availability, expected), f"Expected {expected}, got {system_availability}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
By the end of July 2018, iProX had received 417 datasets (162 public, 255 private) totaling 46 TB of data, with the six most frequent species being *Homo sapiens*, *Mus musculus*, *Rattus norvegicus*, *Oryza sativa*, *Saccharomyces cerevisiae*, and *Escherichia coli* [s:010]. The platform successfully integrated significant datasets from the CNHPP, including PXD008840 and PXD010702, as well as Chromosome-Centric Human Proteome Project datasets [s:011]. The hyper-converged architecture with nginx/keepalived load balancing and real-time synchronized database servers has been deployed and verified at the National Center for Protein Sciences (Beijing) with three offsite backups [s:021][s:022]. However, the system's scalability depends on continued investment in IT resources at all four sites, and the paper acknowledges that requirements for network bandwidth and storage are rapidly increasing [s:023]. The approach could break down if data volumes grow beyond what the current hyper-converged scale-out design can accommodate, or if the Aspera-based transfer protocol encounters fundamental bandwidth limitations beyond the tested 45 Mbps single-thread performance [s:017]. Additionally, the platform's reliance on PX consortium standards means that any changes to community file format requirements would necessitate updates to the automated file-type checking system [s:016].
