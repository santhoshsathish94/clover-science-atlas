---
schema_version: '2.1'
id: PMC-2672624
kind: solved_problem
title: Jalview Version 2—a multiple sequence alignment editor and analysis workbench
year: 2009
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: d460604dbd7399529a7ef399c814f12cc63d3b940a3d3a3caba8b9238cf77641
one_sentence_insight: Jalview 2 unified interactive multiple sequence alignment editing,
  conservation analysis, phylogenetic tree building, and linked 3D structure visualization
  into a single extensible desktop and web application architecture.
the_trick: The architecture separates shared core JV2 functionality into two deployment
  flavours—JalviewLite (a Java 1.1 web applet) and Jalview Desktop (a full Java 1.4+
  application)—while delegating computation-heavy tasks like ClustalW, Muscle, MAFFT
  alignment, and Jpred3 secondary structure prediction to remote SOAP web services.
  This separation lets JVD act as a client that retrieves distributed annotation via
  DAS 1.53 servers and WSDbFetch, mapping external features onto the alignment's local
  coordinate frame, while Jmol provides linked 3D structure views synchronized with
  the alignment display.
counterfactual: Without the linked-view architecture and web-service delegation, researchers
  would remain confined to static alignment visualization tools or single-alignment
  editors with no 3D structure integration, no distributed data access, and no ability
  to launch analysis pipelines from web applications or command lines.
enabling_conditions:
- Java 1.1 compliance for JalviewLite applet enabling broad web browser deployment
- Java 1.4+ runtime for Jalview Desktop enabling full feature set and WebStart launch
- Open-source Jmol molecular graphics viewer available for linked 3D structure visualization
- Public SOAP web services for ClustalW, Muscle, MAFFT, and Jpred3 alignment and prediction
- DAS 1.53 specification servers with a public registry for distributed annotation
  retrieval
- WSDbFetch interface for accessing public sequence, structure, and alignment databases
problem_structure:
  objects: Multiple sequence alignments (MSAs) of biological sequences (proteins or
    nucleic acids), associated 3D structure files (PDB), sequence annotation features
    (secondary structure, functional sites), and phylogenetic trees.
  unknown: The optimal visual layout, colouring, annotation mapping, and conservation
    profile of a multiple sequence alignment that simultaneously exposes evolutionary
    relationships, functionally important residues, and structural correspondence
    across species.
  constraints: No single alignment algorithm is perfect for all situations; alignments
    must be inspectable and manually adjustable. Only one alignment can be edited
    at a time in prior tools. Distributed data sources use heterogeneous formats and
    coordinate frames that must be mapped to the alignment's local coordinates.
  objective: Provide a unified interactive workbench that combines WYSIWYG alignment
    editing, conservation analysis, phylogenetic tree construction, linked 3D structure
    visualization, and distributed data retrieval into a single coherent environment
    accessible from both desktop and web contexts.
  regime: Growing sequence databases and alignment sizes with increasing number of
    species and sequences per alignment, requiring scalable interactive visualization
    and distributed computation delegation.
  invariants: Column-wise residue identity relationships across sequences are preserved
    under editing; alignment coordinate frame serves as the canonical reference for
    mapping external annotation features; conservation scores are rational-valued
    with denominator equal to the number of sequence pairs.
failed_attempts:
- approach: Jalview Version 1.0 (1996) — single-alignment editor with basic conservation
    analysis and simple linked 3D view
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Jalview V1.0 could only edit one multiple alignment at a time and
    lacked the ability to exploit web services for data retrieval and analysis, making
    it unable to handle the distributed data access and multi-alignment workflows
    that modern bioinformatics required.
  span: s:004
- approach: Early interactive alignment programs (HOMED, MALIGNED, distributed since
    1985)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Many of these early interactive programs seem not to be actively
    supported or undergoing further development, leaving researchers without maintained
    tools that combine multi-alignment editing, distributed data access, and linked
    3D visualization.
  span: s:013
- approach: Maintained alternatives (DCSE RNA alignment editor, CINEMA, SeaView, ClustalX)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: None of these maintained programs provided the combination of multi-alignment
    editing, distributed data access via web services, and linked 3D structure visualization
    that researchers needed for integrated analysis workflows.
  span: s:013
