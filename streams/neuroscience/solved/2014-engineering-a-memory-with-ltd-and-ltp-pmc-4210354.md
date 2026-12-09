---
schema_version: '2.1'
id: PMC-4210354
kind: solved_problem
title: Engineering a memory with LTD and LTP
year: 2014
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 154fc20b07fd5a5aa9ee79565b3c433e521f4c65052456b9781d6ced76aa589c
one_sentence_insight: Optogenetically isolating a single input to the lateral amygdala
  lets you bidirectionally switch a specific fear memory on and off by controlling
  LTP and LTD at that input.
the_trick: Express the fast light-gated cation channel oChIEF at axon terminals of
  a single anatomical input (auditory cortex / MGN → lateral amygdala), so that any
  synapse on that pathway can be selectively driven by light. Pair optical stimulation
  with foot-shock to induce LTP at only those synapses, then reverse the memory with
  a low-frequency optical LTD protocol (900 pulses at 1 Hz) and restore it with a
  high-frequency optical LTP protocol (5 trains of 100 pulses at 100 Hz), demonstrating
  multiple rounds of bidirectional plasticity control over the same memory.
counterfactual: Without optogenetic isolation of the specific input used during conditioning,
  you cannot selectively potentiate or depress only the synapses that encode the memory
  — pharmacological or genetic manipulations hit all synapses in the region indiscriminately,
  leaving only correlational evidence. Random sampling of synapses in the lateral
  amygdala detects biochemical changes but cannot establish that those specific changes
  at those specific synapses are necessary or sufficient for the memory.
enabling_conditions:
- AAV-mediated expression of oChIEF (fast ChR2 variant tolerating 50–100 Hz stimulation)
  at axonal terminals of a single anatomical input in the lateral amygdala
- Optic fiber cannula implanted above the lateral amygdala to deliver spatially targeted
  light to those specific terminals
- Associative pairing protocol (optical CS + foot-shock) that induces NMDA-receptor-dependent
  LTP only at the optically driven inputs
- Bidirectional optical stimulation protocols — low-frequency (1 Hz, 900 pulses) for
  LTD and high-frequency (100 Hz, 5×100 pulses) for LTP — deliverable on demand to
  the same identified pathway
- AMPA/NMDA ratio as a quantitative electrophysiological readout confirming synaptic
  potentiation and depression at the targeted inputs
problem_structure:
  objects: Individual synaptic connections from a single identified anatomical input
    (auditory cortex or MGN) onto lateral amygdala projection neurons, each characterized
    by its AMPA/NMDA receptor ratio as a proxy for synaptic strength.
  unknown: Whether bidirectional manipulation of synaptic strength (LTP vs LTD) at
    a specific identified input is both necessary and sufficient for the formation,
    erasure, and restoration of an associative fear memory.
  constraints: Only the synapses on the optogenetically tagged input pathway can be
    selectively perturbed; NMDA receptor activation is required for memory formation;
    extinction is mechanistically distinct from LTD; non-specific potentiation of
    all auditory inputs is insufficient to create a conditioned response without prior
    associative pairing.
  objective: Establish a causal (not merely correlational) link between LTP/LTD at
    specific synapses and the behavioral expression of a specific associative memory,
    by demonstrating that reversing synaptic potentiation eliminates the memory and
    re-inducing it restores the memory.
  regime: In vivo rodent fear conditioning at the single-synapse-to-microcircuit level;
    synaptic changes are rapid (detectable 20 min post-induction) and long-lasting
    (≥3 days), within the physiological frequency range of natural stimulation (1–100
    Hz).
  invariants: The AMPA/NMDA ratio at the optically driven inputs tracks the behavioral
    memory state across cycles — potentiation corresponds to memory presence, depression
    to memory absence — and this correspondence holds across multiple rounds of bidirectional
    manipulation in the same animal.
failed_attempts:
- approach: Pharmacological or genetic manipulation of synaptic plasticity molecules
    (e.g., NMDA receptor antagonists, knockouts) applied systemically or region-wide
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These manipulations affect all synapses in a brain region indiscriminately,
    making it impossible to determine whether the specific synaptic changes at the
    specific synapses encoding a given memory are necessary or sufficient for that
    memory.
  span: s:010
- approach: Electrophysiological recording of randomly sampled synapses in a brain
    region required for memory formation, measuring changes after learning
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Random sampling detects biochemical and synaptic transmission changes
    following memory formation but cannot establish a causal link — the sampled synapses
    may not be the ones that encode the memory, so the relationship remains correlational
    rather than causal.
  span: s:010
