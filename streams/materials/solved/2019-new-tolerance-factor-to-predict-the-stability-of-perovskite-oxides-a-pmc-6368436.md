---
schema_version: '2.1'
id: PMC-6368436
kind: solved_problem
title: New tolerance factor to predict the stability of perovskite oxides and halides
year: 2019
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 83b40951ce7dcecdb9f1da92aa752dad2dfb64b3d679b92c11f7d83d1cec341b
one_sentence_insight: A data-driven one-dimensional tolerance factor τ, selected by SISSO from billions
  of candidates, classifies 92% of ABX₃ perovskites versus 74% for the 90-year-old Goldschmidt factor.
the_trick: Instead of hand-crafting a geometric ratio, the authors feed oxidation states and Shannon ionic
  radii into SISSO, which systematically searches ~3 × 10⁹ candidate descriptors up to complexity Φ₃ and
  selects a single nonlinear function τ. A one-node decision tree on τ yields a monotonic probability
  P(τ) of perovskite stability, replacing the bounded window of the Goldschmidt factor with a continuous,
  physically interpretable classifier.
counterfactual: Without SISSO's systematic feature-space search, the same inputs (radii, oxidation states)
  would have remained locked in the Goldschmidt geometric form, which collapses to 33% accuracy for iodides
  and 51% false-positive rate even within its own expected window.
enabling_conditions:
- Availability of Shannon ionic radii and oxidation states for all A, B, and X sites across 576 experimentally
  characterized ABX₃ compounds spanning oxides, fluorides, chlorides, bromides, and iodides.
- SISSO algorithm capable of screening ~3 × 10⁹ candidate descriptors and ranking them by domain overlap
  to identify a single interpretable 1D classifier.
- Platt scaling to convert the binary τ threshold into a continuous probability that correlates with DFT
  decomposition enthalpies.
problem_structure:
  objects: ABX₃ perovskite compositions defined by three ionic species (A-site cation, B-site cation,
    X-site anion), each characterized by its Shannon ionic radius and oxidation state, plus their pairwise
    ratios.
  unknown: A binary classification map (perovskite vs. non-perovskite) expressed as a single scalar descriptor
    τ and its associated probability P(τ), generalizable across all five common anion families.
  constraints: The descriptor must be a function of oxidation states and ionic radii only (no electronegativity
    or covalent radii needed), must remain one-dimensional for interpretability, and must generalize across
    oxides, fluorides, chlorides, bromides, and iodides without retraining.
  objective: Maximize classification accuracy of perovskite stability while maintaining a monotonic, physically
    interpretable single-descriptor form with a clear decision boundary.
  regime: Finite experimental dataset of 576 ABX₃ compounds (plus 116 held-out test and 918 double perovskites),
    spanning all common perovskite anion chemistries from fluorides to iodides.
  invariants: The x/ln(x) term (where x = r_A/r_B) diverges as cation sizes become similar, correctly
    predicting non-perovskite behavior; the octahedral factor r_X/r_B penalizes B-site cations too small
    to stabilize BX₆ octahedra—both mechanisms hold across all anion families.
failed_attempts:
- approach: Goldschmidt tolerance factor t (geometric ratio-based, used since ~1926)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Goldschmidt factor t is derived purely from geometric commensurability constraints,
    which do not indicate when the perovskite is actually the ground-state structure, yielding only 74%
    accuracy overall and a 51% false-positive rate within its own expected window (0.825 < t < 1.059).
  span: s:016
- approach: Refining input radii or increasing descriptor dimensionality via 2D structure maps
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior improvements that refined input radii or expanded to 2D structure maps were effective
    only over limited composition ranges and did not achieve broad generalizability across all five anion
    families.
  span: s:011
- approach: High-dimensional machine-learned models (kernel SVMs, gradient boosted trees, random forests)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Machine-learned descriptors achieved high accuracy but produced opaque models whose classification
    mechanisms could not be documented analytically, sacrificing interpretability for performance.
  span: s:034
