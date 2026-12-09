---
schema_version: '2.1'
id: PMC-6420413
kind: solved_problem
title: 'PsychoPy2: Experiments in behavior made easy'
year: 2019
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 75666a73d0e7711cc0dc992f3fc3268e36bd36f0ba948a8d49b99cd64306da31
one_sentence_insight: PsychoPy2's Builder lets non-programmers design complex behavioral
  experiments graphically by decomposing them into timed Components, Routines, and
  Loops, then auto-generating a fully commented Python script.
the_trick: The experiment description is stored internally as standard Python objects—a
  list of Routines, each a list of Component dictionaries, plus a Flow list—and serialized
  as open-standard XML, so the graphical-to-code compilation is a straightforward
  text-generation problem. Python's object-oriented syntax makes emitting readable,
  editable scripts from these structures trivial, giving users both a graphical front-end
  and full access to the generated code.
counterfactual: Without the Builder, users would need to write Python code directly,
  which made PsychoPy inaccessible to most undergraduate psychology students who are
  often quite averse to programming, limiting adoption to a small following of Python
  enthusiasts.
enabling_conditions:
- Python's object-oriented syntax and text-handling make code generation from structured
  data straightforward
- The experiment description maps cleanly to standard Python data structures (lists
  of dictionaries)
- An open-standard XML format (.psyexp) allows portable, inspectable experiment storage
- A Code Component escape hatch allows arbitrary Python insertion at any experiment
  point
- The drawing-and-event loop synchronized to monitor refresh provides precise temporal
  control
problem_structure:
  objects: Behavioral experiments decomposed into Routines (independent timed tracks),
    each containing Components (stimuli, responses, code snippets), arranged in a
    Flow with Loops controlling repetition and randomization.
  unknown: A complete, executable experiment script that faithfully reproduces the
    graphical design with temporally precise stimulus presentation and response collection.
  constraints: Stimulus presentation must be synchronized to the monitor refresh cycle
    for temporal accuracy. The tool must be usable by non-programmers (undergraduate
    psychology students). The generated code must be human-readable, editable, and
    exportable as a standalone Python script.
  objective: Bridge the gap between graphical accessibility and full programmable
    flexibility so that researchers without programming skills can design, run, and
    extend complex behavioral experiments.
  regime: Undergraduate and working-researcher psychology labs where users are not
    computer scientists but need precise, reproducible stimulus-presentation software.
  invariants: The experiment description is always representable as a list of Routines
    (each a list of Component dictionaries) plus a Flow list. The .psyexp XML format
    is open and portable. Generated scripts are always valid Python/PsychoPy code.
failed_attempts:
- approach: Open-source Python libraries (Vision Egg, PyEPL, Expyriment, PyGaze, mPsy,
    SMILE) requiring direct programming
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These libraries all required users to write code directly, which
    limited their suitability for undergraduate teaching and excluded the majority
    of the intended user base who were not computer scientists.
  span: s:012
- approach: Commercial packages (E-Prime, Presentation) with closed-source codebases
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Commercial tools were expensive and closed-source, preventing users
    from examining or extending the underlying code to meet novel experimental needs.
  span: s:004
- approach: OpenSesame graphical interface with nested-list flow and pregenerated
    stimuli
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: OpenSesame required stimuli to be pregenerated rather than allowing
    dynamic per-frame updates, used a nested-list flow representation rather than
    a horizontal flow with loops, and did not generate exportable standalone Python
    scripts.
  span: s:022
- approach: Early PsychoPy (pre-Builder) as a Python library with basic editor
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: PsychoPy itself, though providing useful stimuli and a basic editor,
    still demanded programming skill, creating a bottleneck that prevented it from
    reaching its target users—psychology undergraduates and many working researchers.
  span: s:008
