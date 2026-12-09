---
schema_version: '2.1'
id: PMC-4086106
kind: solved_problem
title: Deciphering key features in protein structures with the new ENDscript server
year: 2014
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 394e9109783b77b4aab36dcf8433aa7d436ed89ad6e2b7f42ad569b3227fe04d
one_sentence_insight: ENDscript 2 parallelizes PostScript rendering with OpenMP, migrates
  to 64-bit memory, and upgrades alignment tools to handle thousands of protein sequences
  without queuing.
the_trick: The rendering core of ESPript was rewritten with OpenMP parallelization
  directives so that multiple CPU cores process different lines of the multiple sequence
  alignment simultaneously, eliminating the line-by-line bottleneck. Simultaneously,
  the entire pipeline was migrated from 32-bit to x86_64 architecture and compiled
  with gfortran's -mcmodel=medium flag, lifting the hard 2 GB memory ceiling that
  previously capped table sizes and made large-scale alignments impossible.
counterfactual: Without OpenMP parallelization and the 64-bit memory migration, ENDscript
  would remain bottlenecked by sequential line-by-line PostScript rendering and a
  2 GB address-space limit, unable to depict alignments exceeding a few hundred sequences
  or thousands of columns regardless of available hardware.
enabling_conditions:
- x86_64 platform with gfortran compiler supporting -mcmodel=medium for tables exceeding
  2 GB
- OpenMP-capable multi-core or multi-processor machine for parallel PostScript rendering
- Replacement of legacy BLAST/ClustalW2 with BLAST+/Clustal Omega/MAFFT/MSAProbs for
  scalable sequence search and alignment
- Expansion to 12 complete genome databases plus UniProtKB/TrEMBL and PDBAA clustering
  at multiple identity thresholds
problem_structure:
  objects: Protein multiple sequence alignments (MSAs), PDB coordinate files, secondary
    structure annotations, solvent accessibility profiles, hydropathy indices, and
    3D structural superpositions of homologous proteins.
  unknown: Publication-quality flat figures and interactive 3D PyMOL representations
    that simultaneously encode sequence conservation, secondary structure, biophysical
    properties, and structural deviations across thousands of homologous sequences.
  constraints: Rendering must complete within practical wall-clock time (target ~1
    minute); memory allocation for alignment tables must scale with sequence count
    and column count; alignment tools must handle exponentially growing sequence databases;
    output must be human-readable and publication-ready without manual editing.
  objective: Maximize the number of aligned sequences and columns that can be rendered
    into publication-quality figures within acceptable execution time and memory bounds,
    while maintaining accuracy of homology detection and alignment.
  regime: Modern bioinformatics regime where sequence and structure databases grow
    exponentially, requiring processing of up to 2500 aligned sequences on 4500 columns
    without queuing.
  invariants: Each PDB entry maps to a unique query sequence; secondary structure
    elements (helices, β-strands, turns) are determined by experimental coordinates;
    conservation coloring follows identical/similar residue classification; tube radius
    in Sausage representation is proportional to mean RMS deviation per residue between
    superimposed Cα pairs.
failed_attempts:
- approach: ENDscript 1 with legacy ESPript line-by-line PostScript rendering
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: ESPript rendered MSA PostScript files line-by-line, making execution
    time scale poorly with alignment size and rendering large alignments impossible
    without queuing.
  span: s:014
- approach: ESPript 1 and 2 on 32-bit platforms
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: 32-bit platforms could only address 2 GB of memory, creating a hard
    architectural limit that became binding as data volumes grew proportionally to
    the number of sequences and structures in databases.
  span: s:015
- approach: Legacy BLAST and ClustalW2 for sequence search and alignment
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: BLAST and ClustalW2 lacked the scalability, accuracy, and performance
    of their modern revisions (BLAST+, Clustal Omega), becoming insufficient for comprehensive
    homology searches against exponentially growing databases.
  span: s:017
- approach: Contemporaneous tools (STRAP, Aline, Jalview 2, PROMALS3D) for MSA representation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These tools were designed for non-interactive MSA representation
    and could not handle the scale of modern databases or produce the comprehensive
    primary-to-quaternary structure figures that researchers needed.
  span: s:004
