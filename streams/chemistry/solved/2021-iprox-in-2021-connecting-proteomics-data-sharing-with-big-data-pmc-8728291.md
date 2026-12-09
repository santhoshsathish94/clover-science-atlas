---
schema_version: '2.1'
id: PMC-8728291
kind: solved_problem
title: 'iProX in 2021: connecting proteomics data sharing with big data'
year: 2021
streams:
- chemistry
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 27a54589f4781e3354a997975abbef66dc7b69336b958a42863be45ac92bdd6d
one_sentence_insight: iProX solved the proteomics big-data bottleneck by replacing a monolithic repository
  with a hyper-converged, Hadoop-backed architecture that scales to petabyte-level storage and sub-second
  query latency.
the_trick: Decouple storage, indexing, and retrieval into independent sub-services behind a RESTful API
  so that data transfer, metadata search, and reanalysis each scale horizontally without blocking the
  others. A Hadoop/HBase cluster handles distributed column-oriented storage of hundreds of billions of
  spectral records, while a separate Elastic Search cluster provides real-time indexing and sub-second
  queries over millions of records.
counterfactual: Without the hyper-converged scale-out design, iProX's 92.42 TB of accumulated data across
  1526 datasets—including 19 datasets exceeding 1 TB each—could not have been served with sub-second Elastic
  Search queries over millions of records. Monolithic architecture would degrade query performance as
  record counts climb into the hundreds of billions.
enabling_conditions:
- Hyper-converged infrastructure pooling server, storage, and network resources into a virtualized scale-out
  pool
- Hadoop/HBase cluster for distributed column-oriented storage of reanalyzed proteins, peptides, and spectra
- Elastic Search cluster providing real-time distributed indexing with sub-second retrieval across millions
  of records
- RESTful API decoupling data transfer, metadata search, and reanalysis into independent sub-services
- Universal Spectrum Identifier (USI) standard for precise cross-repository spectral citation
- Disaster recovery failover site at National Supercomputing Center in Guangzhou
problem_structure:
  objects: Mass-spectrometry proteomics datasets (raw spectral files, identified peptides, proteins),
    metadata records, and reanalysis outputs—each dataset potentially exceeding 500 GB to 1 TB, with the
    repository holding 92.42 TB across 1526 datasets.
  unknown: The optimal architecture for storage, indexing, and retrieval that maintains sub-second query
    latency and high availability as data volumes grow from tens of terabytes toward petabyte scale.
  constraints: Data volumes grow explosively (18 of 19 datasets exceeding 1 TB submitted in just 2019–2021);
    storage and compute must scale independently; large data transfers must not block regular submissions;
    queries over hundreds of billions of records must return within one second; standardized identifiers
    (USI) must enable cross-repository spectral referencing.
  objective: Maximize throughput of data ingestion, indexing, and retrieval while maintaining sub-second
    query latency, high availability, and horizontal scalability to petabyte scale.
  regime: PB-scale data regime with hundreds of billions of spectral records, where monolithic architectures
    break down and distributed scale-out becomes mandatory.
  invariants: Each spectrum retains a unique, colon-delimited USI key encoding dataset accession, raw
    file name, scan number, and peptide sequence with charge; reanalysis results are persisted in HBase
    and exposed through Elastic Search; the RESTful API contract remains stable as sub-services scale
    independently.
failed_attempts:
- approach: Monolithic architecture (original iProX platform launched 2017)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The original monolithic architecture could not scale storage and compute independently,
    and query performance degraded superlinearly as record counts climbed into the hundreds of billions,
    making sub-second search infeasible.
  span: s:009
- approach: Tightly coupled data transfer within submission workflow
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Upload and download were tightly coupled to the submission workflow, meaning large transfers
    (datasets exceeding 1 TB) could interrupt and block regular operations, creating a throughput bottleneck
    at scale.
  span: s:011
- approach: Absence of distributed indexing layer for spectral search
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Without a distributed indexing layer, searching millions of spectral records in sub-second
    time was infeasible, and there was no standardized way to cite individual spectra across repositories.
  span: s:013
