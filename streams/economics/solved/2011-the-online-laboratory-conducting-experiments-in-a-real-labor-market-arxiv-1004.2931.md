---
schema_version: '2.1'
id: ARXIV-1004.2931
kind: solved_problem
title: 'The online laboratory: conducting experiments in a real labor market'
year: 2011
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 74e2ff6a1effd687bb79d69532477199eaf7b40d6e010b6acb64091dea1b43ba
one_sentence_insight: Embedding randomized experiments inside existing online labor
  markets leverages built-in trust, payment, and anti-collusion infrastructure to
  produce valid causal evidence at scale.
the_trick: Rather than building a dedicated experimental platform, the authors posted
  experiments as ordinary job listings on Amazon's Mechanical Turk, which already
  provided escrow-backed individual-specific payments, CAPTCHA identity verification,
  reputation systems, and communication prevention. This let researchers inherit all
  trust and internal-validity machinery from the market, freeing them to focus purely
  on randomization and causal identification while accessing a large, diverse, experiment-naïve
  subject pool.
counterfactual: Without an existing labor market's infrastructure, researchers face
  a chicken-and-egg problem—subjects won't join a platform with no experiments, and
  experimenters won't post without subjects—while also needing to independently solve
  payment trust, identity verification, and collusion prevention from scratch.
enabling_conditions:
- An established online labor market with a large, diverse, experiment-naïve workforce
  already in place
- Built-in escrow payment system enabling individual-specific compensation without
  researcher-managed trust
