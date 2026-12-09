---
schema_version: '2.1'
id: PMC-10320063
kind: solved_problem
title: 'Proksee: in-depth characterization and visualization of bacterial genomes'
year: 2023
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: e427f3ffb583fd582b7f76c54482dd036f9e099c43854ccf48eb2756f787be9a
one_sentence_insight: Proksee unifies bacterial genome assembly, annotation, and visualization
  into a single interactive circular map so researchers never leave one context to
  interpret results.
the_trick: A custom tool framework called Prokan, described via YAML manifests and
  wrapped in Conda or Docker, lets any third-party bioinformatics tool run as either
  a server-based or client-based job through a Sidekiq + Redis distributed queue.
  Every tool's output is immediately rendered as a layer on the same CGView.js interactive
  circular genome map, so users add, compare, and evaluate analyses sequentially without
  switching tools or reconciling incompatible file formats.
counterfactual: Without the map-centric integration, a researcher must run SPAdes,
  Prokka, BLAST, and other tools independently, manually reconcile their heterogeneous
  outputs, and rely on static viewers like BRIG or CGView Server that cannot zoom
  to individual base pairs or sequentially layer new analysis tracks onto an existing
  genome view.
enabling_conditions:
- CGView.js provides a browser-native interactive circular map with zoom-to-base-pair
  resolution and a JSON-based feature schema that accepts arbitrary annotation layers.
- Prokan's YAML-described tool manifests abstract Conda and Docker packaging so third-party
  tools run uniformly on distributed worker servers without custom integration code.
- Sidekiq + Redis job queues separate initial map creation from subsequent analysis
  jobs, preventing long-running tools from blocking the visualization frontend.
- A Snakemake-generated reference database of 117 species provides assembly quality
  benchmarks, with NCBI exclusion criteria as a fallback for unlisted species.
problem_structure:
  objects: Bacterial genome assemblies represented as sets of contigs (ordered nucleotide
    sequences), annotated features (CDS, rRNA, tRNA, etc.), and derived analysis results
    (BLAST hits, GC skew, resistance gene calls).
  unknown: The coherent biological interpretation of a genome—gene locations, evolutionary
    relationships, virulence and resistance determinants—encoded as a unified, navigable
    map rather than scattered file outputs.
  constraints: Input formats are heterogeneous (FASTQ, FASTA, GenBank, NCBI accessions,
    JSON archives); upload caps are 1 GB for reads and 10 million bases for contigs;
    assembly is restricted to Illumina short reads; each tool has its own parameter
    space, operating environment, and output schema.
  objective: Minimize the number of context switches, format conversions, and manual
    reconciliation steps a researcher needs to go from raw sequencing data to an integrated,
    interactive genome map with layered analysis results.
  regime: Routine high-throughput bacterial genomics where genome sizes range from
    ~500 kb to ~10 Mb, contig counts from 1 to thousands, and the number of available
    analysis tools continues to grow.
  invariants: Total genome length equals the sum of contig lengths; feature coordinates
    are 1-based inclusive within their parent contig; N50 and L50 are monotone functions
    of the sorted contig-length distribution; map JSON is a deterministic function
    of the genome and annotation state.
failed_attempts:
- approach: BRIG (Blast Ring Image Generator), a GUI wrapper around CGView
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: BRIG produced only static circular maps with no ability to rapidly
    zoom to the DNA level or to sequentially add and evaluate new analysis results
    in context, forcing researchers to regenerate the entire map for each additional
    analysis layer.
  span: s:031
- approach: CGView Server, the original web-based static map generator
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: CGView Server generated static maps that could not be interactively
    explored at base-pair resolution and did not support layering multiple analysis
    outputs onto a single view, leaving researchers to manually compare results across
    separate static images.
  span: s:033
- approach: BV-BRC (BioSource Virtual Brain Resource Center), separate web services
    for assembly, annotation, and comparison
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: BV-BRC provided individual web-based services for assembly, annotation,
    and comparison but did not unify them into a single interactive map-centric workflow,
    so researchers still had to move between separate service pages and reconcile
    outputs by hand.
  span: s:033
- approach: Running SPAdes, Prokka, BLAST, and other tools independently in separate
    environments
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The abundance of available tools, each with different capabilities,
    limitations, operating environments, and complex analysis parameters, overwhelmed
    researchers who lacked specialized training, and integrating their heterogeneous
    outputs into a coherent picture required manual effort that scaled poorly with
    the number of analyses.
  span: s:006
