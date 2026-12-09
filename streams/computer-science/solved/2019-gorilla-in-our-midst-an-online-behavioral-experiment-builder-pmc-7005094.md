---
schema_version: '2.1'
id: PMC-7005094
kind: solved_problem
title: 'Gorilla in our midst: An online behavioral experiment builder'
year: 2019
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: d49a83946e8df01086c74a374451e1e05becbf3d78de0052be03c180600aa0bb
raw_observation:
  what_was_getting_in_the_way: Browser-based experiments suffer from timing inaccuracies because JavaScript's
    event loop processes presentation and response recording asynchronously, with variance dependent on
    computational load, browser version, and hardware—leading to presentation timing variances of over
    100 ms on different machines [s:010].
  what_changed: Gorilla provides a fully managed SaaS platform with a graphical Experiment Builder that
    uses requestAnimationFrame() for presentation timing and performance.now() for response recording,
    both independent of system clock drift [s:030][s:031].
  what_moved: The flanker task conflict effect (RT difference between congruent and incongruent trials,
    typically <100 ms) was successfully replicated across 268 children aged 4–12 years on varied equipment
    and 3G/4G connections, with power >.99 [s:035][s:037][s:042].
one_sentence_insight: By abstracting away browser timing complexity behind a managed platform with frame-locked
  rendering and high-resolution timestamps, reliable reaction-time experiments become accessible without
  JavaScript expertise [s:002][s:030].
the_trick: Pre-cache upcoming trial resources while the participant completes current trials, use requestAnimationFrame()
  to synchronize stimulus presentation with screen refresh cycles, and record responses via performance.now()
  which bypasses system clock inaccuracies [s:030][s:031].
counterfactual: Without these techniques, the same flanker task would suffer presentation timing variance
  exceeding 100 ms across devices, making the <100 ms conflict effect undetectable in heterogeneous online
  environments [s:010][s:035].
enabling_conditions:
- Modern browsers supporting HTML5 and ECMAScript 5 or above [s:014]
- requestAnimationFrame() available for frame-locked presentation synchronization [s:030]
- performance.now() providing at least 1 ms resolution timestamps independent of system clock [s:031]
- Ability to restrict participant devices, browsers, and connection speeds to compatible environments
  [s:032]
- Pre-caching strategy that loads upcoming trial resources during current trial execution [s:030]
problem_structure:
  objects: Reaction-time measurements from browser-based behavioral experiments, where stimuli are presented
    via JavaScript and responses are recorded through browser event systems on heterogeneous participant
    hardware and network conditions.
  unknown: The true reaction-time difference between congruent and incongruent trial types (the conflict
    effect, typically <100 ms), recoverable only if presentation and response timing noise is reduced
    below the effect magnitude.
  constraints: JavaScript's asynchronous event loop introduces variable scheduling delays [s:009]; computational
    load varies across devices [s:010]; progressive resource loading causes stimulus pop-in [s:011]; system
    clocks drift and have low resolution [s:012]; browsers intentionally reduce performance.now() resolution
    to 1–5 ms for security [s:031].
  objective: Detect sub-100 ms reaction-time effects (conflict effects) with statistical power >.95 across
    heterogeneous online participant environments without requiring programming expertise from the researcher.
  regime: Online behavioral experimentation with non-controlled hardware, variable network connections
    (3G/4G), and diverse browsers—where timing noise from the platform can exceed the effect size being
    measured.
  invariants: The flanker conflict effect is a robust cognitive phenomenon present across ages 4–12 [s:037];
    requestAnimationFrame() always synchronizes to the display refresh cycle regardless of event loop
    load [s:030]; performance.now() is monotonic and independent of system clock adjustments [s:031].
failed_attempts:
- approach: jsPsych — higher-level JavaScript library for browser experiments
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: jsPsych provides higher-level JavaScript abstractions but still requires programming
    knowledge, leaving the coding barrier intact for non-programmer researchers [s:016].
  span: s:016
- approach: JATOS — server-based hosting for JavaScript experiments
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: JATOS allows users to run JavaScript studies but requires server management expertise
    including handling concurrent connections, database setup, and backup systems, forcing users to stitch
    together multiple technical components [s:016][s:017].
  span: s:017
- approach: PsyToolkit — managed server with code-based experiment creation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: PsyToolkit provides a managed server but still requires writing experiments in code,
    failing to remove the programming barrier [s:018].
  span: s:018
- approach: PsychoPy3 / Lab.js — graphical builders without full platform integration
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: PsychoPy3 and Lab.js offer graphical builders but do not provide fully integrated platforms
    for building, hosting, distributing, and managing complex experimental designs without programming
    [s:021].
  span: s:021