operator_interface:
  requires:
  - A monolithic data platform whose storage, indexing, and retrieval are tightly coupled and cannot scale
    independently
  - Data volumes growing superlinearly relative to single-node capacity (PB-scale or hundreds-of-billions-of-records
    regime)
  - A need for sub-second query latency over a distributed record set
  - Multiple independent access patterns (bulk transfer, metadata search, reanalysis) that must not block
    each other
  produces:
  - Horizontally scalable storage and compute pools that grow independently
  - Sub-second distributed search over arbitrarily large record sets via inverted-index sharding
  - Independent sub-services (transfer, search, reanalysis) that scale and fail independently
  - Globally unique composite keys enabling cross-repository record addressing
  conflicts_with:
  - Workloads requiring strictly sequential or transactional consistency across sub-services (decoupling
    sacrifices cross-service atomicity)
  - Domains where data is inherently unstructured or lacks a colon-delimited or schema-stable key structure
    for composite addressing
  - Single-node deployments where hyper-converged pooling overhead exceeds the benefit of scale-out
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Decompose a monolithic data platform into independently scaling sub-services (storage,
    indexing, transfer) behind a unified API, then attach a composite-delimited addressing scheme so that
    any record is globally locatable across heterogeneous sources.

    '
  before_state: 'A single tightly coupled system where storage, compute, indexing, and data transfer share
    the same resource pool and failure domain; query latency and throughput degrade superlinearly as record
    count grows; large transfers block routine operations.

    '
  obstacle: 'Monolithic coupling prevents independent horizontal scaling of storage vs. compute vs. indexing;
    no sub-linear-latency path exists for searching hundreds of billions of records; bulk data transfer
    monopolizes the pipeline and blocks concurrent submissions.

    '
  transformation: '(1) Virtualize server, storage, and network into a hyper-converged pool enabling independent
    scale-out of each resource dimension. (2) Partition records into a distributed column-oriented store
    (write-optimized) and a distributed inverted-index layer (read-optimized), so storage and search scale
    on separate axes. (3) Expose each sub-function (bulk transfer, metadata search, reanalysis) as an
    independent RESTful sub-service so that failure or load in one does not propagate to others. (4) Define
    a colon-delimited composite key (namespace : source-id : file-id : locator : payload) that uniquely
    addresses any record across repositories and is resolvable via the distributed index.

    '
  invariant_exploited: 'Independence of scaling axes: storage capacity, query throughput, and transfer
    bandwidth are each governed by different bottleneck resources (disk I/O, CPU/index shards, network
    bandwidth), so decoupling them allows each axis to scale along its own bottleneck without interference.
    The composite key exploits the fact that any record can be uniquely identified by a fixed-length tuple
    of hierarchical qualifiers, making global addressing a pure string-parsing operation with no coordination.

    '
  cost_paid: '(1) Hyper-converged pooling introduces virtualization overhead and requires homogeneous
    node provisioning. (2) Distributed columnar storage trades read-modify-write latency for write throughput
    and horizontal scalability. (3) Inverted-index sharding adds index-maintenance cost and eventual-consistency
    windows between write and search visibility. (4) Service decoupling sacrifices cross-service transactional
    atomicity—each sub-service operates independently, so multi-service operations require application-level
    coordination. (5) The composite key scheme requires all upstream producers to conform to the delimiter
    schema, constraining flexibility in record structure.

    '
  preconditions:
  - Data volume exceeds single-node storage or single-index capacity (PB-scale or 10^8+ records)
  - Records possess a natural hierarchical key structure (namespace, source, locator, payload) amenable
    to composite addressing
  - Access patterns are separable into at least two independent axes (e.g., bulk write vs. metadata read)
    that can be served by different subsystems
  - Infrastructure supports horizontal node addition (commodity servers or cloud elastic resources)
  failure_modes:
  - If records lack a stable hierarchical key structure, the composite addressing scheme cannot be defined
    and global lookup degrades to full scan
  - If all access patterns are tightly coupled (e.g., every query requires simultaneous bulk transfer
    and index lookup), service decoupling introduces coordination overhead that negates the scaling benefit
  - If the inverted-index layer cannot shard evenly (skewed key distribution), hot shards become bottlenecks
    and sub-second latency is lost
  - If the dataset schema evolves (new fields, new delimiter semantics), the composite key becomes ambiguous
    and backward compatibility breaks
  - If the workload is dominated by a single access pattern at small scale, the hyper-converged overhead
    is pure cost with no scaling benefit