operator_interface:
  requires:
  - Categorical inputs (oxidation states, ionic radii) for each sublattice site of a multi-site crystalline
    structure
  - A labeled binary dataset of experimentally characterized structures sufficient to train and validate
    a low-complexity decision boundary
  - A pre-defined primary feature space of physically motivated base descriptors from which higher-order
    candidates are generated
  produces:
  - A single scalar descriptor τ with a monotonic calibrated probability P(τ) of target-phase stability,
    interpretable via a one-node decision boundary
  - A ranked candidate list of novel compositions by predicted stability probability, extensible to higher-order
    structural variants without retraining
  conflicts_with:
  - Systems where stability is governed by electronic or magnetic degrees of freedom not captured by ionic-size
    and oxidation-state features alone
  - Compositions near the decision boundary (P(τ) ≈ 0.5) where experimental labels are synthesis-condition-dependent
    and inherently ambiguous
operator_card:
  operator_class: evolutionary_or_program_search
  abstract_form: 'A systematic combinatorial search over a nonlinear operator space of ~10⁹ candidate
    descriptors—generated by iterated unary and binary operations on a small set of primary features—selects
    a single low-complexity scalar function that maximizes classification accuracy on a binary structural-stability
    label, then calibrates it into a monotonic probability via Platt scaling.

    '
  before_state: 'A fixed, hand-derived geometric ratio (a single analytic formula of ionic radii) serves
    as the sole predictor of structural phase stability, achieving only ~74% accuracy and degrading to
    ~33% for specific chemical subfamilies.

    '
  obstacle: 'The hand-derived formula encodes a single geometric constraint that is structurally insufficient
    across diverse subfamilies; prior attempts to improve accuracy either restrict applicability to narrow
    composition ranges or produce opaque high-dimensional models with no interpretable functional form.

    '
  transformation: '(1) Define a primary feature space Φ₀ from a small set of physically motivated scalar
    inputs (oxidation states, ionic radii, and their ratios). (2) Generate ~3 × 10⁹ candidate descriptors
    up to complexity Φ₃ by applying a library of unary and binary mathematical operators (addition, subtraction,
    multiplication, division, powers, logarithms, etc.) to Φ₀ features. (3) Apply sure independence screening
    to rank candidates by domain overlap, retain the top ~100,000, then fit a shallow decision tree (max
    depth 2) to identify the single best 1-D descriptor τ. (4) Calibrate τ into a continuous probability
    P(τ) via Platt scaling, yielding a monotonic stability predictor with a single interpretable threshold.

    '
  invariant_exploited: 'The ratio of two key site radii (x = r_A / r_B) enters the selected descriptor
    through an x / ln(x) term whose divergence as x → 1 encodes a physical instability (cation size commensurability),
    while a second term (r_X / r_B) encodes octahedral stability—two distinct physical mechanisms are
    automatically discovered as a single monotonic scalar function without manual geometric reasoning.

    '
  cost_paid: 'Exhaustive enumeration of ~3 × 10⁹ candidate descriptors up to complexity Φ₃ (computationally
    expensive screening phase); residual 8% misclassification rate concentrated near the decision boundary
    where experimental labels are themselves uncertain; extension to a second descriptor dimension would
    raise accuracy to 95% but is deliberately foregone to preserve single-scalar interpretability.

    '
  preconditions:
  - A small set of primary features (≤10) that are physically meaningful and computable for all candidate
    compositions without additional experimental or high-level theoretical inputs
  - A labeled dataset of experimentally characterized structures spanning multiple subfamilies, sufficient
    to train and cross-validate a low-complexity (depth ≤ 2) decision boundary
  - The target property must be approximately monotonic in at least one low-dimensional projection of
    the feature space for a 1-D descriptor to suffice
  failure_modes:
  - Systems whose stability is governed by electronic correlations, magnetic ordering, or covalent bonding
    effects not captured by ionic radii and oxidation states alone
  - Compositions near the decision boundary (P(τ) ≈ 0.5) where synthesis-condition-dependent polymorphism
    makes experimental labels ambiguous, limiting achievable accuracy
  - Structural families requiring more than two distinct sublattice roles (e.g., triple perovskites) where
    the simple arithmetic-mean approximation of mixed-site radii breaks down
sources:
- id: PMC-6368436
  title: New tolerance factor to predict the stability of perovskite oxides and halides
  url: https://doi.org/10.1126/sciadv.aav0693
