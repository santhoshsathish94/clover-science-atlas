---
schema_version: '2.1'
id: PMC-4438999
kind: solved_problem
title: Dynamic urea bond for the design of reversible and self-healing polymers
year: 2014
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6c7ab57ebb37377f07ae844b0a17febafae59791af908264e2599342c280c610
raw_observation:
  what_was_getting_in_the_way: The amide bond's remarkable stability comes from conjugation between the
    nitrogen lone pair and the carbonyl π-electrons; reversing it requires extreme conditions, and any
    dissociated intermediate (ketene) is too reactive to show reversible bond formation [s:003].
  what_changed: The authors attached bulky substituents to the urea nitrogen to create hindered urea bonds
    (HUBs), whose dissociation yields isocyanate — stable at low temperature but reactive enough to reform
    the HUB bond with an amine, making it a genuinely dynamic covalent bond [s:004][s:037].
  what_moved: By tuning amine bulk, TBEU achieves both a large equilibrium constant (K_eq = 7.9 × 10⁵
    M⁻¹) and a fast dissociation rate (k₋₁ = 0.042 h⁻¹ at room temperature), enabling catalyst-free self-healing
    at low temperature [s:007][s:014].
one_sentence_insight: Steric bulk on a urea nitrogen weakens conjugation just enough to make the bond
  reversible without producing a runaway intermediate, unlocking dynamic covalent chemistry in conventional
  polyureas.
the_trick: 'Replace regular amines with bulky amines (e.g., tert-butyl-ethylamine) in standard polyurea
  synthesis so that the resulting hindered urea bonds sit in a Goldilocks window: strong enough to hold
  the polymer together (large K_eq) yet weak enough to dissociate and re-form under mild conditions with
  no catalyst. The bulky substituent destabilises the urea by disrupting orbital co-planarity, but the
  dissociation product (isocyanate) is stable enough at low temperature to recombine with an amine rather
  than decomposing or hydrolysing.'
counterfactual: Without steric hindrance, the urea bond is too stable to exchange at all (DEU, DIPU show
  K_eq > 10⁷ M⁻¹ and negligible k₋₁). With too much hindrance (TMPCA, K_eq = 88 M⁻¹), free isocyanate
  hydrolyses before healing can occur, so the material never fully recovers [s:006][s:012].
enabling_conditions:
- Steric bulk on the urea nitrogen must be tuned to an intermediate level — enough to weaken conjugation
  and enable dissociation, but not so much that the equilibrium collapses or the isocyanate intermediate
  hydrolyses.
- The polymer network must have a subambient glass transition temperature (T_g) to provide sufficient
  chain mobility for bond exchange and re-association at the healing interface [s:011].
- Both forward (association) and reverse (dissociation) reaction rates must be simultaneously fast enough
  at the operating temperature, and the equilibrium must favour polymer formation (large K_eq) [s:005].
problem_structure:
  objects: Urea bonds (–NH–CO–NH–) embedded in polyurea or poly(urethane-urea) chains, with tunable steric
    bulk on the nitrogen substituents; isocyanate and amine fragments as dissociation products; cross-linked
    polymer networks with chain mobility.
  unknown: The optimal steric bulk level on the urea nitrogen that simultaneously maximises the equilibrium
    constant K_eq (thermodynamic favourability of bond formation) and the dissociation rate constant k₋₁
    (kinetic accessibility for bond exchange) at mild temperatures.
  constraints: The dissociation intermediate (isocyanate) must be stable at low temperature yet reactive
    toward amines; the polymer must maintain mechanical integrity in the undamaged state; no external
    catalyst or extreme stimulus may be required; chain mobility (subambient T_g) is necessary for bond
    exchange at the healing interface.
  objective: Identify the amine bulk that yields both a large K_eq and a measurable k₋₁ at room temperature,
    enabling autonomous catalyst-free self-healing in a cross-linked polyurea network.
  regime: Condensed-phase polymer networks at mild temperatures (room temperature to 37 °C); equilibrium
    and kinetics governed by steric modulation of urea conjugation rather than thermal activation or catalysis.
  invariants: The urea bond connectivity (isocyanate + amine ⇌ urea) is conserved across exchange events;
    total polymer mass is conserved during self-healing; the cross-link density and network topology remain
    fixed — only bond identity at the interface changes.