operator_interface:
  requires:
  - A query object (sequence or structural) that admits homology search against indexed
    databases
  - A rendering or computation core that can be decomposed into independent per-row
    or per-element tasks for parallel dispatch
  - A platform whose addressable memory exceeds the legacy 2 GB ceiling (x86_64 or
    equivalent)
  - Compiler support for medium code model to allocate tables beyond 2 GB
  produces:
  - Publication-quality flat figures encoding multi-layer annotations (sequence, secondary
    structure, conservation, solvent accessibility, hydropathy, contacts) from a single
    query
  - Interactive 3D representations with per-residue scalar fields (e.g., RMS deviation)
    mapped to geometric primitives (tube radius, color ramp)
  - Parallel-rendered alignment visualizations scaling to thousands of rows without
    queuing
  conflicts_with:
  - Input scale exceeding the 2500-sequence / 4500-column threshold even under medium
    code model
  - Rendering cores that cannot be parallelized (inherently sequential per-row dependencies)
  - Platforms restricted to 32-bit address space where -mcmodel=medium is unavailable
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A monolithic pipeline replaces legacy sequential, memory-bounded
    components with parallelized, large-address-space equivalents and exposes a unified
    query-to-multilayer-figure interface, reducing a multi-stage heterogeneous computation
    (search → align → render → project) to a single automated workflow triggered by
    one input identifier.

    '
  before_state: 'A sequential, 32-bit-bounded rendering pipeline processes alignment
    rows one at a time, limited to 2 GB addressable memory and a small set of indexed
    databases, unable to scale to thousands of input rows or produce multi-layer annotated
    figures without manual orchestration of separate tools.

    '
  obstacle: 'Two compounding bottlenecks: (1) the rendering core is inherently sequential
    (line-by-line PostScript generation), creating an execution-time wall that grows
    linearly with input scale; (2) the 32-bit address space imposes a hard 2 GB memory
    ceiling that caps the number of rows and columns processable, regardless of available
    physical RAM.

    '
  transformation: '(a) Inject OpenMP parallel directives into the per-row rendering
    loop to distribute independent row computations across available cores, converting
    O(N) sequential wall-time to O(N/P) where P is core count. (b) Migrate to a 64-bit
    platform and compile with medium code model, lifting the addressable-table ceiling
    from 2 GB to tens of GB. (c) Replace legacy search and alignment back-ends with
    modern scalable equivalents. (d) Wrap the entire multi-stage pipeline behind a
    single-query automated interface that outputs multiple figure types and interactive
    3D sessions.

    '
  invariant_exploited: 'Row-level independence in alignment rendering: each row''s
    PostScript output depends only on its own data and the fixed column schema, not
    on other rows'' rendering state, making embarrassingly parallel decomposition
    exact (no synchronization or reduction needed).

    '
  cost_paid: 'Requires a 64-bit platform with compiler support for medium code model;
    parallel rendering introduces per-core overhead and memory duplication of read-only
    rendering tables; the unified interface couples all pipeline stages, so a failure
    in any back-end (search, alignment, rendering) blocks the entire output; hard
    scale ceiling at ~2500 sequences / 4500 columns even after memory migration.

    '
  preconditions:
  - Query object must be resolvable to a searchable sequence or structural entry in
    at least one indexed database
  - Rendering tasks must be decomposable into independent per-row units with no inter-row
    data dependencies
  - Target platform must support 64-bit addressing and medium code model compilation
  - Multiple cores or processors must be available for parallel dispatch to yield
    wall-time improvement
  failure_modes:
  - Input scale exceeds 2500 aligned sequences or 4500 columns, surpassing the medium
    code model table allocation limit
  - Rendering core contains hidden inter-row dependencies (e.g., cumulative state)
    that break embarrassingly parallel decomposition
  - Platform lacks 64-bit addressing or medium code model support, reverting to 2
    GB ceiling
  - Homology search returns insufficient or no hits, leaving alignment and downstream
    rendering with degenerate input
sources:
- id: PMC-4086106
  title: Deciphering key features in protein structures with the new ENDscript server
  url: https://doi.org/10.1093/nar/gku316