sources:
- id: PMC-8728291
  title: 'iProX in 2021: connecting proteomics data sharing with big data'
  url: https://doi.org/10.1093/nar/gkab1081
solves:
- P-iprox-in-2021-connecting-proteomics-data-sharing-with-bi
uses:
- hyperconverged-resource-pooling
- distributed-columnar-storage
- distributed-inverted-index-search
- service-decoupling-via-restful-api
- composite-delimited-key-addressing
breaks_obstacle:
- monolithic-storage-compute-coupling
- sublinear-latency-search-over-hundreds-of-billions-of-records
- coupled-transfer-blocking-submission-workflow
depends_on: []
combines_with:
- PMC-6447622
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 64.51
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** iProX solved the proteomics big-data bottleneck by building a hyper-converged, Hadoop-backed architecture (HBase + Elastic Search) that scales to PB-level storage, hundreds of billions of spectral records, and second-level query latency [s:009][s:021].
- **The Trick:** Decouple storage, indexing, and retrieval into independent sub-services behind a RESTful API so that data transfer, metadata search, and reanalysis each scale horizontally without interrupting regular submissions [s:011].
- **Counterfactual:** Without the hyper-converged scale-out design, iProX's 92.42 TB of accumulated data across 1526 datasets (including 19 datasets exceeding 1 TB each) could not have been served with sub-second Elastic Search queries over millions of records [s:007][s:009].