- CAPTCHA and account-verification mechanisms ensuring subjects are real, unique humans
- Platform-level communication prevention controls that block subject-to-subject collusion
- Reputation systems that enforce rule compliance without experimenter oversight
problem_structure:
  objects: Human subjects recruited from an online labor market, randomized treatment
    assignments, payoff-determining choice architectures (e.g., gain vs. loss frames,
    prisoner's dilemma strategy pairs, wage-offer schedules), and market-mediated
    payment and identity infrastructure.
  unknown: Causal behavioral responses—preference reversals, cooperation rates, labor-supply
    elasticities—identified through randomized controlled comparisons between treatment
    and control groups.
  constraints: Subjects must be real unique individuals who cannot communicate or
    collude; payments must be individual-specific and escrow-backed; treatment assignment
    must be random and concealed from subjects until after arrival; the experimental
    task must be completable remotely without physical co-presence.
  objective: Produce internally valid causal estimates of behavioral parameters (preference
    reversals, cooperation probabilities, labor-supply slopes) while maximizing external
    validity by using a diverse, economically motivated subject pool.
  regime: Large-sample regime with hundreds of anonymous, independent subjects recruited
    from a general-population online workforce; each subject participates in at most
    one experiment session with no repeated interaction.
  invariants: Random assignment ensures treatment groups are statistically equivalent
    ex ante; individual-specific payments prevent double participation; communication
    prevention ensures independence across subjects; the market's identity verification
    ensures each subject is a unique real person.
failed_attempts:
- approach: Purpose-built online experiment platforms (e.g., dedicated web-based lab
    sites)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Dedicated platforms faced a chicken-and-egg problem where few subjects
    would register without many experiments available, and few experimenters would
    post without many subjects, making it impossible to bootstrap a viable user base.
  span: s:014
- approach: University student-pool laboratory experiments using computer-mediated
    tools
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Student subject pools are small, homogeneous, and highly experiment-savvy,
    producing experimenter effects where subjects try to produce expected results,
    or John Henry effects where subjects overexert because they treat the game as
    a competitive contest, confounding causal identification.
  span: s:017
- approach: Ad-hoc online recruitment via email, instant messenger, or voice-over-IP
    without a labor market intermediary
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Although communication and electronic banking tools already existed,
    conducting valid experiments outside established markets remained impractical
    because trust could not be established—subjects had no assurance of payment, and
    experimenters had no assurance of subject identity, uniqueness, or non-collusion.
  span: s:020
operator_interface:
  requires:
  - An existing two-sided marketplace with built-in reputation, escrow, identity-verification,
    and anti-collusion infrastructure
  - A task amenable to remote completion without physical co-presence or long-term
    iterative interaction
  - Randomizable treatment assignment at the point of subject arrival
  produces:
  - Internally valid randomized controlled experiment with causal identification,
    executed at scale with external validity from a diverse, experiment-naïve population
  - Replicable experimental paradigm transferable across domains without rebuilding
    trust infrastructure
  conflicts_with:
  - Experiments requiring long-term repeated interaction between subjects
  - Experiments requiring physical presence or deep domain-specific expertise unavailable
    in a general labor pool
  - Settings where subjects must be informed of experimental context (deception-free
    requirement conflicts with market framing)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a multi-constraint experimental design problem (recruitment,
    trust, payment, identity, collusion prevention) to a single-constraint causal
    identification problem by embedding the experiment inside a pre-existing marketplace
    whose infrastructure already satisfies all non-causal constraints.

    '
  before_state: 'A researcher needs to run a controlled randomized experiment but
    faces a coupled system of unsolved sub-problems: recruiting a diverse subject
    pool, ensuring subjects trust that payments will arrive, verifying subject identity,
    preventing collusion and communication among participants, and avoiding experimenter-demand
    effects from experiment-savvy volunteers. No single existing tool solves all sub-problems
    simultaneously, and purpose-built platforms face a bilateral chicken-and-egg adoption
    failure.

    '
  obstacle: 'The trust and verification sub-problems are mutually reinforcing and
    individually intractable for a standalone experimenter: strangers cannot verify
    each other''s identity or commitment without a third-party enforcement layer,
    and building that layer from scratch requires solving the chicken-and-egg adoption
    problem (no subjects without experiments, no experiments without subjects).

    '
  transformation: 'Map the experiment onto an existing marketplace that already enforces
    reputation, escrow-backed individual-specific payments, identity verification
    (e.g., CAPTCHA, account screening), and anti-collusion controls. The marketplace''s
    pre-existing infrastructure absorbs all trust, recruitment, payment, and identity
    sub-problems, leaving only the causal identification layer (randomized treatment
    assignment and outcome measurement) for the researcher to design.

    '
  invariant_exploited: 'The marketplace''s incentive-alignment invariant: participants
    are already engaged in consequential economic activity under the platform''s enforcement
    regime, so their behavior reflects real decision-making frames rather than experimental-demand
    artifacts, and the platform''s sunk-cost reputation mechanisms substitute for
    the researcher''s inability to build trust from zero.

    '
  cost_paid: 'Loss of control over subject demographics and task context (the researcher
    inherits whatever population the marketplace attracts); inability to require long-term
    interaction or physical presence; potential external-validity concerns about whether
    marketplace subjects represent broader populations; the marketplace''s own fee
    structure and terms-of-service constrain experimental design flexibility.

    '
  preconditions:
  - A pre-existing two-sided marketplace with active participants, reputation systems,
    and payment escrow must exist before the experiment can be embedded
  - The experimental task must be decomposable into discrete, remotely completable
    units compatible with the marketplace's task-posting interface
  - The researcher must be able to implement randomized treatment assignment at the
    point of subject arrival within the marketplace's workflow
  failure_modes:
  - If the marketplace lacks robust identity verification or anti-collusion controls,
    internal validity is compromised by multiple participation or subject communication
  - If the experimental task requires sustained multi-round interaction or physical
    co-presence, the marketplace's discrete-task architecture cannot support it
  - If the marketplace population is too homogeneous or too small, external validity
    and statistical power degrade below useful thresholds
  - If subjects discover they are in an experiment and the marketplace framing was
    essential to naturalistic behavior, experimenter-demand effects re-emerge