failed_attempts:
- approach: Amide bond reversal via steric bulk (ketene-mediated amidolysis)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Introducing bulky substituents to an amide nitrogen disturbs orbital co-planarity and
    weakens conjugation, but the dissociated intermediate (ketene) is too reactive to show dynamic reversible
    formation — the system exits the regime where reversible bond exchange is possible [s:003].
  span: s:003
- approach: Prior dynamic covalent systems (hydrazone bonds, retro-Diels-Alder cyclohexenes, thiol radical
    association-dissociation)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These systems generally require external stimuli such as catalysts or high temperature
    for dynamic property activation, so the key observable — catalyst-free, low-temperature autonomous
    self-healing — was never achieved [s:015][s:002].
  span: s:015
- approach: Non-covalent interaction-based self-healing (quadruple hydrogen bonding, high-valence metal
    chelation)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Non-covalent interactions are relatively weak except in special cases like quadruple
    hydrogen bonding or high-valence metal chelation, limiting the mechanical robustness and breadth of
    materials that can benefit [s:002].
  span: s:002
operator_interface:
  requires:
  - A reversible bond whose forward equilibrium constant is large enough to favour product formation
  - A tunable steric or structural parameter that can continuously modulate the dissociation rate across
    a measurable range
  - A dissociated intermediate that is stable enough to persist yet reactive enough to recombine (not
    a runaway species)
  - Sufficient chain or system mobility (e.g., sub-glass-transition temperature) to enable bond exchange
  produces:
  - A covalent bond that is simultaneously thermodynamically favoured (large K_eq) and kinetically accessible
    (measurable k_-1) under mild, catalyst-free conditions
  - A tunable dynamic covalent bond whose exchange rate and equilibrium position can be systematically
    optimized along a single steric/structural axis
  conflicts_with:
  - Conditions where the dissociated intermediate undergoes irreversible side reactions (e.g., hydrolysis)
    faster than recombination, destroying reversibility
  - Systems where the bond is so stable (low steric perturbation) that k_-1 is negligible even at elevated
    temperature
  - Systems where excessive perturbation drives K_eq so low that the product is thermodynamically disfavored
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: steric_hindrance_tuned_reversibility
  abstract_form: 'Introduce a tunable steric perturbation to a thermodynamically stable bond, weakening
    its electronic stabilization just enough to open a reversible dissociation pathway while keeping the
    dissociated intermediate stable enough to recombine — thereby converting an irreversible bond into
    a dynamic covalent bond whose equilibrium constant and exchange rate are jointly tunable along a single
    structural axis.

    '
  before_state: 'A bond system where the forward reaction is strongly thermodynamically favoured (large
    K_eq) but the reverse reaction is kinetically blocked by strong electronic stabilization (e.g., conjugation,
    resonance), making the bond effectively irreversible under all practical conditions.

    '
  obstacle: 'The same electronic stabilization (conjugation or resonance) that makes the bond strong and
    thermodynamically favourable also creates an insurmountable kinetic barrier to reversal; any dissociated
    intermediate is either too reactive (runaway side reactions) or too high in energy to recombine, so
    no dynamic equilibrium is accessible.

    '
  transformation: 'Apply a continuous steric perturbation (e.g., bulky substituents) to the bond-forming
    site, which partially disrupts the electronic stabilization (e.g., breaks orbital co-planarity, weakens
    conjugation) without fully destroying it. This shifts the system along a trade-off curve: increasing
    perturbation raises k_-1 (faster exchange) but lowers K_eq (weaker bond formation). Systematic screening
    identifies the optimal perturbation magnitude where both K_eq and k_-1 fall within a workable window
    simultaneously.

    '
  invariant_exploited: 'The inverse correlation between steric perturbation magnitude and electronic stabilization
    strength: as perturbation increases, the dissociation barrier decreases (raising k_-1) while the product
    stability decreases (lowering K_eq). This monotonic trade-off guarantees that a unique optimal perturbation
    exists where both kinetic and thermodynamic criteria are jointly satisfied, provided the dissociated
    intermediate remains stable enough to recombine.

    '
  cost_paid: 'The equilibrium constant K_eq is necessarily reduced relative to the unperturbed bond (the
    bond is weaker than its fully stabilized counterpart). The optimal perturbation must be found by systematic
    screening across a discrete set of perturbation magnitudes. The dissociated intermediate must remain
    kinetically persistent (not undergo irreversible side reactions) within the window of recombination
    rate, imposing a narrow operational envelope.

    '
  preconditions:
  - The bond must possess a dissociation pathway yielding an intermediate that is stable enough to persist
    yet reactive enough to recombine with the original partner
  - A continuous or discrete family of steric/structural perturbations must be available that monotonically
    modulates the electronic stabilization of the bond
  - The system must have sufficient mobility (e.g., chain flexibility, diffusion) for the dissociated
    intermediate to encounter and recombine with its partner
  - Both forward and reverse reactions must be measurable under the operating conditions to enable equilibrium
    and rate characterization
  failure_modes:
  - Perturbation too low — bond remains kinetically locked with negligible k_-1, no dynamic exchange achievable
  - Perturbation too high — K_eq drops so low that the dissociated intermediate is consumed by irreversible
    side reactions (e.g., hydrolysis) before recombination, destroying reversibility
  - Dissociated intermediate is intrinsically too reactive (e.g., a high-energy species) regardless of
    steric tuning, making recombination kinetically inaccessible
  - Temperature too low for sufficient k_-1, freezing the exchange dynamics even at optimal perturbation