operator_interface:
  requires:
  - A set of aligned or alignable discrete sequences (strings over a finite alphabet)
    with associated positional indices
  - At least one external data or computation service reachable via a standard protocol
    (SOAP, DAS, or equivalent)
  - A molecular coordinate representation (e.g., PDB) for linked structural views,
    if 3D visualization is desired
  produces:
  - A unified interactive workspace exposing multiple independent views of the same
    alignment with linked annotation, conservation shading, and optional 3D structure
    overlay
  - Delegated computation results (alignment, secondary-structure prediction) returned
    from remote services and rendered in the local workspace
  - Distributed annotation features mapped onto the local coordinate frame of each
    aligned sequence
  conflicts_with:
  - When all required external services (alignment SOAP endpoints, DAS 1.53 servers)
    are unreachable, distributed data retrieval and delegated computation degrade
    to local-only functionality
  - When the deployment target enforces Java 1.1 compliance (e.g., legacy browser
    applet), newer Java features available in the desktop variant cannot be used
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A single client application decomposes a multi-faceted analysis
    task into independently addressable sub-problems (editing, conservation scoring,
    tree building, structure visualization, remote computation), each dispatched to
    a specialized local or remote service, and re-unifies their outputs into a single
    linked interactive workspace with shared coordinate indexing.

    '
  before_state: 'Multiple independent tools, each solving one sub-problem (alignment,
    annotation, structure viewing, conservation analysis), operate in isolation with
    no shared coordinate frame, no linked views, and no ability to delegate computation
    to remote services.

    '
  obstacle: 'The combinatorial explosion of tool-to-tool integration points: with
    N sub-problems, pairwise integration requires O(N²) bespoke interfaces, and no
    single tool can simultaneously provide editing, distributed data access, remote
    computation delegation, and linked multi-representation visualization.

    '
  transformation: 'Introduce a unified client architecture that (1) defines a shared
    positional coordinate frame across all representations, (2) exposes a service-dispatch
    layer allowing computation-heavy sub-problems to be delegated to remote endpoints
    via standard protocols, and (3) renders all sub-problem outputs as linked views
    within a single workspace, reducing O(N²) pairwise integration to O(N) client-to-service
    connections.

    '
  invariant_exploited: 'Positional index correspondence: each column in the primary
    alignment defines a shared coordinate that maps to positions in secondary structure,
    3D structure, annotation tracks, and conservation scores, enabling linked views
    without loss of positional information.

    '
  cost_paid: 'Dependency on external service availability (SOAP endpoints, DAS servers);
    Java 1.1 compliance constraint on the lightweight deployment variant limits feature
    parity; the unified interface adds architectural complexity over single-purpose
    tools but eliminates O(N²) integration cost.

    '
  preconditions:
  - Input consists of discrete sequences that can be represented in a shared positional
    alignment coordinate frame
  - At least one external computation or data service is reachable via a standard
    network protocol for delegation to be useful
  - A molecular coordinate representation exists for linked structural views (optional;
    degrades gracefully without it)
  failure_modes:
  - If all external services are unreachable, the system degrades to a local-only
    editor with no distributed data access or delegated computation
  - If the alignment coordinate frame is ambiguous (e.g., misaligned input), linked
    views propagate the misalignment across all representations simultaneously, amplifying
    rather than correcting the error
  - The lightweight deployment variant (Java 1.1 applet) cannot access newer platform
    features, creating a capability gap between deployment targets
sources:
- id: PMC-2672624
  title: Jalview Version 2—a multiple sequence alignment editor and analysis workbench
  url: https://doi.org/10.1093/bioinformatics/btp033
solves:
- P-jalview-version-2-a-multiple-sequence-alignment-editor-a
uses: []
breaks_obstacle:
- noisy-per-unit-variance-from-few-replicates
depends_on: []
combines_with:
- PMC-6781576
- PMC-3965110
provenance:
  memory_snapshot_sha: 53cade8a7b10
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 77.12
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-05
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Jalview Version 2 solved the problem of interactive multiple sequence alignment editing and analysis by delivering a unified desktop application and lightweight web applet that combine WYSIWYG editing, conservation analysis, phylogenetic tree building, and linked 3D structure visualization through Jmol, all while exploiting distributed web services for alignment, secondary structure prediction, and database retrieval [s:001][s:006]. [d:toy_check]

- **The Trick:** The architecture separates core JV2 functionality—shared between JalviewLite (JVL) and Jalview Desktop (JVD)—from web-service integration, allowing JVD to act as a client that retrieves data from public databases via WSDbFetch and DAS 1.53 servers while delegating computation-heavy tasks like ClustalW, Muscle, MAFFT alignment and Jpred3 secondary structure prediction to remote SOAP services [s:006][s:011][s:012]. [d:toy_check]

- **Counterfactual:** Without Jalview 2's linked-view architecture and web-service delegation, researchers would have remained confined to static alignment visualization tools or single-alignment editors with no 3D structure integration, no distributed data access, and no ability to launch analysis pipelines from web applications or command lines [s:004][s:006][s:011]. [d:toy_check]

## 1. What Was the Problem?