sources:
- id: ARXIV-1004.2931
  title: 'The online laboratory: conducting experiments in a real labor market'
  url: https://doi.org/10.1007/s10683-011-9273-9
solves:
- P-the-online-laboratory-conducting-experiments-in-a-real-l
uses:
- market-mediated-trust-delegation
- randomized-controlled-experimentation
breaks_obstacle:
- bilateral-trust-chicken-and-egg
- subject-recruitment-and-payment-verification
depends_on: []
combines_with:
- W4224990248
provenance:
  memory_snapshot_sha: a9b37a1c2c03
  domain_engineer:
    role: eng-03
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 59.86
  clarity_editor:
    role: eng-08
    exec_on: eng-17
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Online labor markets such as Amazon's Mechanical Turk provide immediate access to a large, diverse, and experiment-naïve subject pool, enabling randomized controlled experiments that are internally and externally valid while requiring far less money and time than traditional laboratory or field experiments [s:002].
- **The Trick:** Embed experiments inside existing online labor markets so that the market's pre-existing infrastructure—reputation systems, escrow payments, CAPTCHA screening, and anti-collusion controls—solves the recruitment, payment, trust, and internal-validity problems simultaneously, allowing researchers to focus purely on causal identification [s:009][s:020].
- **Counterfactual:** Without online labor markets, researchers would still face the chicken-and-egg problem of attracting both subjects and experimenters to a purpose-built platform, and would lack the market's built-in mechanisms for individual-specific payments, identity verification, and communication prevention [s:014][s:019].

## 1. What Was the Problem?

Economics experiments traditionally required physically aggregating subjects in a laboratory, which is expensive and time-consuming [s:005]. Early experiments used simple tools like paper, pencils, and marbles, but even computer-mediated laboratory experiments still relied on student pools at university research labs, which are small, homogeneous, and highly experiment-savvy [s:004][s:015]. The National Science Foundation's 1997 NetLab workshop identified the potential of online experimentation, but thirteen years later online experiments remained rare in economics because of two persistent obstacles: recruiting and paying subjects securely, and assuring internal validity [s:007]. The core problem was that creating trust among strangers online—trust that rules will be followed, that payments will arrive, and that other participants cannot collude—was extremely difficult outside of established market platforms [s:020].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not technological or financial. Communication tools (email, instant messenger, voice-over-IP) and electronic banking already existed, yet conducting valid online experiments outside of established labor markets remained impractical [s:020]. The real obstacle was trust: subjects needed assurance that experimenters would follow proposed rules and make stated payments, and experimenters needed assurance that subjects were real humans with valid accounts who could not communicate or collude [s:020][s:019]. Purpose-built online experiment platforms faced a chicken-and-egg problem—few subjects would register without many experiments available, and few experimenters would post without many subjects [s:014]. Additionally, subjects recruited specifically for experiments tend to be "experiment-savvy," potentially producing experimenter effects where subjects try to produce the effect they believe experimenters expect, or "John Henry" effects where subjects overexert because they treat the game as a competitive contest [s:017].

## 3. What Solution Worked