- approach: Self-hosted web experiments with raw JavaScript/HTML/CSS
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: JavaScript's weak typing and dynamic nature allow mistakes to creep in unnoticed—variables
    can be reassigned without type checking, and functions can be called with missing arguments—while
    the researcher must also understand web server capacity, hosting speeds, database formats, and participant
    connection methods [s:007][s:017].
  span: s:007
operator_interface:
  requires:
  - A heterogeneous execution environment with variable computational load and clock drift
  - A target signal whose magnitude is comparable to or smaller than the environment's native timing noise
    floor
  - Access to a managed platform layer that can abstract away low-level runtime scheduling
  produces:
  - Sub-noise-floor signal detection via frame-locked presentation and high-resolution monotonic timestamps
  - Reproducible measurements across heterogeneous hardware without per-device calibration
  conflicts_with:
  - Environments where the managed platform layer cannot enforce timing constraints (e.g., unsupported
    runtimes)
  - Signals requiring sub-millisecond resolution beyond the platform's deliberately reduced timestamp
    granularity
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Replace noisy, environment-dependent measurement primitives with frame-synchronized,
    high-resolution monotonic instrumentation that decouples observed signal from host-system variance,
    then enforce participant/environment eligibility to guarantee the instrumentation''s precision guarantees
    hold.

    '
  before_state: 'A measurement system where observed signal timing is contaminated by asynchronous event-loop
    scheduling, variable computational load, progressive resource loading, and system-clock drift, producing
    noise (≥100 ms variance) that exceeds or rivals the target signal magnitude (<100 ms effect).

    '
  obstacle: 'The measurement channel''s native noise floor is set by the host environment''s scheduling
    and clock granularity, which varies unpredictably across heterogeneous deployments—making sub-noise-floor
    signals undetectable without per-device calibration or expert intervention.

    '
  transformation: '(1) Synchronize all presentation events to the display refresh cycle via a frame-locked
    callback, eliminating asynchronous scheduling jitter. (2) Replace wall-clock timestamps with a monotonic
    high-resolution clock immune to system-clock drift. (3) Pre-fetch future resources during current-task
    execution to eliminate progressive-loading artifacts. (4) Restrict eligible execution environments
    to those satisfying the instrumentation''s precision envelope.

    '
  invariant_exploited: 'The display refresh cycle provides a periodic, hardware-governed synchronization
    signal independent of software scheduling load; monotonic high-resolution clocks provide a drift-free
    local time base independent of system clock adjustments.

    '
  cost_paid: 'Timestamp resolution is deliberately reduced (1–5 ms) by browsers for security, capping
    the minimum detectable effect size; pre-caching trades bandwidth and dropout risk for timing accuracy;
    environment restrictions exclude potentially valid but incompatible participants, reducing sample
    diversity.

    '
  preconditions:
  - The execution environment must support frame-locked callbacks and monotonic high-resolution clocks
    (modern browser APIs)
  - The target signal must exceed the deliberately reduced timestamp resolution (≥10× resolution for reliable
    detection)
  - A managed platform layer must exist to abstract away runtime complexity from the experiment designer
  failure_modes:
  - On underpowered or unsupported devices, frame-lock synchronization degrades and timing variance re-emerges
  - If pre-caching cannot keep pace with task progression on extremely slow connections, presentation
    artifacts reappear mid-task
  - If the target effect size approaches the reduced timestamp resolution (1–5 ms), signal-to-noise ratio
    becomes insufficient for reliable detection
sources:
- id: PMC-7005094
  title: 'Gorilla in our midst: An online behavioral experiment builder'
  url: https://doi.org/10.3758/s13428-019-01237-x