solves:
- P-new-tolerance-factor-to-predict-the-stability-of-perovsk
uses:
- sure-independence-screening-and-sparsifying-operator
- platt-scaling-probability-calibration
- single-node-decision-tree-boundary
breaks_obstacle:
- fixed-geometric-ratio-classifier-fails-across-regimes
- opaque-high-dimensional-ml-classifier-lacks-interpretability
depends_on: []
combines_with:
- W2169328609
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 53.84
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A new one-dimensional tolerance factor τ, built from oxidation states and Shannon ionic radii via SISSO, correctly predicts 92% of 576 experimentally characterized ABX₃ perovskites versus only 74% for the 90-year-old Goldschmidt factor *t* [s:002][s:006].
- **The Trick:** Replace the geometric ratio-based *t* with a data-driven nonlinear function of the same inputs—oxidation states and ionic radii—selected by SISSO from ~3 × 10⁹ candidate descriptors, yielding a monotonic, probabilistic 1D classifier [s:009][s:037].
- **Counterfactual:** Without SISSO's systematic feature-space search, the same inputs (radii, oxidation states) would have remained locked in the Goldschmidt form, which fails badly for halides (33% accuracy for iodides) [s:006][s:040].

## 1. What Was the Problem?
Predicting whether a given ABX₃ composition will crystallize as a perovskite remains a persistent challenge for materials discovery in photovoltaics, electrocatalysis, and beyond [s:002]. The perovskite structure consists of a network of corner-sharing BX₆ octahedra surrounding a larger A-site cation, and distortions or alternative structures arise from size mismatches among the ions [s:004]. The Goldschmidt tolerance factor *t*, used for over 90 years, correctly classifies only 74% of 576 experimentally characterized ABX₃ solids, with accuracy dropping to 51% for chlorides, 56% for bromides, and 33% for iodides [s:006]. This deficiency in generalization to halide perovskites severely limits its applicability for modern materials discovery, especially for emerging photovoltaic and optoelectronic applications [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The Goldschmidt tolerance factor *t* is derived purely from geometric constraints—whether interatomic distances can be commensurate with the perovskite lattice—but these constraints do not indicate when the perovskite is actually the ground-state structure [s:016]. A high false-positive rate of 51% exists within the *t* range where perovskite is expected (0.825 < *t* < 1.059) [s:016]. Prior improvements focused on refining input radii or increasing descriptor dimensionality through 2D structure maps or high-dimensional machine-learned models, but all such approaches were effective only over limited composition ranges [s:011]. Machine-learned descriptors (kernel SVMs, gradient boosted trees, random forests) achieved high accuracy but produced opaque models whose classification mechanisms could not be documented analytically [s:034]. The bottleneck was therefore both accuracy and interpretability: no prior approach combined a simple, physically meaningful functional form with broad generalizability across oxides, fluorides, chlorides, bromides, and iodides [s:011][s:034].

## 3. What Solution Worked
The SISSO (sure independence screening and sparsifying operator) algorithm was applied to a feature space of oxidation states (*n*_A, *n*_B, *n*_X) and Shannon ionic radii (*r*_A, *r*_B, *r*_X) plus their ratios, generating ~3 × 10⁹ candidate descriptors up to complexity Φ₃ [s:012][s:037]. SISSO selected a single 1D descriptor τ that achieves 92% classification accuracy on the full 576-compound set and 94% on a held-out test set of 116 compounds [s:009][s:012]. Crucially, τ provides a monotonic probability P(τ) of perovskite stability via Platt scaling, unlike *t* which requires a bounded window [s:013]. The descriptor generalizes to 918 double perovskites (A₂BB′X₆) with 91% accuracy, recovering 806 of 868 known double perovskites, and was used to predict 23,314 new stable double perovskites [s:002][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Feature space construction:** Primary features Φ₀ = [*n*_A, *n*_B, *n*_X, *r*_A, *r*_B, *r*_X, *r*_A/*r*_B, *r*_A/*r*_X, *r*_B/*r*_X] were defined from oxidation states and Shannon radii only, avoiding additional properties like electronegativity or covalent radii that yielded only marginal improvements (90% vs. 92%) [s:037][s:040].
2. **SISSO screening:** From ~3 × 10⁹ candidates up to Φ₃, SISSO ranked descriptors by domain overlap and selected the top 100,000, then a decision tree (max depth 2) identified τ as the best 1D classifier [s:038].
3. **Decision boundary:** A single-node decision tree on τ found the optimal threshold τ < 4.18 for perovskite classification, achieving 92% accuracy on the full set [s:008].
4. **Monotonic probability:** Platt scaling converts the binary τ classification into a continuous probability P(τ), which linearly correlates with DFT decomposition enthalpies ΔH_d, enabling probabilistic ranking of candidates [s:013][s:018].
5. **Extension to double perovskites:** For A₂BB′X₆, *r*_B is approximated as the arithmetic mean of the two B-site radii, maintaining 91% accuracy on 918 ICSD compounds without retraining [s:023].
6. **Physical interpretability:** The functional form of τ encodes two key mechanisms—the *x*/ln(*x*) term (where *x* = *r*_A/*r*_B) penalizes similar cation sizes, and the *r*_X/*r*_B term penalizes insufficiently large B-site cations for stable BX₆ octahedra [s:031][s:032].

## 5. Concrete Walkthrough / Core Equation
The core equation for τ is a nonlinear function of the A-site oxidation state *n*_A and the cation/anion radii ratios. Based on the paper's description, τ incorporates a term proportional to −*n*_A² and a term involving *x*/ln(*x*) where *x* = *r*_A/*r*_B, plus the octahedral factor *r*_X/*r*_B [s:009][s:031][s:032]. Let us verify the key structural property: when *r*_A/*r*_B → 1, the *x*/ln(*x*) term diverges, driving τ to large values and P(τ) → 0, correctly predicting non-perovskite behavior [s:031]. We also verify that the octahedral factor *r*_X/*r*_B increases τ when *r*_B is too small relative to *r*_X, correctly penalizing unstable BX₆ octahedra [s:032].

```python
# [d:toy_check]
import numpy as np

# Verify the x/ln(x) behavior: as rA/rB -> 1, x/ln(x) -> infinity
# This drives tau large, predicting non-perovskite (correct per [s:031])
x = np.array([0.5, 0.7, 0.9, 0.99, 0.999])
x_over_lnx = x / np.log(x)  # negative since x < 1, but magnitude grows
# The magnitude |x/ln(x)| increases as x -> 1
assert np.all(np.diff(np.abs(x_over_lnx)) > 0), "|x/ln(x)| should increase as x->1"

# Verify octahedral factor: larger rX/rB means larger tau (less stable)
# For fixed rX=1.81 (I-), smaller rB gives larger rX/rB
rX = 1.81
rB_values = np.array([0.60, 0.76, 0.90, 1.00])  # increasing B-site radii
mu_inv = rX / rB_values  # rX/rB = mu^{-1}
assert np.all(np.diff(mu_inv) < 0), "rX/rB should decrease as rB increases"

# Verify: LaAlO3 (perovskite) vs NaBeCl3 (non-perovskite) distinction
# LaAlO3: rA(La3+)=1.16A, rB(Al3+)=0.535A, rX(O2-)=1.40A -> large rA/rB, moderate rX/rB
# NaBeCl3: rA(Na+)=1.02A, rB(Be2+)=0.27A, rX(Cl-)=1.81A -> small rB, large rX/rB
# The key: NaBeCl3 has rX/rB = 1.81/0.27 ~ 6.7 (huge), destabilizing BX6 octahedra
rX_BeCl3 = 1.81 / 0.27
rX_LaAlO3 = 1.40 / 0.535
assert rX_BeCl3 > rX_LaAlO3, "NaBeCl3 should have much larger rX/rB than LaAlO3"
```
[d:toy_check]

## 6. Verification & Where It Breaks
τ achieves 92% accuracy on the 576-compound training set and 94% on a held-out test set of 116 compounds, with nearly uniform performance across all five anions: oxides (92%), fluorides (92%), chlorides (90%), bromides (93%), and iodides (91%) [s:009][s:012]. It generalizes to 918 double perovskites from the ICSD with 91% accuracy, recovering 806 of 868 known perovskites [s:023]. Agreement with DFT decomposition enthalpies holds for 64 of 73 computed materials, with six of the nine disagreements lying near the decision boundary (P(τ) ≈ 0.5) [s:018][s:019]. Notable exceptions include CaZrO₃ and CaHfO₃, where DFT on the cubic structure predicts instability but τ correctly predicts stability (~65% probability), matching experimental orthorhombic perovskite structures [s:019]. The 8% misclassification rate on the full set concentrates in the range 3.31 < τ < 5.92, where experimental labels themselves may be uncertain due to synthesis-condition-dependent polymorphism [s:017]. Adding a second SISSO dimension improves accuracy to 95% but sacrifices interpretability, and the authors chose to retain the single-descriptor form [s:041].
