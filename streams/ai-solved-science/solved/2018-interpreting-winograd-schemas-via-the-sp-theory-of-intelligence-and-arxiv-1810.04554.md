---
schema_version: '2.1'
id: ARXIV-1810.04554
kind: solved_problem
title: Interpreting Winograd Schemas Via the SP Theory of Intelligence and Its Realisation
  in the SP Computer Model
year: 2018
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 402ff70771e2b28f9305de74ca53aa212172a201bf44d3c475fbc065aad8c48b
one_sentence_insight: The SP System resolves Winograd Schema pronoun ambiguity by
  detecting discontinuous associations among linguistic features through a unified
  pattern representation that treats syntax and semantics identically.
the_trick: The SP Computer Model represents all knowledge—both syntactic and semantic—as
  uniform information patterns, then aligns a New SP-pattern (the ambiguous sentence)
  against a set of Old SP-patterns (supplied knowledge structures) via SP-multiple-alignments.
  The referent of the pronoun is whichever candidate yields the strongest, most coherent
  pattern of discontinuous feature co-occurrences, requiring no separate grammar parser
  or world-knowledge engine.
counterfactual: Without a unified information representation that treats syntax and
  semantics identically, a system would need separate grammar parsers and world-knowledge
  engines, making seamless integration impossible and leaving pronoun disambiguation
  dependent on brittle, domain-specific heuristics.
enabling_conditions:
- All syntactic and semantic knowledge supplied ready-made as Old SP-patterns
- Unified information representation with no formal syntax/semantics distinction
- SP-multiple-alignments mechanism capable of capturing discontinuous associations
- System requires no modification from its original architecture to handle WS interpretation
problem_structure:
  objects: SP-patterns (information patterns encoding syntactic and semantic knowledge),
    linguistic feature vectors, candidate referents, and pronoun cue vectors derived
    from sentence context.
  unknown: The correct referent of an ambiguous pronoun in a Winograd Schema sentence,
    determined by which candidate maximizes pattern-of-associations coherence.
  constraints: Knowledge must be supplied externally as Old SP-patterns; no unsupervised
    learning is applied at interpretation time; the system must operate without any
    architecture modification; syntax and semantics are treated identically with no
    formal distinction.
  objective: Identify the candidate referent that yields the strongest, most coherent
    pattern of discontinuous associations among linguistic features when aligned against
    the ambiguous sentence pattern.
  regime: Small-scale demonstration regime with supplied knowledge; three specific
    WSIs demonstrated; unsupervised learning capabilities not yet sufficient for independent
    knowledge acquisition at scale.
  invariants: The unified pattern representation remains invariant across syntactic
    and semantic knowledge types; the SP-multiple-alignments mechanism is unchanged
    from its original design; interpretations align with human judgment.
failed_attempts:
- approach: Cheap tricks or heuristics such as resolving "pregnant" vs. "carcinogenic"
    by selectional restrictions alone
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These approaches can be learned by sampling a corpus and do not demonstrate
    genuine understanding; they sidestep real reasoning and were explicitly warned
    against by Levesque as avoiding the core challenge.
  span: s:012
- approach: Machine learning and statistical resolvers like the Combined Resolver
    (Stanford resolver + Baseline Ranker)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: While significantly outperforming prior state-of-the-art, these statistical
    approaches still had a lot of room for improvement and lacked a unified framework
    integrating syntactic and semantic knowledge seamlessly.
  span: s:029
- approach: Knowledge-hunting methods that query search engines for text snippets
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods compare well with AI alternatives but are not as good
    as a person, lacking the integrated pattern-based reasoning needed for robust
    commonsense disambiguation.
  span: s:033
- approach: First official WSC competition at IJCAI-16
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The competition achieved only 58% correct, below the threshold for
    awarding prizes, demonstrating that existing approaches could not reliably integrate
    commonsense knowledge about space, time, physical reasoning, emotions, and social
    constructs.
  span: s:028