solves:
- P-deciphering-key-features-in-protein-structures-with-the-
uses:
- openmp-parallel-rendering
- medium-code-model-large-allocation
- sequence-similarity-homology-search
- multiple-sequence-alignment
breaks_obstacle:
- line-by-line-rendering-bottleneck
- 32bit-address-space-memory-ceiling
- legacy-algorithm-scalability-limit
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: fcb5b27bb6d6
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 71.17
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
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 4
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** ENDscript 2 automates the extraction and rendering of primary-to-quaternary protein structure information from a single PDB entry, producing publication-quality flat figures and interactive 3D PyMOL representations with a few mouse clicks [s:002][s:028].
- **The Trick:** The pipeline replaces legacy BLAST and ClustalW2 with BLAST+ and Clustal Omega, adds OpenMP parallelization to the ESPript 3 PostScript rendering core, and migrates to an x86_64 platform with `-mcmodel=medium` to handle tables exceeding 2 GB, enabling depiction of up to 2500 aligned sequences on 4500 columns without queuing [s:014][s:015][s:017].
- **Counterfactual:** Without these upgrades, ENDscript would remain bottlenecked by line-by-line rendering and 2 GB memory limits, unable to process the exponentially growing sequence and structure databases that characterize modern bioinformatics [s:003][s:014][s:015].