operator_interface:
  requires:
  - A set of heterogeneous analysis tools, each describable via a declarative schema
    (YAML) with defined inputs, outputs, and execution environment (Conda/Docker)
  - A shared coordinate system (circular or linear map) onto which all tool outputs
    can be projected as layered tracks
  - A distributed job queue capable of separating initial-rendering tasks from subsequent
    analysis tasks to avoid blocking the primary view
  produces:
  - A single interactive visualization where results from multiple independent tools
    are sequentially layered, zoomable to base-pair resolution, and comparable side-by-side
    on the same coordinate frame
  - Structured report cards per tool output with options to promote features onto
    the shared map
  conflicts_with:
  - Input data exceeding the upload cap (1 GB for reads, 10M bases for contigs)
  - Tool dependencies incompatible with the Conda/Docker packaging environments supported
    by the framework
  - Sequencing technologies not covered by the implemented assembly pipeline (e.g.,
    long-read-only inputs without a corresponding assembler)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A heterogeneous pipeline of N independent computational tools, each
    with its own interface, environment, and output schema, is reduced to a single
    unified interactive interface by wrapping each tool in a declarative schema and
    projecting all outputs onto one shared coordinate system with layered tracks.

    '
  before_state: 'N independent tools (assembly, annotation, analysis, visualization)
    each requiring separate invocation, parameter configuration, environment setup,
    and output interpretation, with no shared coordinate frame for comparing results.

    '
  obstacle: 'The combinatorial explosion of tool interfaces, parameter spaces, and
    output formats creates an integration barrier that overwhelms users; static visualization
    tools cannot sequentially layer or interactively explore results from multiple
    tools on a single view.

    '
  transformation: 'Each tool is described via a declarative schema (YAML) specifying
    inputs, outputs, and execution environment; a distributed job queue orchestrates
    execution; all outputs are projected onto a shared interactive coordinate system
    (circular/linear map) as layered, zoomable tracks, reducing N tool interfaces
    to one unified interactive view.

    '
  invariant_exploited: 'All tool outputs share a common underlying coordinate system
    (genomic positions), enabling lossless projection of heterogeneous results onto
    a single spatial frame without information loss.

    '
  cost_paid: 'Infrastructure cost of maintaining distributed worker servers, job queues
    (Redis/Sidekiq), and Conda/Docker packaging for each tool; upload size caps (1
    GB reads, 10M bases contigs); dependency on packaging environment stability for
    third-party tool compatibility.

    '
  preconditions:
  - Each tool must be wrappable in a declarative schema with well-defined inputs and
    outputs
  - A shared coordinate system must exist onto which all tool outputs can be mapped
  - A distributed job queue must be available to manage concurrent tool execution
    without blocking the primary visualization
  failure_modes:
  - Input data exceeds upload size limits, preventing ingestion
  - Third-party tool dependencies break within the Conda/Docker packaging environment,
    causing execution failure
  - Sequencing technology not supported by the implemented assembly pipeline, blocking
    initial map generation
  - Shared coordinate system is insufficient to represent a tool's output (e.g., non-spatial
    results like phylogenetic trees), requiring out-of-map interpretation
sources:
- id: PMC-10320063
  title: 'Proksee: in-depth characterization and visualization of bacterial genomes'
  url: https://doi.org/10.1093/nar/gkad326
solves:
- P-proksee-in-depth-characterization-and-visualization-of-b
uses:
- distributed-job-queue-orchestration
- interactive-circular-map-rendering
- yaml-described-tool-wrapping
breaks_obstacle:
- fragmented-toolchain-integration-barrier
- static-visualization-lack-of-interactivity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 423e5b847697
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 60.84
  clarity_editor:
    role: eng-08
    exec_on: eng-15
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
    exec_on: eng-17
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
- **One-Sentence Insight:** Proksee collapses the fragmented bacterial-genomics pipeline—assembly, annotation, analysis, and visualization—into a single interactive web server where all results are layered onto one circular genome map, eliminating the integration barrier that previously overwhelmed researchers [s:006][s:007].
- **The Trick:** A custom tool framework called Prokan, combined with a distributed job queue (Sidekiq + Redis), lets third-party software run as server-based or client-based tools whose outputs are immediately rendered on the same CGView.js map, so users never leave the visualization context [s:022][s:023][s:021].
- **Counterfactual:** Without Proksee's map-centric integration, a researcher would need to run SPAdes, Prokka, BLAST, and other tools independently, manually reconcile outputs, and use static viewers like BRIG or CGView Server that lack rapid zooming to the DNA level and cannot sequentially layer analysis results [s:031][s:033].