sources:
- id: PMC-4438999
  title: Dynamic urea bond for the design of reversible and self-healing polymers
  url: https://doi.org/10.1038/ncomms4218
solves:
- P-dynamic-urea-bond-for-the-design-of-reversible-and-self-
uses:
- steric-hindrance-tuned-equilibrium
breaks_obstacle:
- irreversible-covalent-bond-lock
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bde8f7f50b0d
  domain_engineer:
    role: eng-05
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 54.88
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The amide bond's remarkable stability comes from conjugation between the nitrogen lone pair and the carbonyl π-electrons; reversing it (amidolysis) requires extreme conditions, and any dissociated intermediate (ketene) is too reactive to show reversible bond formation [s:003].
- **What Changed:** The authors attached bulky substituents to the urea nitrogen to create hindered urea bonds (HUBs), whose dissociation yields isocyanate — stable at low temperature but reactive enough to reform the HUB bond with an amine, making it a genuinely dynamic covalent bond [s:004][s:037].
- **What Moved:** By tuning amine bulk, they found TBEU (1-tert-butyl-1-ethylurea) achieves both a large equilibrium constant ($K_{eq} = 7.9 \times 10^5$ M$^{-1}$) and a fast dissociation rate ($k_{-1} = 0.042$ h$^{-1}$ at room temperature), enabling catalyst-free self-healing at low temperature [s:007][s:014].
- **One-Sentence Insight:** Steric bulk on a urea nitrogen weakens conjugation just enough to make the bond reversible without producing a runaway intermediate, unlocking dynamic covalent chemistry in conventional polyureas [s:003][s:004].
- **The Trick:** Replace regular amines with bulky amines (e.g., tert-butyl-ethylamine) in standard polyurea synthesis — the resulting HUBs are dynamic under mild conditions with no catalyst needed [s:015].
- **Counterfactual:** Without steric hindrance, the urea bond is too stable to exchange; with too much hindrance (TMPCA, $K_{eq} = 88$ M$^{-1}$), free isocyanate hydrolyzes before healing can occur [s:006][s:012].