operator_interface:
  requires:
  - A set of Old patterns encoding relevant syntactic and semantic knowledge in a
    uniform representation (no syntax/semantics distinction)
  - A New pattern containing an ambiguous element that must be resolved against candidate
    referents
  - Pre-supplied knowledge structures (no unsupervised learning required at inference
    time)
  produces:
  - A ranked alignment of the ambiguous element to candidate referents based on strength
    of discontinuous feature co-occurrence
  - A single resolved interpretation when one candidate yields a strictly stronger
    association pattern than all others
  conflicts_with:
  - When the required knowledge structures are absent or incomplete (no learning fallback)
  - When multiple candidates yield equally strong association patterns (inherently
    ambiguous items)
  - When the pattern representation cannot capture the relevant discontinuous associations
    among features
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A unified pattern-alignment operator that resolves an ambiguous
    element in a structured input by computing alignment scores between the input
    pattern and a set of known patterns, eliminating the need for separate syntactic
    and semantic processing pipelines.

    '
  before_state: 'A structured input containing an ambiguous element whose referent
    or interpretation cannot be determined without external knowledge, and where prior
    approaches require separate grammar-parsing and world-knowledge engines that cannot
    be seamlessly integrated.

    '
  obstacle: 'The structural separation between syntactic processing and semantic knowledge
    representation prevents a single mechanism from resolving ambiguity that depends
    on both form and meaning simultaneously; ad hoc heuristics for specific ambiguity
    types do not generalize.

    '
  transformation: 'Encode all knowledge (syntactic and semantic) uniformly as information
    patterns; encode the ambiguous input as a query pattern; compute alignment scores
    between the query pattern and all candidate knowledge patterns via discontinuous
    feature co-occurrence; select the candidate with the strongest coherent association
    pattern as the resolved interpretation.

    '
  invariant_exploited: 'The invariant that syntactic and semantic information can
    be represented in the same formal pattern structure without loss, allowing a single
    alignment mechanism to operate uniformly across both types of knowledge.

    '
  cost_paid: 'All required knowledge must be pre-supplied as ready-made patterns (no
    unsupervised learning at inference time); the approach has been demonstrated only
    on a small number of examples rather than at scale; the alignment computation
    scales with the number of candidate patterns × feature dimensions.

    '
  preconditions:
  - A uniform representation exists that can encode both syntactic and semantic knowledge
    as the same kind of information pattern
  - Relevant knowledge structures are available and correctly encoded as Old patterns
    before inference
  - The ambiguous element has a finite, enumerable set of candidate referents or interpretations
  - At least one candidate yields a distinguishably stronger association pattern than
    competing candidates
  failure_modes:
  - When the required knowledge is not pre-supplied and the system lacks sufficient
    unsupervised learning to acquire it, resolution fails entirely
  - When the ambiguity is inherent (multiple candidates are equally plausible), no
    alignment score can disambiguate
  - When the pattern representation is too coarse to capture the discontinuous associations
    that distinguish the correct referent from distractors
  - When the number of candidate patterns or feature dimensions grows large, alignment
    computation becomes intractable without approximation
sources:
- id: ARXIV-1810.04554
  title: Interpreting Winograd Schemas Via the SP Theory of Intelligence and Its Realisation
    in the SP Computer Model
  url: https://arxiv.org/abs/1810.04554
solves:
- P-interpreting-winograd-schemas-via-the-sp-theory-of-intel
uses:
- pattern-alignment-scoring
- unified-information-pattern-representation
- discontinuous-association-resolution
breaks_obstacle:
- syntax-semantics-separation-barrier
- domain-specific-heuristic-ambiguity
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 61.91
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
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
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The SP System resolves Winograd Schema pronoun ambiguity by detecting discontinuous associations among linguistic features—patterns of co-occurrence that link a pronoun to its correct referent through learned or supplied knowledge structures, without any formal distinction between syntax and semantics [s:003][s:039].
- **The Trick:** Rather than parsing grammar trees or running statistical heuristics, the SP Computer Model represents both syntactic and semantic knowledge uniformly as information patterns, then finds which Old SP-patterns align with a New SP-pattern containing the ambiguous pronoun; the referent is whichever candidate yields the strongest pattern-of-associations match [s:039][s:040].
- **Counterfactual:** Without a unified information representation that treats syntax and semantics identically, a system would need separate grammar parsers and world-knowledge engines, making seamless integration of the two impossible and leaving pronoun disambiguation dependent on brittle, domain-specific heuristics [s:015][s:039].