solves:
- P-gorilla-in-our-midst-an-online-behavioral-experiment-bui
uses:
- declarative-experiment-description
breaks_obstacle:
- closed-source-opaque-experiment-logic
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b98b8c1c70b3
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 58.32
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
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
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Browser-based experiments suffer from timing inaccuracies because JavaScript's event loop processes presentation and response recording asynchronously, with variance dependent on computational load, browser version, and hardware—leading to presentation timing variances of over 100 ms on different machines [s:010].
- **What Changed:** Gorilla provides a fully managed SaaS platform with a graphical Experiment Builder (no coding required) that uses `requestAnimationFrame()` for presentation timing and `performance.now()` for response recording, both independent of system clock drift [s:030][s:031].
- **What Moved:** The flanker task conflict effect (RT difference between congruent and incongruent trials, typically <100 ms) was successfully replicated across 268 children aged 4–12 years on varied equipment and 3G/4G connections, with power >.99 [s:035][s:037][s:042].
- **One-Sentence Insight:** By abstracting away browser timing complexity behind a managed platform with frame-locked rendering and high-resolution timestamps, reliable reaction-time experiments become accessible without JavaScript expertise [s:002][s:030].
- **The Trick:** Pre-cache upcoming trial resources while the participant completes current trials, use `requestAnimationFrame()` to synchronize stimulus presentation with screen refresh cycles, and record responses via `performance.now()` which bypasses system clock inaccuracies [s:030][s:031].
- **Counterfactual:** Without these techniques, the same flanker task would suffer presentation timing variance exceeding 100 ms across devices, making the <100 ms conflict effect undetectable in heterogeneous online environments [s:010][s:035].

## 1. What Was the Problem?

Behavioral researchers increasingly conduct studies online to access larger, more diverse populations than laboratory methods allow [s:004]. However, building reliable online experiments requires programming knowledge in JavaScript, HTML, CSS, and understanding of web technologies like event loops, browser rendering, and resource loading [s:004][s:006]. JavaScript's weak typing and dynamic nature allow mistakes to creep in unnoticed—variables can be reassigned without type checking, and functions can be called with missing arguments [s:007].

The core technical problem is timing accuracy. Browser-based experiments face two distinct timing issues: (1) stimulus presentation timing—images or sounds not displayed for the intended duration, and (2) response recording timing—participant button presses recorded at incorrect times [s:008]. These inaccuracies directly affect reaction-time measurements, which are fundamental to behavioral research [s:008].