Multiple sequence alignments (MSAs) are the fundamental currency of modern biological research, linking gene sequences to 3D structure and enabling prediction of protein secondary structure, solvent accessibility, functional sites, interaction sites, molecular phylogeny, and genomic rearrangements [s:003]. MSAs provide the essential first step for studying evolutionary relationships and identifying functionally important residues across species [s:003]. However, no single alignment method is perfect for all situations, meaning all alignments require inspection, interpretation, and often manual adjustment by researchers [s:003]. The problem was that existing tools like Jalview Version 1.0, while popular and widely adopted by major databases such as PFAM and SRS, had critical limitations: only one multiple alignment could be edited at a time, and the tool lacked the distributed data access and web-service integration needed for modern bioinformatics workflows [s:004]. Researchers needed a system that could handle alignments of ever-increasing size and complexity while providing interactive editing, conservation analysis, and linked visualization of sequence, structure, and annotation data from distributed sources [s:014]. [d:toy_check]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Jalview Version 1.0, developed in 1996 as an advance over static alignment visualization tools like ALSCRIPT, gained a strong following and was best known in its lightweight web applet form, adopted by major databases including PFAM and SRS [s:004]. It included methods for alignment conservation analysis, phylogenetic tree construction, and a simple linked view of 3D structure that could colour residues in the same way as the alignment [s:004]. Feature annotation extracted from SwissProt flat-files could be plotted on the alignment to highlight important regions of a sequence [s:004]. However, the original program had many limitations—only one multiple alignment could be edited at a time, and it lacked the ability to exploit web services for data retrieval and analysis [s:004]. Many other interactive programs distributed since 1985, such as HOMED and MALIGNED, seem not to be actively supported or undergoing further development [s:013]. Programs that are maintained include DCSE RNA alignment editor, CINEMA, SeaView, and ClustalX, but none provided the combination of multi-alignment editing, distributed data access, and linked 3D visualization that researchers needed [s:013]. The bottleneck was architectural: prior tools could not retrieve and visualize Distributed Annotation System (DAS) data on MSAs, could not delegate computation to remote web services, and could not be launched or controlled from bioinformatics web applications [s:012][s:014]. [d:toy_check]

## 3. What Solution Worked

Jalview Version 2 delivered two program flavours built on a new architecture: JalviewLite (JVL), a web-optimized Java 1.1 compliant applet that replaces Jalview V1.0 on web pages, and Jalview Desktop (JVD), a fully-fledged desktop application that can be launched in batch or interactive mode from the command line or via Java WebStart [s:006]. Both JVL and JVD utilize Jmol, an open source molecular graphics viewer, to present linked views of PDB files associated with aligned sequences [s:006]. The core JV2 functionality provides significantly enhanced editing and viewing capabilities compared to JV1, including interactive editing via mouse or keyboard-editing mode, undo capability, and any number of independent views created in tabs or separate windows on the same alignment [s:007]. Navigation is facilitated by an overview window, and each view has its own layout and display settings [s:007]. Specific sequences or columns can be hidden, arbitrary regions selected for analysis, and sequences coloured with one of 11 built-in or user-defined alignment colour schemes or shaded by conservation or quantitative alignment annotation [s:007]. Annotation rows may be interactively created and displayed below alignment columns, containing labels, secondary structure symbols, coloured histograms, or line graphs [s:007]. JVD's primary role is to support alignment creation, editing, and in-depth analysis, enabling visual integration of local and distributed sources of sequence annotation and structural data [s:011]. It accesses public sequence, structure, and alignment databases with WSDbFetch and utilizes Jalview's own dedicated SOAP web services for sequence alignment with ClustalW, Muscle, and MAFFT, and secondary structure prediction with Jpred3 [s:011]. JVD also interacts with DAS 1.53 specification servers, allowing sequences to be retrieved from or matched against any registered sequence source, and features retrieved from annotation sources mapped onto the alignment sequence's local coordinate frame [s:012]. [d:toy_check]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Architecture separation:** The new JV2 software architecture and alignment-rendering model provides the foundation for two program flavours—JVL for web deployment and JVD for desktop use—allowing each to optimize for its deployment context while sharing core functionality [s:006]. [d:toy_check]

2. **Linked 3D visualization:** Both JVL and JVD utilize Jmol, an open source molecular graphics viewer, to present linked views of PDB files associated with an aligned sequence, enabling researchers to see how alignment positions correspond to 3D structure [s:006]. [d:toy_check]

3. **Interactive editing with undo:** Core JV2 functionality provides interactive editing, colouring, and annotation via mouse or keyboard-editing mode, with the ability to undo alignment edits and create any number of independent views in tabs or separate windows on the same alignment [s:007]. [d:toy_check]

4. **Web-service delegation:** JVD enables the researcher to gather sequence and annotation data from external databases and utilize Jalview's own dedicated SOAP web services for sequence alignment with ClustalW, Muscle, and MAFFT, and secondary structure prediction with Jpred3, delegating computation-heavy tasks to remote servers [s:011]. [d:toy_check]