operator_interface:
  requires:
  - A task decomposable into a finite set of timed components arranged in a directed
    flow with loops
  - An internal representation expressible as nested Python data structures (lists
    of dicts)
  - A target execution environment supporting a draw-and-event loop synchronized to
    a hardware refresh cycle
  produces:
  - A fully commented, human-readable, editable script in the target language from
    a graphical description
  - An open-standard XML serialization of the experiment description portable across
    systems
  - A Code Component escape hatch allowing arbitrary user code injection at any point
    in the flow
  conflicts_with:
  - Tasks requiring round-trip editing (generated code cannot be re-imported into
    the graphical representation)
  - Tasks requiring sub-millisecond audio timing precision (third-party library latency
    introduces tens-of-ms jitter)
  - Tasks requiring version pinning to a release incompatible with the installed runtime
    version
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A declarative graphical description of a timed-component flow is
    compiled into a flat, executable script by expanding loops and emitting a synchronized
    draw-and-event loop, reducing the problem of writing a program to the problem
    of assembling a structured description.

    '
  before_state: 'A user must manually write imperative code to define timed components,
    arrange them in a flow with loops, and synchronize execution to a hardware clock—requiring
    fluency in the target programming language.

    '
  obstacle: 'The target user population lacks programming skill, creating a barrier
    that prevents adoption of a sufficiently capable but code-requiring tool; existing
    graphical alternatives either lack dynamic per-frame control or do not produce
    exportable, editable code.

    '
  transformation: 'Decompose the experiment into Routines (each a list of parameterized
    Components) and a Flow (a list of Routines and Loops), store this as nested Python
    data structures, then compile by iterating over the Flow, expanding Loops into
    repeated blocks, and emitting a flat sequence of timed draw-and-check events synchronized
    to the hardware refresh cycle.

    '
  invariant_exploited: 'The target language''s object-oriented syntax and text-handling
    capabilities make structured-description-to-source-code compilation a straightforward
    text-generation problem; the internal representation (lists of dicts) maps directly
    to executable code without an intermediate IR.

    '
  cost_paid: 'One-way compilation: generated code cannot be re-imported into the graphical
    representation, so post-generation edits break the graphical-to-code correspondence;
    audio timing precision is bounded by third-party library latency (tens of ms jitter).

    '
  preconditions:
  - The task must be decomposable into a finite set of timed components with well-defined
    onset and offset times
  - The flow structure must be expressible as a linear sequence of Routines and Loops
    (no arbitrary cyclic control flow outside Loop constructs)
  - The target runtime must support a draw-and-event loop synchronized to a hardware
    refresh cycle
  failure_modes:
  - Round-trip editing is impossible—code edits after generation cannot be reflected
    back into the graphical description
  - Audio stimulus onset latency varies by tens of milliseconds across OS/hardware
    due to third-party library dependencies
  - Version pinning fails when the requested library version is incompatible with
    the installed runtime version
sources:
- id: PMC-6420413
  title: 'PsychoPy2: Experiments in behavior made easy'
  url: https://doi.org/10.3758/s13428-018-01193-y
solves:
- P-psychopy2-experiments-in-behavior-made-easy
uses:
- graphical-to-code-compilation
- declarative-experiment-description
- loop-expansion-code-generation
breaks_obstacle:
- programming-skill-barrier-for-non-programmer-users
- closed-source-opaque-experiment-logic
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 59.53
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** PsychoPy2's Builder interface lets non-programmers design complex behavioral experiments graphically by decomposing an experiment into Routines (containing timed Components) and a Flow (containing Loops), then auto-generating a fully commented Python script from that graphical description [s:015][s:016][s:018].
- **The Trick:** The experiment description is stored internally as standard Python objects—a list of Routines, each a list of Components (dictionaries of parameters), plus a Flow list—and serialized as open-standard XML (`.psyexp`), so the graphical-to-code compilation is a straightforward text-generation problem that Python's object-oriented syntax makes easy [s:017][s:018].
- **Counterfactual:** Without the Builder, users would need to write Python code directly, which made PsychoPy inaccessible to most undergraduate psychology students who are "often quite averse to programming," limiting adoption to a small following of Python enthusiasts [s:008][s:009].