The solution was to conduct experiments inside existing online labor markets—specifically Amazon's Mechanical Turk (MTurk)—rather than building a dedicated experimental platform [s:013]. These markets already solved the recruitment problem (MTurk's workforce was claimed to be larger than 100,000), the payment problem (escrow-backed individual-specific payments), the identity problem (CAPTCHA screening and account verification), and the collusion problem (communication prevention) [s:014][s:021][s:022]. Subjects from these markets are more diverse, less experiment-savvy, and already in work environments, making them more likely to approach tasks from an economic frame of mind [s:015][s:017]. Crucially, experimenters are not required to tell labor-market subjects they are participating in an experiment, which eliminates many artificiality critiques of conventional laboratory experiments [s:016]. The authors demonstrated this by replicating three classic laboratory results—framing effects, social preferences, and priming—and conducting a novel labor supply field experiment, all on MTurk [s:002][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Recruit via market infrastructure:** Post a HIT advertisement on MTurk using the same framework used for regular jobs; subjects begin work without prior approval, and the experimenter's website records choices and determines payoffs [s:023].
2. **Leverage trust mechanisms:** Market reputation systems, escrow requirements, CAPTCHA verification, and account screening (bank account or valid credit card) create trust without the experimenter needing to build it from scratch [s:021][s:022].
3. **Ensure internal validity:** The market's anti-collusion controls prevent subjects from communicating, and individual-specific payments prevent multiple participation, giving researchers the level of control needed for causal inference [s:009][s:019].
4. **Randomize treatments:** Assign subjects randomly to treatment and control conditions upon arrival; for example, in the framing experiment, 213 subjects were randomly assigned to gain-frame (N=95) or loss-frame (N=118) conditions [s:033].
5. **Replicate known results:** The framing experiment reproduced the preference reversal—69% chose the certain gain (Program A) in the gain frame, while 59% chose the risky option (Program B) in the loss frame, with χ² test p<0.001 [s:033].
6. **Demonstrate social preferences:** In a one-shot prisoner's dilemma with 113 subjects, cooperation was 55%, significantly greater than zero (sign-rank test, p<0.001), replicating other-regarding preferences [s:036].
7. **Show priming effects:** With 189 subjects, a religious prime significantly increased cooperation only among believers (interaction coefficient=2.15, p=0.001), with no significant main effect of prime alone (p=0.169) [s:039].
8. **Conduct field experiment on labor supply:** Workers recruited for a transcription task showed upward-sloping labor supply curves when offered randomly determined wages for additional tasks [s:027][s:041].

## 5. Concrete Walkthrough / Core Equation

We verify the framing preference reversal using the exact proportions reported in the paper. In the gain frame, 69% of 95 subjects chose Program A (the certain option); in the loss frame, 59% of 118 subjects chose Program B (the risky option). We check that these percentages are consistent with integer subject counts and that the preference direction reverses between frames [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Gain frame: N=95, 69% chose Program A (certain)
n_gain = 95
pct_A_gain = 0.69
count_A_gain = round(n_gain * pct_A_gain)  # should be ~66

# Loss frame: N=118, 59% chose Program B (risky)
n_loss = 118
pct_B_loss = 0.59
count_B_loss = round(n_loss * pct_B_loss)  # should be ~70

# Verify preference reversal: majority picks A in gain, majority picks B in loss
assert count_A_gain > n_gain - count_A_gain, "Majority should prefer A in gain frame"
assert count_B_loss > n_loss - count_B_loss, "Majority should prefer B in loss frame"

# Verify integer consistency
assert abs(count_A_gain / n_gain - pct_A_gain) < 0.005, "Gain % consistent"
assert abs(count_B_loss / n_loss - pct_B_loss) < 0.005, "Loss % consistent"

# Verify total subjects match paper: 95 + 118 = 213
assert n_gain + n_loss == 213, "Total N matches paper"
```

## 6. Verification & Where It Breaks

The authors validated their method by successfully replicating three well-established laboratory results on MTurk: the framing effect (χ² test, p<0.001), social preferences in a prisoner's dilemma (55% cooperation, sign-rank test p<0.001), and priming effects (interaction coefficient=2.15, p=0.001) [s:033][s:036][s:039]. They also confirmed upward-sloping labor supply curves in a field experiment where workers were offered randomly determined wages for additional transcription tasks [s:027][s:041]. However, the authors acknowledge unique threats to validity in online settings that require careful attention [s:010]. The method works best for tasks that are amenable to remote completion and where subjects are not required to interact physically [s:008]. External validity depends on whether MTurk workers are representative of broader populations, though the authors argue that subjects are already making consequential economic decisions and are therefore likely to view tasks from an economic frame of mind [s:017]. The approach may break down for experiments requiring long-term interaction, physical presence, or subjects who need deep domain expertise not available in a general labor pool [s:010][s:011].