## 1. What Was the Problem?
The exponential growth of sequence and structure databases raised challenging issues concerning data curation, storage, search, accessibility, and visualization [s:003]. ENDscript 1, created in 2002, facilitated generation of figures containing protein sequences and secondary structure information but could not scale to handle thousands of sequences or structures efficiently [s:004][s:005]. Researchers needed a way to extract comprehensive primary-to-quaternary structure information automatically from a single PDB entry or file, producing high-quality figures displaying multiple sequence alignment colored by residue conservation, experimental secondary structure elements, and biophysical data mapped onto interactive 3D representations [s:002][s:005]. The bottleneck was both computational—rendering large multiple sequence alignments line-by-line was slow—and architectural—legacy programs could not address memory beyond 2 GB, limiting the scale of data they could process [s:014][s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
ENDscript 1 and its contemporaries (STRAP, Aline, Jalview 2, PROMALS3D) were designed for non-interactive MSA representation and could not handle the scale of modern databases [s:004]. The rendering process constituted an execution time bottleneck because ESPript rendered MSA PostScript files line-by-line, making it impossible to rapidly depict large alignments without queuing [s:014]. Additionally, ESPript 1 and 2 ran on 32-bit platforms that could only address 2 GB of memory, which became a hard limit as the data managed by ENDscript grew proportionally to the number of sequences and structures in databases [s:015]. The legacy pipeline used BLAST and ClustalW2, which lacked the scalability, accuracy, and performance of their modern revisions [s:017]. Only two sequence databases (UniProtKB/Swiss-Prot and PDBAA) were available, insufficient for comprehensive homology searches [s:018].

## 3. What Solution Worked
ENDscript 2 was entirely re-engineered to be faster and to process information from thousands of sequences and structures through parallel programming [s:005]. The new ESPript 3 program added OpenMP parallelization directives to the PostScript rendering core routines, allowing MSA files to be rendered in parallel using as many cores/processors as the machine has, drastically reducing execution time [s:014]. ESPript 3 migrated to an x86_64 platform and was compiled with gfortran using the `-mcmodel=medium` flag to allocate tables exceeding 2 GB, essential for handling growing data volumes [s:015]. The pipeline replaced BLAST and ClustalW2 with BLAST+ and Clustal Omega, and added MAFFT and MSAProbs for improved scalability and accuracy [s:017]. Twelve complete genome databases were added, including UniProtKB/TrEMBL and PDBAA clustering at 95%, 90%, 70%, and 50% sequence identity [s:018]. ENDscript 2 generates four downloadable illustrations: flat figures with sequence, secondary structure, solvent accessibility, hydropathy, and contacts; MSA colored by conservation; and two interactive 3D PyMOL representations ('Cartoon' and 'Sausage') [s:006][s:007][s:009][s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. User submits a four-digit PDB identifier or uploaded coordinate file (NMR, crystallographic, or protein models) as query [s:006].
2. ENDscript performs sequence similarity search using BLAST+ against selected databases (UniProtKB/Swiss-Prot, PDBAA, or 12 complete genome databases) to identify homologous proteins [s:017][s:018].
3. Multiple sequence alignment is generated using Clustal Omega, MAFFT, or MSAProbs, replacing legacy ClustalW2 for improved scalability and accuracy [s:017].
4. ESPript 3 renders the MSA as PostScript using OpenMP parallelization, distributing rendering across multiple cores/processors to eliminate the line-by-line bottleneck [s:014].
5. The x86_64 platform with `-mcmodel=medium` flag allows ESPript 3 to allocate tables exceeding 2 GB, handling up to 2500 aligned sequences on 4500 columns [s:014][s:015].
6. First flat figure displays amino acid sequence with secondary structure elements (helices, β-strands, turns), solvent accessibility (blue accessible, cyan intermediate, white buried), hydropathy (pink hydrophobic, white neutral, cyan hydrophilic), and crystallographic/protein:protein/protein:ligand contacts [s:007][s:008].
7. Second flat figure adds MSA of homologous proteins colored by conservation (identical residues boxed in red, similar in yellow) with experimental secondary structure elements for proteins with known 3D structures [s:009][s:008].
8. PyMOL 'Cartoon' representation shows ribbon depiction colored by similarity scores (white low to red identity), allowing quick location of weak and strong sequence conservation areas [s:010].
9. PyMOL 'Sausage' representation shows variable tube depiction of Cα trace where tube radius is proportional to mean RMS deviation per residue between Cα pairs of superimposed homologous structures, with same white-to-red color ramping [s:010].
10. Solvent-accessible surface mapped with conservation coloring can be toggled on/off via PyMOL control panel, along with supplementary information (biological assembly, NMR models, disulfide bridges, nucleic acids, ligands, PDB SITES markers) [s:011].
11. User downloads all-in-one PyMOL `.pse` session file or `.zip` archive with `.pml` script and associated files for manual editing [s:012].
12. MSA file with secondary structure elements in Stockholm format is generated and can be examined/modified online with JalviewLite viewer [s:013].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example where we verify the tube radius calculation in the 'Sausage' representation. The tube radius is proportional to the mean RMS deviation per residue between Cα pairs of superimposed homologous structures [s:010]. Let's construct a minimal test case with two structures: query and one homolog, each with 3 residues. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# [d:toy_check] Verify ENDscript 'Sausage' tube-radius formula:
# tube radius ∝ mean RMS deviation per residue between Cα pairs [s:010]

# Query Cα coordinates (3 residues)
query_ca = np.array([[0.0, 0.0, 0.0],
                     [1.0, 0.0, 0.0],
                     [2.0, 1.0, 0.0]])

# Homolog Cα coordinates after superposition (3 residues)
homolog_ca = np.array([[0.1, 0.0, 0.0],
                       [1.2, 0.1, 0.0],
                       [2.1, 1.1, 0.1]])

# Compute per-residue RMSD (Euclidean distance for single-residue pairs)
per_residue_rmsd = np.sqrt(np.sum((query_ca - homolog_ca)**2, axis=1))

# Expected: residue 0: sqrt(0.01) = 0.1
#           residue 1: sqrt(0.04 + 0.01) = sqrt(0.05) ≈ 0.2236
#           residue 2: sqrt(0.01 + 0.01 + 0.01) = sqrt(0.03) ≈ 0.1732
expected_distances = np.array([0.1, np.sqrt(0.05), np.sqrt(0.03)])

assert np.allclose(per_residue_rmsd, expected_distances, atol=1e-10), \
    f"Per-residue RMSD failed: got {per_residue_rmsd}, expected {expected_distances}"

# Mean RMSD per residue (tube radius proportional to this)
mean_rmsd = np.mean(per_residue_rmsd)
expected_mean = np.mean(expected_distances)

assert np.isclose(mean_rmsd, expected_mean, atol=1e-10), \
    f"Mean RMSD failed: got {mean_rmsd}, expected {expected_mean}"
```
[d:toy_check]

## 6. Verification & Where It Breaks
ENDscript 2 has benefited over the past decade from a mean of 1500 unique visitors per month from more than 25 countries submitting over 14,000 jobs monthly [s:026]. The new ESPript version 3 has more than 2000 combined cross-citations in 'Web of Science' and is supported by the SBGrid Consortium (Harvard Medical School) [s:026]. Thanks to its automated pipeline and parallel programming, ENDscript can deliver most results within 1 minute [s:027]. The system handles up to 2500 aligned sequences decorated with secondary structure elements on 4500 columns without queuing [s:014]. ENDscript is open to external bioinformatics services: any biotool Web server calculating or predicting structure-related properties can interface with ENDscript by supplying a modified PDB file with REMARK records specifying keyword, minimal, and maximal values of the property [s:020][s:021]. The system breaks down when data exceeds the 2 GB table allocation limit even with `-mcmodel=medium`, or when the number of sequences/columns surpasses the 2500/4500 threshold [s:014][s:015]. No particular knowledge in bioinformatics is needed to obtain comprehensive illustrations, but demanding users can modify settings to fine-tune ENDscript to their needs [s:027].