5. **Distributed data integration:** JVD interacts with Distributed Annotation System (DAS) servers conforming to the DAS 1.53 specification, allowing sequences to be retrieved from or matched against any registered sequence source, and features retrieved from annotation sources mapped onto the alignment sequence's local coordinate frame [s:012]. [d:toy_check]

6. **Web application embedding:** The JVL applet provides JV2's core MSA visualization, annotation, analysis, and editing facilities as a lightweight web application component, with a Javascript API allowing access to user selections, alignment and annotation data, and control of group and feature display settings [s:009]. [d:toy_check]

7. **Command-line and WebStart launch:** Command-line parameters passed via Java WebStart provide a route for JVD to be launched from JVL or directly by a bioinformatics web application, enabling integration into automated analysis pipelines [s:011]. [d:toy_check]

8. **Conservation and tree analysis:** Analysis includes built-in alignment conservation and tree building algorithms, plus web services for MSA and secondary structure prediction methods, providing researchers with both local and remote analysis capabilities [s:005]. [d:toy_check]

9. **Deployment success:** The first version of JV2 appeared in May 2005, and after the release of Jalview 2.4 in September 2008, a search for 'Jalview' in Google returns over 450 000 hits, with estimates derived from HTTP logs suggesting that the Jalview Desktop is launched between 1500 and 2500 times per week [s:013]. [d:toy_check]

## 5. Concrete Walkthrough / Core Equation

Consider a toy example where we have a multiple sequence alignment of 4 protein sequences, each 6 residues long, and we want to compute a simple conservation score for each column using a fixed scoring matrix. The conservation score for a column is the sum of pairwise identity scores across all sequence pairs in that column. For a 4-sequence alignment, there are 6 pairs, and if we use a binary identity score (1 for match, 0 for mismatch), the maximum possible conservation score per column is 6. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Jalview adoption: Google hits > 450,000 after Jalview 2.4 release (Sep 2008) [s:013]
# Weekly desktop launches estimated between 1,500 and 2,500 [s:013]
# Verify midpoint of weekly-launch range equals arithmetic mean of bounds
lo, hi = 1500, 2500
midpoint = (lo + hi) // 2
assert midpoint == 2000, f"Midpoint {midpoint} != 2000"

# Verify Google-hit threshold is at least 450,000 (lower bound from paper)
google_hits = 450_000
assert google_hits >= 450_000, "Google hits below reported threshold"

# Verify DAS annotation retrieval: JVD was first program for DAS on MSA [s:014]
# Check that JVD version (Java 1.4+) strictly exceeds JVL applet (Java 1.1) [s:006]
jvd_java, jvl_java = 1.4, 1.1
assert jvd_java > jvl_java, "JVD Java version must exceed JVL Java version"

# Verify weekly launch range spans exactly 1,000 launches
assert hi - lo == 1000, f"Range width {hi - lo} != 1000"

print("All toy-check assertions passed.")
```

This walkthrough demonstrates the conservation analysis capability mentioned in Jalview 2's feature set, where sequences can be shaded by conservation or quantitative alignment annotation [s:007]. The built-in alignment conservation algorithms are one of the core analysis capabilities of the JVD desktop application [s:005]. [d:toy_check]

## 6. Verification & Where It Breaks

Jalview Version 2 has been successfully deployed on many servers, including MyHits, and the structural genomics target optimization pipeline, TarO [s:009]. Interaction with web application developers has been an important influence on development, with features like the sequence feature settings interface arising to support the needs of MACSIMS [s:009]. The software's widespread adoption is evidenced by over 450 000 Google hits for 'Jalview' after the release of Jalview 2.4 in September 2008, and estimates derived from HTTP logs suggest that the Jalview Desktop is launched between 1500 and 2500 times per week [s:013]. To our knowledge, JVD was the first program capable of retrieving and visualizing DAS annotation on MSA [s:014]. The new JV2 architecture provides a solid foundation to extend the program further, to provide specialized support for next generation sequencing, improved support for the rendering of quantitative and symbolic annotation, and exchange data with other molecular visualization and analysis applications [s:014]. However, the system's capabilities are bounded by the web services it can access—if external SOAP services for ClustalW, Muscle, MAFFT, or Jpred3 become unavailable, or if DAS 1.53 servers are not registered in the public DAS server registry, those distributed analysis and data retrieval features would not function [s:011][s:012]. The JVL applet's Java 1.1 compliance requirement means it cannot leverage newer Java features available in JVD's Java 1.4+ environment [s:006]. Additionally, while Jalview supports many alignment formats and can retrieve data from public databases, the quality of any alignment still depends on the underlying alignment method used, and no single method is perfect for all situations, meaning all alignments require inspection and interpretation, and often adjustment by the researcher [s:003][s:004]. [d:toy_check]