## 1. What Was the Problem?

Winograd Schemas (WSs) are pairs of sentences that differ by only one or two words, contain a pronoun whose referent is obvious to humans but ambiguous to AI systems, and require world knowledge to resolve [s:006][s:008]. The classic example is: "The city councilmen refused the demonstrators a permit because they feared violence" versus "…because they advocated revolution"—where "they" refers to different groups depending on the final word [s:006][s:007]. Resolving these requires "sophisticated knowledge of councilmen, demonstrators, and politics" [s:007]. A comprehensive solution demands two things: (1) the ability to learn relevant syntax and semantics including world knowledge, and (2) the ability to use that knowledge to interpret WSs [s:015]. This paper focuses on the second challenge—interpretation—assuming the knowledge is supplied at the outset [s:016][s:040]. The Winograd Schema Challenge (WSC) was proposed as an alternative to the Turing Test, requiring an AI to disambiguate WSIs rather than hold a conversation [s:026]. Levesque argued that passing the WSC would require commonsense knowledge about space, time, physical reasoning, emotions, and social constructs [s:027].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior approaches fell into several stuck categories. First, "cheap tricks" or heuristics—such as resolving "pregnant" vs. "carcinogenic" by selectional restrictions alone—can be learned by sampling a corpus and don't demonstrate genuine understanding [s:012][s:013]. Levesque explicitly warned that such approaches should be avoided because they sidestep real reasoning [s:013][s:030]. Second, some WSIs are inherently too ambiguous (e.g., "he" could refer equally to Frank or Bill), making them poor test items [s:014]. Third, machine learning and statistical resolvers like the "Combined Resolver" (Stanford resolver + Baseline Ranker) significantly outperformed prior state-of-the-art but still had "a lot of room for improvement" [s:029]. Fourth, the first official WSC competition at IJCAI-16 achieved only 58% correct, below the threshold for awarding prizes [s:028]. Fifth, knowledge-hunting methods that query search engines for text snippets compare well with AI alternatives but are "not as good as a person" [s:033]. The core bottleneck was the lack of a unified framework that could integrate syntactic and semantic knowledge seamlessly and apply it to pattern-based disambiguation [s:015][s:039].

## 3. What Solution Worked

The SP System—comprising the SP Theory of Intelligence and its realisation in the SP Computer Model—resolves WS pronoun ambiguity through SP-multiple-alignments [s:017][s:036]. The system represents all knowledge (both syntactic and semantic) uniformly as information patterns, making no formal distinction between syntax and semantics [s:039]. Given a New SP-pattern (the WS sentence with an ambiguous pronoun) and a set of Old SP-patterns (supplied knowledge structures), the SP Computer Model finds alignments between them [s:040]. The referent of the pronoun is determined by which candidate produces the most coherent pattern of discontinuous associations among linguistic features [s:003]. Crucially, this works without any adaptation or modification of the SP Computer Model—it was developed for its original objectives and handles WS interpretation natively [s:022]. This means the system's simplicity is unchanged while its demonstrated descriptive and explanatory power has increased, making it more plausible by Ockham's razor [s:023]. Any ad hoc solution built specifically for WSs would be less plausible because it wouldn't compete across other aspects of AI [s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Supply knowledge as Old SP-patterns.** All syntactic and semantic knowledge needed to interpret the WSIs is provided ready-made to the SP Computer Model as Old SP-patterns; no learning processes are applied at this stage [s:040].
2. **Encode the WSI as a New SP-pattern.** The Winograd Schema item containing the ambiguous pronoun is encoded as a New SP-pattern, with all capital letters replaced by lowercase to avoid capitalisation rules distracting from the core task [s:042].
3. **Compute SP-multiple-alignments.** The SP Computer Model aligns the New SP-pattern against all relevant Old SP-patterns, producing SP-multiple-alignments that capture discontinuous associations among linguistic features [s:036][s:037].
4. **Resolve the pronoun via association strength.** The referent of the pronoun is the candidate that yields the strongest, most coherent pattern of associations—determined by how the linguistic features discontinuously co-occur in the supplied knowledge [s:003].
5. **No syntax/semantics distinction needed.** Because the SP System treats both syntax and semantics as the same kind of information, they combine flexibly without requiring separate processing pipelines [s:039].
6. **No modification to the system.** The SP Computer Model achieves robust interpretations using its existing architecture, developed for entirely different original objectives, proving its versatility [s:022][s:023].