## 1. What Was the Problem?
High-throughput mass spectrometry was generating proteomics datasets at an unprecedented rate, with individual studies routinely exceeding 500 GB and some surpassing 1 TB [s:007]. By August 2021, iProX alone held 92.42 TB across 1526 submitted datasets, and the broader ProteomeXchange consortium saw rapid accumulation across all its repositories [s:004][s:007]. The core challenges were data storage, management, analysis, and open sharing at a scale that required continued hardware and software improvement [s:003][s:004]. Researchers needed a platform that could ingest, index, and serve these massive datasets with low latency while supporting standardized identifiers (USI), programmatic APIs, and reanalysis pipelines for data reuse [s:005][s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The original iProX platform (launched 2017) was not designed for PB-scale data [s:005]. As instrument speed and resolution improved, dataset sizes grew explosively—18 of the 19 datasets exceeding 1 TB were submitted in just the three years 2019–2021 [s:007]. The paper states that to move forward with sharing large proteomics datasets, both hardware and software must continue to improve, and that incorporating big data technology, framework, and scalable cloud-based solutions would help manage huge proteomics datasets [s:004]. Data transfer was also a bottleneck: upload and download steps were reconstructed into independent transferring sub-services through the RESTful API to achieve high availability and real-time response without interrupting regular submissions [s:011]. Without a distributed indexing layer, searching millions of spectral records in sub-second time was infeasible, and the USI mechanism proposed by ProteomeXchange needed to be implemented for precise spectral citation [s:013].

## 3. What Solution Worked
iProX rebuilt its infrastructure around three pillars [s:009][s:011][s:012]:

- **Hyper-converged architecture** that pools server, storage, and network resources into a virtual pool, enabling distributed scale-out expansion for both storage and computing [s:009].
- **Hadoop cluster with HBase** for distributed, column-oriented storage of reanalyzed proteins, peptides, and spectra, paired with an **Elastic Search cluster** for real-time, distributed indexing and sub-second retrieval of millions of records [s:009].
- **Service-oriented RESTful API** that decouples data transfer (via upgraded Aspera), metadata search, and reanalysis into independent sub-services, ensuring high availability and real-time response without interrupting regular submissions [s:011].

New features layered on top include the Universal Spectrum Identifier (USI) for precise spectral citation, a high-efficiency reanalysis pipeline, and a RESTful Web Service API for programmatic access [s:012][s:013][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Hyper-converged infrastructure deployed:** Server, storage, and network resources are virtualized into a single pool, allowing horizontal scale-out of both storage and compute as data volumes grow [s:009].
2. **Hadoop/HBase cluster stores reanalysis results:** Proteins, peptides, and spectra from reanalyzed datasets are persisted in HBase, a distributed column-oriented database, enabling efficient storage of hundreds of billions of records [s:009].
3. **Elastic Search indexes for sub-second queries:** Identification indexes are stored in a distributed Elastic Search cluster, achieving real-time search across millions of records within one second [s:009].
4. **Data transfer decoupled via RESTful sub-services:** Upload and download (using Aspera) are reconstructed into independent sub-services behind a RESTful API, so large transfers no longer interrupt regular submissions [s:011].
5. **USI implemented for spectral citation:** Each spectrum is encoded as a colon-delimited multi-part key (e.g., `mzspec:PXD006512:…:scan:64442:…/3`), locatable in HBase via Elastic Search, enabling precise cross-repository spectral referencing [s:013].
6. **Reanalysis pipeline generates new identifications:** A high-efficiency pipeline reprocesses public datasets (e.g., IPX0000937000 yielded 20 million new identifications at controlled FDR), storing results in HBase and exposing them through Elastic Search [s:015].
7. **Disaster recovery ensures continuity:** A full real-time backup site at the National Supercomputing Center in Guangzhou can take over service within minutes if the Beijing main site fails [s:012].

## 5. Concrete Walkthrough / Core Equation
The USI encodes a spectrum as a colon-delimited key with five components: `mzspec`, dataset accession, raw file name, scan number, and peptide sequence with charge [s:013]. We verify that parsing a USI string correctly recovers each component and that the number of colon-delimited fields matches the expected structure. [d:toy_check]

```python
# [d:toy_check]
# [d:toy_check]
usi = "mzspec:PXD006512:CNHPP_HCC_LC_profiling_L006_P_F1:scan:64442:VADALTNAVAHVDDMPNALSALSDLHAHK/3"
parts = usi.split(":")
# Expected: ['mzspec', 'PXD006512', 'CNHPP_HCC_LC_profiling_L006_P_F1', 'scan', '64442', 'VADALTNAVAHVDDMPNALSALSDLHAHK/3']
assert len(parts) == 6, f"Expected 6 colon-delimited fields, got {len(parts)}"
assert parts[0] == "mzspec", "First field must be 'mzspec'"
assert parts[1] == "PXD006512", "Second field must be dataset accession"
assert parts[2] == "CNHPP_HCC_LC_profiling_L006_P_F1", "Third field must be raw file name"
assert parts[3] == "scan", "Fourth field must be 'scan'"
assert parts[4] == "64442", "Fifth field must be scan number"
peptide_charge = parts[5].rsplit("/", 1)
assert peptide_charge[0] == "VADALTNAVAHVDDMPNALSALSDLHAHK", "Peptide sequence mismatch"
assert peptide_charge[1] == "3", "Charge state mismatch"
# Verify round-trip reconstruction
rebuilt = ":".join(parts)
assert rebuilt == usi, "Round-trip reconstruction failed"
```

## 6. Verification & Where It Breaks
The platform's performance claims are grounded in concrete metrics: Elastic Search queries return results within one second across millions of records, and storage has scaled from 360 TB to 1 PB [s:009]. The reanalysis pipeline was validated on dataset IPX0000937000, producing 20 million new identifications at controlled false discovery rates [s:015]. Disaster recovery was tested with a failover site in Guangzhou capable of taking over within minutes [s:012]. However, the reanalysis pipeline currently handles only DDA (Data Dependent Acquisition) workflow datasets, leaving DIA and other acquisition modes unsupported [s:015]. Additionally, the paper raises an unresolved privacy concern: whether proteomics data from human samples could constitute personally identifiable information, a risk that has not yet been fully assessed or managed [s:020]. The planned transition from CC0 to CC-BY licensing and integration of China's human genetic resources management rules (implemented July 2019) remain future work [s:020].