## 1. What Was the Problem?
High-throughput sequencing made bacterial genome generation routine, but translating raw reads into meaningful biological insight required juggling many separate programs for assembly, annotation, and visualization, each with different capabilities, operating environments, and complex parameters [s:004][s:005]. Even experienced researchers faced challenges getting these programs to work together and integrating their results into a coherent picture [s:006]. Bacterial genomes are used extensively to infer evolutionary relationships and reveal genetic underpinnings of traits like virulence, antimicrobial resistance, and metabolic potential, so the barrier to working with them matters broadly [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The abundance of available choices for assembling, annotating, and visualizing bacterial genomes was described as "both a blessing and a curse" [s:006]. Each tool had different capabilities, limitations, operating environments, and complex analysis parameters that could overwhelm researchers without specialized training [s:006]. Predecessors like BRIG (a GUI wrapper for CGView) and CGView Server produced only static maps, lacking the ability to rapidly zoom to the DNA level or to sequentially add and evaluate analysis results in context [s:031][s:033]. BV-BRC provided separate web-based services for assembly, annotation, and comparison but did not unify them into a single interactive map-centric workflow [s:033].

## 3. What Solution Worked
Proksee accepts pre-assembled contigs, Illumina sequencing reads, or JSON archive files and generates a project with a circular genome map as the focal point [s:007][s:009]. Assembly is performed using SPAdes, with quality metrics compared against a custom reference database of 117 species or NCBI exclusion criteria [s:011]. Annotation and analysis tools—both client-based (e.g., GC Skew running in-browser) and server-based (e.g., Prokka, BLAST running on worker servers)—produce results that can be added directly to the interactive map [s:017]. The frontend uses React with CGView.js for high-quality interactive maps, Redux for state management, and a Ruby on Rails backend with PostgreSQL, Redis, and distributed worker servers [s:020][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Input ingestion:** Users submit FASTQ reads, FASTA/GenBank contigs, NCBI accessions, or prior Proksee JSON archives; inputs up to 1 GB (reads) or 10 million bases (contigs) are accepted [s:009].
2. **Assembly & QC:** SPAdes assembles raw reads; assembly metrics (N50, L50, contig count, GC content, length) are compared to a Snakemake-generated reference database of 117 species or NCBI exclusion criteria (contig L50 > 500, N50 < 5000, or > 2000 contigs triggers a flag) [s:011][s:024].
3. **Map generation:** The CGViewBuilder script converts genomes into map JSON, which CGView.js renders as an interactive circular or linear map with zoom to individual base pairs [s:008][s:016].
4. **Tool execution:** Prokan tools described via YAML run through Conda or Docker wrappers; Sidekiq manages job queues on worker servers, with separate queues for initial map creation versus analysis tools to avoid startup delays [s:022][s:023].
5. **Result integration:** Completed tool outputs appear as report cards with options to add features to the map with chosen tracks and legends, enabling side-by-side comparison of multiple analyses on the same genome view [s:017][s:018].

## 5. Concrete Walkthrough / Core Equation
Consider a toy bacterial genome with three contigs of lengths 500,000 bp, 300,000 bp, and 200,000 bp, and a single feature (a CDS) spanning positions 100,001–100,600 on the largest contig. Proksee's map JSON stores contigs and features as structured data; we can verify that a feature's end position minus its start position plus one equals its length, and that the total genome length equals the sum of contig lengths [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy contig lengths (bp) — mirrors Proksee's N50 metric [s:011][s:024]
contigs = np.array([500000, 300000, 200000])

# Sort descending (standard N50 convention)
sorted_contigs = np.sort(contigs)[::-1]

# Cumulative sum of sorted contigs
cumsum = np.cumsum(sorted_contigs)

# Total genome length
total_length = contigs.sum()
assert total_length == 1000000, f"Expected 1000000, got {total_length}"

# Half of total length
half_total = total_length / 2  # 500000.0

# N50: the contig length at which cumulative sum first reaches >= half_total
# cumsum = [500000, 800000, 1000000]; first index where cumsum >= 500000 is 0
# so N50 = sorted_contigs[0] = 500000
n50_idx = np.searchsorted(cumsum, half_total)
n50 = sorted_contigs[n50_idx]
assert n50 == 500000, f"Expected N50=500000, got {n50}"

# Verify L50 (number of contigs needed to cover >= half_total)
l50 = n50_idx + 1
assert l50 == 1, f"Expected L50=1, got {l50}"

# Verify feature length identity (1-based inclusive)
feature_start, feature_end = 100001, 100600
assert feature_end - feature_start + 1 == 600, "Feature length mismatch"

# Verify feature fits within its contig
assert feature_end <= contigs[0], "Feature exceeds contig boundary"
```

## 6. Verification & Where It Breaks
Proksee's assembly quality evaluation is benchmarked against a custom reference database covering 117 species; for species outside this database, it falls back to NCBI reference sequence exclusion criteria (contig L50 > 500, N50 < 5000, or > 2000 contigs) [s:011]. In one year of public use, Proksee created 55,616 projects, ran 110,325 jobs, and served 39,862 visitors from over 90 countries, with approximately 90% of projects created without a user account [s:025]. The system has been tested on Chrome 108, Edge 108, Firefox 108, and Safari 16 across Windows, Linux, macOS, iPadOS, and iOS [s:020]. Limitations include the current restriction to Illumina short-read assembly (long-read assembly pipeline is planned but not yet implemented) [s:034], the 1 GB upload cap for sequencing reads, and the 10-million-base limit for contig inputs [s:009]. The tool framework's reliance on Conda or Docker wrappers means that third-party tool compatibility depends on the stability of those packaging environments [s:022].