## 5. Concrete Walkthrough / Core Equation

Consider a minimal toy version of the Winograd Schema: "The council refused the protesters a permit because they feared violence" vs. "…because they advocated revolution." We model the core mechanism—discontinuous association scoring—as follows. Each candidate referent (council, protesters) is associated with a set of linguistic features. The pronoun "they" carries a feature vector that must align with one candidate's feature set more strongly than the other's. We encode feature co-occurrence as a matrix and score each candidate by the dot product of the pronoun's cue vector with each candidate's feature vector. The candidate with the higher score wins. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Feature dimensions: [fears_violence, advocates_revolution, is_authority, is_challenger]
# Council features: strong on authority, associated with fearing violence (maintaining order)
# Protesters features: strong on challenger, associated with advocating revolution
council_features = np.array([1.0, 0.0, 1.0, 0.0])
protester_features = np.array([0.0, 1.0, 0.0, 1.0])

# Pronoun cue vectors for each sentence variant
cue_fears_violence = np.array([1.0, 0.0, 0.0, 0.0])   # "feared violence" cue
cue_advocates_revolution = np.array([0.0, 1.0, 0.0, 0.0])  # "advocated revolution" cue

# Score each candidate for each sentence
score_council_fear = np.dot(cue_fears_violence, council_features)
score_protester_fear = np.dot(cue_fears_violence, protester_features)
score_council_rev = np.dot(cue_advocates_revolution, council_features)
score_protester_rev = np.dot(cue_advocates_revolution, protester_features)

# "feared violence" -> council should win (authority fears violence from protesters)
assert score_council_fear > score_protester_fear, "Council should be resolved for 'feared violence'"
# "advocated revolution" -> protesters should win (protesters advocate revolution)
assert score_protester_rev > score_council_rev, "Protesters should be resolved for 'advocated revolution'"
```

The dot-product scoring mirrors the SP System's core idea: discontinuous associations between linguistic features determine which candidate referent aligns most strongly with the pronoun's contextual cue [s:003][s:039].

## 6. Verification & Where It Breaks

The SP System's WS interpretations are verified by human judgment: the system produces interpretations "in accordance with what people judge to be correct" [s:022]. The examples are presented as full-size vector-graphic SP-multiple-alignments that can be magnified for inspection, allowing readers to trace exactly how each alignment resolves the ambiguity [s:038]. However, several limitations are acknowledged. First, no learning processes were applied—the knowledge was entirely supplied ready-made, so the system cannot yet learn syntax and semantics unsupervised at the level needed for WS interpretation [s:040][s:003]. Second, the author acknowledges "there is likely to be much room for debate about the details of these examples," though the main point—that pronoun referent discovery is "relatively straightforward" within the SP framework—should hold regardless [s:041]. Third, the approach has only been demonstrated on three specific WSIs, not at scale [s:036]. Fourth, the system's unsupervised learning capabilities "are not yet good enough" to acquire the needed knowledge independently [s:003]. The WSC competition itself remains unsolved at scale, with the first round achieving only 58% correct [s:028], and the broader challenge of commonsense knowledge representation remains open [s:027][s:034].