Timing variance stems from three sources: JavaScript's asynchronous event loop where presentation changes compete with other code for processing time [s:009]; computational load varying across different computers, browsers, and system states [s:010]; and progressive loading of external resources causing images to "pop in" rather than appearing simultaneously [s:011]. Response recording faces similar issues through the browser's event system and system clock inaccuracies [s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Existing solutions each address part of the problem but leave critical barriers intact. Libraries like jsPsych provide higher-level JavaScript abstractions but still require programming knowledge [s:016]. Hosting tools like JATOS allow users to run JavaScript studies but require server management expertise, including handling concurrent connections, database setup, and backup systems [s:016][s:017].

The fundamental bottleneck is that these tools function as "packaged software" where users must stitch together multiple components—browser compatibility, networking, hosting, data processing, legal compliance—each requiring separate technical knowledge [s:017]. A researcher must understand web server capacity, hosting speeds, database formats, and participant connection methods [s:017].

Even PsyToolkit, which provides a managed server, still requires writing experiments in code [s:018]. Tools like PsychoPy3 and Lab.js offer graphical builders but don't provide fully integrated platforms for building, hosting, distributing, and managing complex experimental designs without programming [s:021]. The web ecosystem itself creates barriers—tutorials may lead users to outdated methods, and the fast-changing browser landscape requires constant expertise maintenance [s:015].

The access barrier isn't just about coding—it's about understanding the entire web technology stack well enough to avoid introducing timing noise that would invalidate reaction-time measurements [s:015][s:017].

## 3. What Solution Worked

Gorilla provides a fully managed Software-as-a-Service platform that handles all technical infrastructure while offering three graphical builders: Questionnaire Builder, Task Builder, and Experiment Builder [s:026]. The Experiment Builder uses a node-based interface where users drag and drop elements (representing what participants see or path modifications) and connect them with arrows, enabling complex counterbalanced, randomized, between-subjects designs with multiday delays and email reminders without any programming [s:024].

The platform implements specific timing controls: resources for upcoming trials are pre-cached while current trials are running, balancing load time against dropout risk [s:030]. Stimulus presentation uses `requestAnimationFrame()`, which synchronizes code execution with screen refresh cycles, preventing inconsistent presentation timing [s:030]. Response timing uses `performance.now()`, which provides high-resolution timestamps independent of the browser's system clock [s:031].

Users can restrict which devices, browsers, and connection speeds are allowed to participate, enforcing timing accuracy through participant selection [s:032]. The platform is GDPR compliant and includes backup communication methods to prevent data loss during server problems [s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Pre-caching balances load time and timing accuracy:** Gorilla loads assets for the next few trials before starting, then continues loading future trials while the participant completes current ones, preventing both initial loading delays and mid-task presentation errors [s:030].

2. **Frame-locked presentation eliminates rendering variance:** The `requestAnimationFrame()` function runs code when the screen is about to refresh, ensuring stimulus presentation synchronizes with the display cycle rather than competing asynchronously in the event loop [s:030].

3. **High-resolution timestamps bypass system clock drift:** Response recording uses `performance.now()` instead of the browser's system clock, avoiding inaccuracies from different machine clocks and operating system update rates [s:031].

4. **Browser resolution reduction is accepted as acceptable:** Major browsers intentionally reduce `performance.now()` resolution to 1–5 ms (typically 1 ms) for security reasons, but this granularity is sufficient for behavioral research [s:031].

5. **Participant restrictions enforce timing quality:** Users can specify which devices, browsers, and connection speeds are permitted, ensuring only environments compatible with Gorilla's timing techniques can participate [s:032].

6. **Validation across heterogeneous conditions:** The flanker task was successfully run with 268 children (ages 4.38–12.14) across schools in France and the UK, using Safari on Mac OS X with 3G/4G mobile connections, demonstrating robustness in real-world conditions [s:037][s:038].

7. **Conflict effect replicated with high power:** The RT difference between congruent and incongruent trials (the "conflict network" effect, typically <100 ms) was detected with power >.99, confirming timing accuracy sufficient for fine-grained RT research [s:035][s:042].

## 5. Concrete Walkthrough / Core Equation

Let's verify the timing precision claim: `performance.now()` provides timestamps with 1 ms resolution (the most common adjusted value), which is sufficient to detect the flanker conflict effect when it's typically less than 100 ms [s:031][s:035].

```python
# [d:toy_check]
import numpy as np

# Simulate two RT measurements with 1ms resolution
# Congruent trial: participant responds at 450ms
# Incongruent trial: participant responds at 520ms (70ms conflict effect)
congruent_rt = 450  # ms, measured via performance.now()
incongruent_rt = 520  # ms, measured via performance.now()

# Verify the conflict effect is detectable at 1ms resolution
conflict_effect = incongruent_rt - congruent_rt

# The effect (70ms) is much larger than the timing resolution (1ms)
# Ratio: 70ms effect / 1ms resolution = 70x signal-to-noise
assert conflict_effect == 70, "Conflict effect should be 70ms"
assert conflict_effect > 1, "Effect must exceed 1ms resolution"
assert conflict_effect / 1 > 10, "Effect should be >10x resolution for reliability"

# Verify resolution is sufficient: even a 10ms effect would be 10x resolution
minimal_detectable_effect = 10  # ms
assert minimal_detectable_effect / 1 >= 10, "10ms effect at 1ms resolution is detectable"
```

This demonstrates that 1 ms timing resolution (the adjusted `performance.now()` precision) provides a 10× to 70× signal-to-noise ratio for typical conflict effects, making the flanker paradigm reliably measurable despite browser-imposed resolution limits [d:toy_check].

## 6. Verification & Where It Breaks

**Verification:** The flanker task was administered to 268 children across three groups (Corsica, France; London, UK; university public engagement event) using varied equipment and 3G/4G connections [s:033][s:037]. The conflict effect (RT difference between congruent and incongruent trials) was successfully detected with power >.99, exceeding the a priori requirement of power >.95 for a sample of 15 per group [s:042]. This demonstrates that Gorilla's timing controls (`requestAnimationFrame()` for presentation, `performance.now()` for responses, pre-caching) are sufficient for detecting sub-100 ms effects in heterogeneous online environments [s:030][s:031][s:042].

**Where It Breaks:** The platform's timing accuracy depends on modern browsers supporting HTML5 and ECMAScript 5 or above [s:014]. While most browsers currently support these standards, the approach assumes participants use compatible devices and browsers—hence Gorilla allows researchers to restrict participation to specific device/browser combinations [s:032]. The `performance.now()` resolution has been intentionally reduced by browsers to 1–5 ms for security reasons, though this is acknowledged as temporary and likely to improve as vulnerabilities are better understood [s:031].

**Scalability Constraint:** While Gorilla handles server infrastructure, the platform still operates within browser limitations. Computational load on participant devices affects event loop speed, meaning very old or underpowered devices may still experience timing variance [s:010]. The pre-caching strategy balances load time against dropout risk, but extremely slow connections could still cause issues if caching cannot keep pace with task progression [s:011][s:030].

**Access Trade-off:** Gorilla lowers the technical barrier significantly, but it's a closed-source platform [s:019]. Researchers trade transparency and control for accessibility—unlike open-source tools like jsPsych or PsychoPy where users can inspect and modify all code [s:016][s:021]. This trade-off is intentional: Gorilla prioritizes making reliable experiments accessible to researchers without programming expertise [s:022].