## 1. What Was the Problem?
Behavioral science researchers needed software for precise stimulus presentation and response collection, but the available options fell into two camps [s:003][s:004]. Commercial packages like E-Prime and Presentation were expensive and closed-source, preventing users from examining or extending the underlying code [s:004][s:006]. Open-source alternatives like Psychtoolbox (MATLAB-based) and early Python libraries (Vision Egg, PyEPL) were free and extensible, but required users to program their experiments directly [s:005][s:008][s:012]. PsychoPy itself, begun in 2002 as a Python library, had grown to provide useful stimuli and a basic editor, yet still demanded programming skill [s:008]. This created a bottleneck: the target users—psychology undergraduates and many working researchers—were not computer scientists, and the lack of a graphical interface meant PsychoPy could not reach them [s:009]. The core problem was bridging the gap between graphical accessibility and the full flexibility of a programmable stimulus-presentation engine [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The existing open-source Python libraries (Vision Egg, PyEPL, Expyriment, PyGaze, mPsy, SMILE) all required users to write code, which "limits their suitability for undergraduate teaching" [s:012][s:013]. OpenSesame, developed around the same time as PsychoPy's Builder, offered a graphical interface but differed in critical ways: it required stimuli to be pregenerated rather than allowing dynamic per-frame updates, used a nested-list flow representation rather than a horizontal flow with loops, and did not generate exportable standalone Python scripts [s:022]. Commercial tools like E-Prime were closed-source, so researchers could not inspect or extend the code to meet novel experimental needs [s:004][s:006]. The bottleneck was not raw capability—Python and the hardware were sufficient—but the interface barrier: without a graphical front-end that generated real, editable, exportable code, the tool remained locked behind a programming-skill wall that excluded the majority of its intended user base [s:008][s:009][s:013].

## 3. What Solution Worked
PsychoPy2 introduced the Builder interface, a graphical experiment-creation environment where users assemble experiments from Components (stimuli, responses, code snippets) placed into Routines, arranged along a Flow with Loops for trial repetition and randomization [s:014][s:016]. The Builder generates a well-formatted, heavily commented Python script from the graphical description, which users can inspect, learn from, and adapt [s:018][s:020]. A Code Component allows insertion of arbitrary Python at any point in the experiment, balancing ease of use with full flexibility [s:021]. The experiment description is stored as open-standard XML (`.psyexp` format) and internally as standard Python objects, making the format portable and inspectable [s:017]. Additional features included version pinning via `useVersion()` for reproducibility, dynamic per-frame stimulus parameter updates, `ElementArrayStim` for GPU-accelerated rendering of hundreds of objects, rating scales, improved movie playback, and dual Python 2/3 support [s:034][s:039][s:037][s:038][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The user creates an experiment graphically in the Builder by adding Components (stimuli, keyboard responses, code snippets) into Routines, which behave like independent tracks with their own onset and offset times [s:014][s:016].
2. The Flow panel arranges Routines sequentially and wraps them in Loops that control repetition, randomization, or complex designs like interleaved staircases [s:016][s:025].
3. Internally, the experiment is stored as a Python list of Routines, each a list of Components (dictionaries of parameters), plus a Flow list—standard Python data structures that map directly to executable code [s:017].
4. The Builder compiles this description into a well-formatted, heavily commented Python/PsychoPy script at the click of a button, leveraging Python's text-handling and object-oriented syntax [s:018][s:020].
5. The generated script runs a drawing-and-event loop synchronized to the monitor's refresh cycle, ensuring temporally accurate and precise stimulus presentation [s:031].
6. Users can insert Code Components to execute arbitrary Python at any point (experiment start, trial start, every refresh), extending the graphical interface without leaving it [s:021].
7. The `.psyexp` XML format is open and portable; any system that can parse simple XML could theoretically interpret the experiment description [s:017].
8. Version pinning via `useVersion()` lets users freeze an experiment to a specific PsychoPy version, ensuring reproducibility even as the library evolves [s:034][s:035].

## 5. Concrete Walkthrough / Core Equation
Consider a simple experiment with two Routines ("fixation" and "trial") and one Loop repeating the trial 3 times with a random condition order [d:toy_check]. Internally, PsychoPy stores this as a list of Routine objects, each containing a list of Component dictionaries, plus a Flow list with a Loop entry [s:017]. The Builder then generates Python code by iterating over the Flow, expanding Loops, and emitting a draw-and-check loop for each Routine synchronized to screen refresh [s:018][s:031]. Below is a minimal simulation of this compilation logic: the experiment description (nested Python structures) is compiled into a flat sequence of timed events, verifying that a Loop of 3 trials with 2 conditions produces exactly 6 stimulus-onset events in the generated script [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Experiment description as internal Python objects [s:017]
components_fixation = [{"type": "Text", "text": "+", "duration": 0.5}]
components_trial = [{"type": "Image", "image": "stim.jpg", "duration": 1.0}]
routines = [components_fixation, components_trial]
flow = [
    {"type": "routine", "name": "fixation"},
    {"type": "loop", "routine_idx": 1, "n_reps": 3, "conditions": ["A", "B"]},
]

# Compile: expand flow into flat event sequence
events = []
for item in flow:
    if item["type"] == "routine":
        for comp in routines[0]:
            events.append({"routine": "fixation", "comp": comp["type"]})
    elif item["type"] == "loop":
        for rep in range(item["n_reps"]):
            for cond in item["conditions"]:
                for comp in routines[item["routine_idx"]]:
                    events.append({"routine": "trial", "cond": cond, "comp": comp["type"]})

# Verify: 1 fixation event + 3 reps * 2 conditions * 1 component = 7 total
assert len(events) == 7, f"Expected 7 events, got {len(events)}"
assert events[0]["routine"] == "fixation"
assert all(e["routine"] == "trial" for e in events[1:])
assert len([e for e in events if e["comp"] == "Image"]) == 6
```

## 6. Verification & Where It Breaks
The Builder's goals were validated through adoption: user numbers grew from a few hundred regular users in 2009 to tens of thousands per month by 2018 [s:030]. At the University of Nottingham, 31 of 60 surveyed undergraduates preferred PsychoPy to E-Prime, and 52 reported they could create a study on their own after five sessions [s:024]. The original PsychoPy paper accumulated over 1,800 citations, most from empirical studies using the software for stimulus presentation [s:028]. However, temporal precision for sound stimuli remains a limitation: there can be a lag of up to tens of milliseconds in sound onset, with trial-to-trial variability, because sound presentation relies on third-party libraries whose performance varies across operating systems and hardware [s:032]. The version-pinning system also has limits: a user cannot request a PsychoPy version incompatible with their installed Python version (e.g., requesting PsychoPy 1.84.0 under Python 3, since Python 3 compatibility was only added in PsychoPy 1.90.0) [s:036]. The Builder's code generation is a one-way road—scripts cannot be converted back into the graphical representation [s:020].