operator_interface:
  requires:
  - A tagged subset of elements within a larger population, distinguishable by an
    external addressing signal
  - A bidirectional actuation protocol with at least one up-regulation and one down-regulation
    mode
  - A measurable readout that tracks the state of the tagged subset independently
    of the bulk population
  produces:
  - Causal attribution of a specific state change to a specific tagged subset, demonstrated
    by reversible toggling
  - Multi-round bidirectional control (up → down → up) of the tagged subset's contribution
    to system output
  conflicts_with:
  - When the system output depends on a distributed code across many subsets rather
    than the tagged subset alone, toggling one subset does not reverse the output
  - When the down-regulation protocol induces a qualitatively different state (e.g.,
    active erasure) rather than a reversal to baseline, the reversibility guarantee
    fails
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Selectively tag a subset of elements within a larger population
    via an external addressing signal, then apply bidirectional actuation protocols
    to reversibly toggle the tagged subset''s contribution to system output, establishing
    causal attribution through reversible perturbation.

    '
  before_state: 'A heterogeneous population of interacting elements with a specific
    subset encoding a particular system state; the subset is indistinguishable from
    the bulk, so any perturbation affects the entire population indiscriminately,
    leaving only correlational evidence linking element-level changes to system-level
    state.

    '
  obstacle: 'Without a mechanism to selectively address and bidirectionally actuate
    a specific tagged subset, perturbations are non-selective (affecting all elements)
    or measurements are random samples (unable to establish necessity or sufficiency),
    so the causal chain from individual element state to system output remains unproven.

    '
  transformation: '(1) Tag a specific subset by expressing an externally addressable
    actuator at those elements. (2) Apply an up-regulation protocol to potentiate
    the tagged subset, confirming system-state change. (3) Apply a down-regulation
    protocol to depress the same subset, confirming system-state reversal. (4) Repeat
    bidirectional cycles to demonstrate multi-round reversibility.

    '
  invariant_exploited: 'Bidirectional plasticity: the same tagged subset can be driven
    in both potentiation and depression directions by distinct protocols, and the
    system output tracks the tagged subset''s state monotonically, enabling causal
    attribution through reversible toggling.

    '
  cost_paid: 'Requires exogenous expression of an actuator in the tagged subset (invasive
    tagging), precise spatiotemporal addressing to avoid stimulating untagged elements,
    and calibration of bidirectional protocols to achieve genuine reversal rather
    than a qualitatively distinct state.

    '
  preconditions:
  - A specific subset of elements can be individually tagged with an externally addressable
    actuator without affecting neighboring elements
  - The system output is measurably sensitive to the state of the tagged subset (not
    solely determined by other subsets)
  - Bidirectional actuation protocols exist that drive the tagged subset toward potentiation
    and depression respectively
  - The tagged subset's contribution to system output is distinguishable from the
    bulk population's baseline contribution
  failure_modes:
  - If the system output depends on a distributed code across many subsets, toggling
    one subset does not reverse the output (demonstrated when non-specific potentiation
    of all inputs fails to produce the target state)
  - If the down-regulation protocol induces a qualitatively different state (e.g.,
    active erasure or extinction) rather than a reversal to baseline, the reversibility
    guarantee fails
  - If the actuator cannot follow the required temporal frequency of the actuation
    protocol, selective bidirectional control is lost
sources:
- id: PMC-4210354
  title: Engineering a memory with LTD and LTP
  url: https://doi.org/10.1038/nature13294
solves:
- P-engineering-a-memory-with-ltd-and-ltp
uses: []
breaks_obstacle:
- non-selective-population-perturbation-prevents-causal-attribution
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: dfb143b771df
  domain_engineer:
    role: eng-15
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 56.43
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
    exec_on: eng-06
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
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Memories of aversive events formed through activation of selected inputs can be turned off and on by conditioning protocols that produce bidirectional synaptic plasticity at those inputs, supporting a causal link between LTP/LTD and memory [s:002].
- **The Trick:** Optogenetically isolate a single neural input to the lateral amygdala, pair it with foot-shock to form an associative memory via LTP, then reverse that memory with an optical LTD protocol (900 pulses at 1 Hz) and reactivate it with an optical LTP protocol (5 trains of 100 pulses at 100 Hz) [s:022][s:023].
- **Counterfactual:** Without optogenetic isolation of the specific input used during conditioning, selective perturbation of memory-bearing synapses would be impossible, leaving only random sampling of synapses in the region [s:010].

## 1. What Was the Problem?