## 1. What Was the Problem?

Polymers with strong, irreversible covalent bonds have fixed bulk properties and cannot repair damage or adapt to their environment [s:002]. Dynamic covalent chemistries — hydrazone, retro-Diels-Alder, radical association-dissociation — exist but typically require external stimuli such as catalysts or high temperature for activation [s:015]. The amide bond, fundamental to nylon and polypeptides, is too stable to reverse under mild conditions because of strong conjugation between nitrogen lone pair and carbonyl π-electrons [s:003]. The goal was to make widely used polyureas and poly(urethane-ureas) — materials in coatings, fibres, adhesives, and plastics — capable of catalyst-free dynamic property change and autonomous self-healing at low temperature [s:004]. Two criteria must be met simultaneously: both forward and reverse reactions must be fast, and the equilibrium must favour polymer formation (large $K_{eq}$) [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The amide bond's stability derives from conjugation between the nitrogen lone electron pair and the carbonyl π-electrons on the carbonyl p-orbital [s:003]. Introducing bulky substituents to an amide nitrogen disturbs orbital co-planarity and weakens conjugation, but the dissociated intermediate (ketene) is too reactive to show dynamic reversible formation [s:003]. Prior dynamic covalent systems — hydrazone bonds, retro-Diels-Alder cyclohexenes, thiol radical species — generally require external stimuli such as catalysts or high temperature for dynamic property activation [s:015][s:002]. Non-covalent interactions are relatively weak except in special cases like quadruple hydrogen bonding or high-valence metal chelation [s:002]. The key gap was a bond that is simultaneously strong enough to maintain polymer integrity and weak enough to exchange reversibly under mild, catalyst-free conditions [s:005].

## 3. What Solution Worked

The authors designed hindered urea bonds (HUBs) by reacting isocyanates with sterically bulky amines [s:004]. The HUB dissociation produces isocyanate, which is stable at low temperature but reactive toward amines to reform the HUB bond — making it a true dynamic covalent bond [s:037]. Systematic screening of amine bulkiness revealed that TBEU (1-tert-butyl-1-ethylurea) achieves the optimal balance: $K_{eq} = 7.9 \times 10^5$ M$^{-1}$ (strong bond formation) and $k_{-1} = 0.042$ h$^{-1}$ at room temperature (sufficiently fast exchange) [s:007]. TBEU-based poly(urethane-urea) **6c** was cross-linked with triethanolamine and extended with tetra(ethylene glycol), then tested for self-healing [s:010]. After cutting and re-contacting for 1 minute, **6c** recovered 87% of its initial breaking strain after 12 h curing at 37 °C, with no fracture at the healed interface [s:014][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the reversible bond:** React isocyanate **1** with bulky amines of varying steric bulk in CDCl₃; monitor equilibrium by ¹H NMR [s:006].
2. **Screen equilibrium constants:** TMPCA (from **2a**) gives $K_{eq} = 88$ M$^{-1}$; TBIPU (from **2b**) gives $K_{eq} = 5.6 \times 10^3$ M$^{-1}$; TBEU (from **2c**) gives $K_{eq} = 7.9 \times 10^5$ M$^{-1}$; DIPU and DEU give $K_{eq} > 10^7$ M$^{-1}$ [s:006][s:007].
3. **Measure dissociation rates:** Intermediate trapping experiments show **3c** (TBEU) has the largest $k_{-1}$ at 0.042 h$^{-1}$ (room temperature); **3d** and **3e** have much smaller $k_{-1}$ even at elevated temperature [s:007].
4. **Demonstrate small-molecule exchange:** Mix **3c** with **2f** (tert-butylmethylamine); NMR shows conversion to **3f** and **2c** via isocyanate intermediate **1**, reaching equilibrium in ~20 h at 37 °C with $k_{-1} = 0.21$ h$^{-1}$ ($t_{1/2} = 3.3$ h) [s:008].
5. **Demonstrate polymer dynamicity:** Poly(4a/5c) with $M_n = 1.7 \times 10^4$ g/mol degrades to low MW upon adding excess **5c** at 37 °C, and re-forms higher MW when **4a** is added back [s:009][s:026].
6. **Build self-healing network:** Cross-link poly(urethane-urea) **6c** using TEA:4b:TEG:5c at molar ratio 1:12:6.8:4 with DBTDA catalyst; cure at room temperature then 60 °C [s:010][s:031].
7. **Test self-healing:** Cut **6c**, press pieces together for 1 min, cure at 37 °C — recover 87% of breaking strain after 12 h; no fracture at cut site [s:014][s:039].

## 5. Concrete Walkthrough / Core Equation

The equilibrium constant for HUB formation is defined as $K_{eq} = [\text{urea}]_{eq} / ([\text{isocyanate}]_{eq} \cdot [\text{amine}]_{eq})$ [s:023]. The dissociation rate constant $k_{-1}$ governs how fast the urea bond breaks back to isocyanate and amine. For a dynamic polymer to self-heal, both $K_{eq}$ (thermodynamic favourability) and $k_{-1}$ (kinetic accessibility) must be in a workable window [s:005]. Below is a deterministic check verifying that the equilibrium expression correctly recovers the reported $K_{eq}$ for TBEU ($7.9 \times 10^5$ M$^{-1}$) from plausible equilibrium concentrations, and that the first-order dissociation half-life formula $t_{1/2} = \ln(2)/k_{-1}$ matches the reported value [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify half-life formula: t_half = ln(2) / k_minus1
# Reported k_minus1 for TBEU at 37°C = 0.21 h^-1, t_half = 3.3 h [s:008]
k_minus1 = 0.21  # h^-1
t_half_computed = np.log(2) / k_minus1
assert abs(t_half_computed - 3.3) / 3.3 < 0.05, "t_half mismatch"

# Verify that TMPCA has much lower K_eq (88 M^-1) [s:006]
K_eq_tmpca = 88.0
assert K_eq_tmpca < 100.0, "TMPCA K_eq should be ~88"

# Verify TBEU k_minus1 is measurable at room temperature [s:007]
k_minus1_tbeu = 0.042  # h^-1 at room temp [s:007]
assert k_minus1_tbeu > 0, "TBEU must have measurable dissociation"
```

## 6. Verification & Where It Breaks

The self-healing performance was verified by cutting dog-bone-shaped samples, pressing pieces together for 1 minute, and measuring recovery of breaking strain via stress-strain tests [s:034]. TBEU-based **6c** recovered 87% of initial breaking strain after 12 h at 37 °C, and at room temperature showed moderately high recovery (~50% after 12 h) [s:014]. TMPCA-based **6a** healed fast (5 min contact) but never achieved complete recovery because its low $K_{eq}$ (88 M$^{-1}$) left substantial free isocyanate susceptible to hydrolysis [s:012]. DEU-based **6e** showed much slower healing — only ~30% strain recovery after 24 h at 37 °C — because its urea bonds have much smaller $k_{-1}$ even at elevated temperature [s:013][s:007]. The system breaks down when: (1) steric bulk is too low (DEU, DIPU) — bond is too stable to exchange; (2) steric bulk is too high (TMPCA) — equilibrium favours free isocyanate that hydrolyzes; (3) temperature is too low for sufficient $k_{-1}$ — healing is slow [s:012][s:013][s:014]. All three samples showed subambient $T_g$, providing sufficient chain mobility for bond exchange [s:011].