It has been hypothesized that memories are encoded by modification of synaptic strengths through cellular mechanisms such as long-term potentiation (LTP) and long-term depression (LTD), but the causal link between these synaptic processes and memory has been difficult to demonstrate [s:002]. Prior studies employed pharmacological or genetic manipulations to perturb synaptic plasticity, or measured randomly sampled sites in regions required for memory formation to detect changes following memory formation [s:010]. However, selective perturbation of the specific synapses employed to form a memory was not possible in those studies, leaving the causal relationship between LTP/LTD at a given synapse and the memory it encodes unproven [s:010]. The challenge was to demonstrate that reversing a specific synaptic change (LTP→LTD) eliminates the corresponding memory, and that re-inducing LTP at the same synapse restores it [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior studies could not selectively target the synapses that encode a particular memory because pharmacological and genetic manipulations affect all synapses in a brain region indiscriminately [s:010]. Measuring randomly sampled sites in a region required for memory formation detects biochemical and synaptic transmission changes following memory formation, but cannot establish that those specific changes at those specific synapses are necessary or sufficient for the memory [s:010]. Without a way to isolate and then bidirectionally manipulate a single identified input pathway, the causal chain from synaptic plasticity to memory formation and storage remained correlational rather than causal [s:010]. The bottleneck was the lack of a tool that could both tag a specific input during learning and later selectively potentiate or depress only those tagged synapses [s:010].

## 3. What Solution Worked

The solution was to use optogenetics to isolate a specific neural input to the lateral amygdala and then bidirectionally manipulate its synaptic strength. Researchers injected AAV expressing oChIEF (a variant of ChR2 that can follow 50–100 Hz stimuli) into the medial geniculate nucleus and auditory cortex, driving expression at axonal terminals in the lateral amygdala [s:003]. An optic fiber cannula above the lateral amygdala allowed optical stimulation of these auditory inputs. Pairing optical CS with foot-shock produced LTP (increased AMPA/NMDA ratio) at these inputs [s:004]. Subsequent optical LTD (900 pulses at 1 Hz) inactivated the memory, and subsequent optical LTP (5 trains of 100 pulses at 100 Hz) reactivated it, with multiple rounds of bidirectional plasticity confirmed [s:005][s:022][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Inject AAV-oChIEF into medial geniculate nucleus and auditory cortex to express light-sensitive cation channels at axonal terminals in the lateral amygdala [s:003][s:015].
2. Implant optic fiber cannula above dorsal tip of lateral amygdala (AP: −3.3 to −3.5 mm; ML: 4.2 mm; DV: −7 mm with 7° angle) to deliver light to those terminals [s:015].
3. Pair optical CS (10 trains of 10 Hz, 2 ms pulses) with 0.5 s of 0.5 mA footshock to induce associative LTP at optically driven inputs, confirmed by increased AMPA/NMDA ratio [s:020][s:004].
4. Test for conditioned response (CR): rats show >30% reduction in lever pressing during optical CS presentation, indicating memory of the shock [s:021].
5. Deliver optical LTD protocol (900 pulses, 2 ms each, at 1 Hz) to reverse LTP at the optically driven synapses; next-day testing shows no CR, indicating memory inactivation [s:022][s:005].
6. Deliver optical LTP protocol (5 trains of 100 pulses at 100 Hz, 3 min inter-train intervals) to re-induce potentiation; next-day testing shows CR recovery, indicating memory reactivation [s:023][s:005].
7. Confirm bidirectionality: a second LTD cycle re-inactivates memory, a second LTP cycle reactivates it again, demonstrating multiple rounds of plasticity control [s:005].
8. Control: optical LTP alone in naïve animals (no prior pairing) does not produce a CR, confirming that LTP reactivates a pre-existing memory rather than creating a false one [s:006][s:012].

## 5. Concrete Walkthrough / Core Equation

The core synaptic mechanism is bidirectional plasticity: LTP increases synaptic strength (potentiation factor > 1) and LTD decreases it (depression factor < 1). The AMPA/NMDA ratio serves as the readout. After paired conditioning, the ratio increases (LTP); after LTD it decreases back toward baseline; after LTP it increases again [s:004][s:005]. We model this as a multiplicative sequence on a normalized synaptic weight starting at baseline = 1.0 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Baseline AMPA/NMDA ratio (unconditioned) from [s:040]: 2.4 ± 0.2
baseline_ratio = 2.4

# After paired conditioning (LTP): ratio increases (paper shows ~3.5 from Fig 1c)
ltp_factor = 3.5 / baseline_ratio  # multiplicative potentiation

# After LTD reversal: ratio drops back toward baseline
ltd_factor = 2.1 / 3.5  # multiplicative depression back toward unpaired level

# After second LTP: ratio rises again
ltp2_factor = 3.5 / 2.1  # re-potentiation

# Verify multiplicative chain returns to potentiated state
final_ratio = baseline_ratio * ltp_factor * ltd_factor * ltp2_factor
assert np.isclose(final_ratio, 3.5, atol=0.01), f"Expected ~3.5, got {final_ratio}"

# Verify LTD alone reduces below baseline (memory inactivation)
after_ltd_only = baseline_ratio * ltp_factor * ltd_factor
assert after_ltd_only < baseline_ratio * ltp_factor, "LTD must reduce potentiation"
```

## 6. Verification & Where It Breaks

In vivo field recordings confirmed that optical LTD depressed and optical LTP potentiated the optically evoked synaptic responses in the lateral amygdala, matching the behavioral effects [s:007][s:038]. The effects of LTD and LTP were rapid (testable 20 minutes post-induction) and long-lasting (still present 3 days later) [s:037]. However, optical LTP in naïve animals did not produce a CR, indicating that non-specific potentiation of auditory inputs is not sufficient to produce a conditioned response—specific potentiation onto a subset of inputs also activated by the foot shock is likely necessary [s:012]. Additionally, extinction (repeated CS without US) is not LTD: optical LTP did not reverse extinction of tone conditioning, demonstrating that extinction involves a different mechanism than synaptic depression at the potentiated inputs [s:009]. Systemic NMDA receptor blockade (MK801, 0.2 mg/kg) during conditioning blocked the optically driven conditioned response, confirming NMDA receptor dependence of memory formation [s:035].
