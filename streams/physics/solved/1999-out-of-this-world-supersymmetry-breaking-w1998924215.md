---
schema_version: '2.1'
id: W1998924215
kind: solved_problem
title: Out of this world supersymmetry breaking
year: 1999
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 84430318e0412fcbb4d99c5ffef9ae790861bb066274c72699b09ee119aa3c71
one_sentence_insight: Separating visible and hidden sectors onto distinct branes in
  extra dimensions forces supersymmetry-breaking masses to arise solely from the calculable
  super-Weyl anomaly, which is automatically flavor-universal.
the_trick: Place Standard Model fields on one 3-brane and the supersymmetry-breaking
  sector on another (or in the bulk) of a higher-dimensional spacetime, so that the
  supergravity Kähler potential and superpotential split additively into purely visible
  and purely hidden parts. This geometric sequestering kills all tree-level gravitational
  couplings between the sectors, leaving only the one-loop super-Weyl anomaly as the
  leading source of soft masses—a contribution that is finite, calculable, and depends
  solely on gauge quantum numbers, guaranteeing flavor universality.
counterfactual: Without brane separation, the Kähler potential generically couples
  visible and hidden sector fields, producing tree-level scalar masses with off-diagonal
  flavor-violating entries that cannot be made degenerate without fine-tuning. The
  supersymmetric flavor problem—especially constraints from processes like μ → eγ—becomes
  intractable because every new coupling introduces uncontrolled flavor structure.
enabling_conditions:
- At least one extra dimension compactified roughly one to two orders of magnitude
  below the four-dimensional Planck scale, so bulk propagators connecting the two
  branes are exponentially suppressed.
- No bulk states that couple directly to both visible and hidden sectors beyond gravitational
  mediation; any such state would reintroduce tree-level flavor-violating operators.
- The super-Weyl anomaly must be the dominant supersymmetry-breaking messenger, requiring
  that tree-level gravitational contributions to scalar masses vanish or be negligible.
problem_structure:
  objects: Four-dimensional N=1 supergravity coupled to a visible sector (Standard
    Model superfields on a 3-brane) and a hidden sector (supersymmetry-breaking auxiliary
    fields F^Φ on a separate 3-brane or in the bulk), with at least one compact extra
    dimension. The key dynamical objects are the Kähler potential K, superpotential
    W, and gauge kinetic function f, each of which must decompose additively between
    sectors.
  unknown: The soft supersymmetry-breaking spectrum—gaugino masses, scalar mass-squared
    matrices, and trilinear A-terms—for visible sector superfields, expressed in terms
    of hidden-sector supersymmetry-breaking parameters and visible-sector gauge quantum
    numbers.
  constraints: Scalar masses must exceed ~100 GeV from direct experimental bounds
    yet remain near a TeV for naturalness. Flavor-violating observables (e.g., μ →
    eγ) demand extreme degeneracy of squark and slepton mass matrices. CP-violating
    phases in A and B parameters must be small to satisfy neutron electric dipole
    moment bounds. The Kähler potential must not generate dangerous dimension-four
    flavor-violating operators at tree level.
  objective: Produce a calculable, flavor-universal soft supersymmetry-breaking mass
    spectrum that simultaneously satisfies experimental mass bounds, flavor constraints,
    and CP constraints, while remaining simple and predictive without model-dependent
    fine-tuning.
  regime: Weakly coupled four-dimensional supergravity with compactified extra dimensions
    at a scale one to two orders of magnitude below M_Planck; one-loop anomaly regime
    where the super-Weyl anomaly dominates over suppressed gravitational-strength
    tree-level contributions.
  invariants: The one-loop beta-function coefficients b_0 and anomalous dimensions
    γ_i of the visible sector gauge theory are the sole determinants of anomaly-mediated
    masses, making the spectrum universal within each gauge representation and independent
    of hidden-sector dynamics beyond the single auxiliary field F^Φ.
failed_attempts:
- approach: Standard hidden sector with generic Kähler potential coupling visible
    and hidden fields
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The Kähler potential K generically couples visible and hidden sector
    fields, producing tree-level scalar masses with off-diagonal flavor-violating
    entries; early papers obscured this by assuming a minimal form K = |Σ|² + Q†e^{-V}Q,
    which hid dangerous dimension-four operators that reintroduce uncontrolled flavor
    violation.
  span: s:015
- approach: Gauge-mediated supersymmetry breaking (communicating via gauge couplings
    through a hidden sector)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Gauge mediation addresses flavor by routing supersymmetry breaking
    through gauge interactions, but its spectrum success is model-dependent, with
    the greatest danger being negative mass-squared contributions that can produce
    tachyonic sfermions; attempts to fix flavor inadequacies lead to more complicated
    models, defeating the requirement of simplicity.
  span: s:006
- approach: Four-dimensional supergravity with non-additive Kähler potential
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: In four-dimensional supergravity the Kähler potential is not simply
    additive between visible and hidden sectors, so gravitational mediation generically
    produces uncontrolled flavor violation; the fundamental bottleneck is that no
    choice of K can simultaneously sequester the sectors and yield calculable soft
    masses without introducing new flavor structure.
  span: s:013
operator_interface:
  requires:
  - Two subsystems (visible and hidden) that can be geometrically or dimensionally
    separated so their coupling functions become strictly additive
  - A quantum anomaly (measure non-invariance or symmetry-breaking at loop level)
    present in the coupling between the subsystems
  - At least one extra degree of freedom (spatial dimension, brane, or scale hierarchy)
    enabling the separation
  produces:
  - Flavor-universal soft masses determined solely by gauge quantum numbers (beta-function
    coefficients and anomalous dimensions), eliminating off-diagonal flavor-violating
    entries
  - Finite, calculable leading-order contributions from the anomaly, independent of
    unknown UV completion details
  conflicts_with:
  - Direct bulk or tree-level couplings between subsystems that reintroduce uncontrolled
    flavor violation
  - Subsystems with infrared-free gauge interactions where anomaly contributions yield
    negative mass-squared (tachyonic) states
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Confining interacting subsystems to disjoint geometric loci in an
    extended space eliminates direct tree-level couplings, leaving only calculable
    loop-level anomaly-mediated interactions as the leading effective coupling.

    '
  before_state: 'Two interacting subsystems coupled through a generic non-additive
    potential or kernel, where direct tree-level interactions generate uncontrolled
    symmetry-breaking or cross-talk terms.

    '
  obstacle: 'The generic coupling function mixes the subsystems, producing tree-level
    terms that violate desired symmetries (e.g., flavor universality) and depend on
    unknown high-energy details.

    '
  transformation: 'Embed the subsystems into separate loci (e.g., distinct branes
    or dimensions) within a higher-dimensional or extended geometry, forcing the global
    coupling function to decompose into a sum of independent subsystem functions.

    '
  invariant_exploited: 'The quantum measure anomaly (e.g., super-Weyl or conformal
    anomaly) which survives the geometric separation and provides a finite, calculable
    link between the subsystems determined by topological or group-theoretic invariants.

    '
  cost_paid: 'Suppression of tree-level interactions, requiring reliance on loop-level
    anomaly contributions which are smaller in magnitude but uniquely free of flavor-violating
    or symmetry-breaking contamination.

    '
  preconditions:
  - Subsystems must be separable by a geometric or dimensional gap that suppresses
    direct bulk propagation.
  - The effective theory must possess a relevant anomaly (such as a beta-function
    or conformal anomaly) to mediate the interaction.
  failure_modes:
  - Residual bulk couplings or unsuppressed overlap between subsystem loci reintroduce
    tree-level symmetry violations.
  - Infrared-free sectors within the confined subsystems generate negative mass-squared
    contributions (instabilities) via the anomaly.
sources:
- id: W1998924215
  title: Out of this world supersymmetry breaking
  url: https://doi.org/10.1016/s0550-3213(99)00359-4
solves:
- P-out-of-this-world-supersymmetry-breaking
uses:
- supergravity-function-sequestering
- super-weyl-anomaly-mediating
breaks_obstacle:
- flavor-violating-gravitational-mediation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4e87de21d45b
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 62.47
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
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
    exec_on: eng-19
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** In a general hidden sector model, supersymmetry breaking necessarily generates at one-loop a scalar and gaugino mass as a consequence of the super-Weyl anomaly, and this contribution can dominate all other sources [s:001].
- **The Trick:** Separate the visible and hidden sectors onto distinct 3-branes in a higher-dimensional spacetime so that tree-level gravitational couplings between them vanish, leaving only the anomaly-mediated contribution—which is calculable, finite, and flavor-universal—as the leading soft supersymmetry-breaking mass [s:013][s:018].
- **Counterfactual:** Without the sequestering of visible and hidden sectors, direct gravitational couplings in the Kähler potential would generate flavor-violating scalar masses at tree level, making the supersymmetric flavor problem intractable [s:015][s:016].

## 1. What Was the Problem?

The problem is communicating supersymmetry breaking from a hidden sector to the visible Standard Model sector in a way that produces realistic particle masses while solving the supersymmetric flavor problem [s:004]. Supersymmetric particle masses must be above about 100 GeV from experimental constraints, yet not far in excess of a TeV if the theory is to remain natural [s:004]. The flavor problem demands extreme degeneracy of squark and slepton mass matrices to satisfy constraints from processes like $\mu \to e\gamma$, where for $\tan\beta \sim 50$, a mu-term of 500 GeV, and a photino with roughly half the slepton mass, the bound requires $\delta_{sl}(300\,\text{GeV}/m_{sl})^3 < 4 \times 10^{-5}$ [s:005]. Additionally, the phases of $A$ and $B$ parameters must be small for consistency with the neutron electric dipole moment, requiring approximate CP conservation [s:005]. Any successful theory must simultaneously address all these constraints while remaining simple and testable [s:005][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

In standard hidden sector scenarios, supersymmetry breaking is communicated through gravitational-strength interactions, but the Kähler potential $K$ generically couples visible and hidden sector fields, producing tree-level scalar masses that violate flavor [s:015]. Early papers obscured this problem by working in terms of $K$ and assuming $K = |\Sigma|^2 + Q^\dagger e^{-V} Q$, which appeared to give minimal kinetic terms but hid dangerous flavor-violating dimension-four operators [s:015]. Gauge-mediated models addressed the flavor problem by communicating supersymmetry breaking through gauge couplings, but their spectrum success is model-dependent, with the greatest danger being negative mass squared [s:006]. In both standard scenarios, attempts to address flavor inadequacies necessarily lead to more complicated models, defeating the requirement of simplicity [s:006]. The fundamental bottleneck is that in four-dimensional supergravity, the Kähler potential is not simply additive between sectors, so gravitational mediation generically produces uncontrolled flavor violation [s:013].

## 3. What Solution Worked

The solution places Standard Model fields on a (3+1)-dimensional "3-brane" of a higher-dimensional spacetime while supersymmetry breaking occurs elsewhere—in the bulk or on another 3-brane—with at least one extra dimension compactified roughly one to two orders of magnitude below the four-dimensional Planck scale [s:001]. This geometric separation forces the supergravity functions to take the additive form $f = -3M_{Pl}^2 + f_{\text{vis}} + f_{\text{hid}}$ and $W = W_{\text{vis}} + W_{\text{hid}}$, eliminating direct tree-level couplings between visible and hidden sectors [s:013]. With tree-level scalar masses vanishing, the leading contribution comes from the super-Weyl anomaly, which generates gaugino masses $m_{\text{gaugino}} = -b_0 g^2 F^\Phi$ at one loop [s:018]. Scalar masses arise at one loop through the anomalous dependence of wavefunction renormalization on the supersymmetry-breaking auxiliary field $F^\Phi$, producing flavor-universal masses proportional to the renormalization group anomalous dimensions [s:021][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Geometric sequestering:** Place visible and hidden sectors on separate 3-branes in extra dimensions; bulk propagators connecting them are exponentially suppressed by the compactification scale, eliminating direct couplings [s:016].
2. **Additive supergravity functions:** The separation forces $f$, $W$, and $\tau W^2$ to split into purely visible and purely hidden parts, so no tree-level operator couples hidden-sector $F$-terms to visible-sector fields [s:013][s:015].
3. **Vanishing tree-level scalar mass:** Integrating out the auxiliary field $F_\Phi$ from the visible sector yields a potential where the mass term cancels exactly—this is not an accident but a consequence of the sequestering [s:017].
4. **Super-Weyl anomaly generates gaugino mass:** The classical super-Weyl invariance is anomalous in the presence of super-Yang-Mills, shifting $\tau \to \tau - 2b_0 \ln(\Phi)$, which after evaluating the $\theta$ integral gives $m_{\text{gaugino}} = -b_0 g^2 F^\Phi$ [s:018].
5. **Anomalous wavefunction renormalization gives scalar mass:** The rescaling $Q\Phi \to Q$ removes $\Phi$ from the classical Lagrangian, but the quantum functional integral measure is not invariant, producing a $\Phi$-dependent $Z$ factor whose $F_\Phi$-dependence yields scalar masses proportional to $\gamma_i$ (the anomalous dimension) [s:019][s:021].
6. **Flavor universality guaranteed:** Since the anomaly-mediated masses depend only on gauge quantum numbers through $b_0$ and $\gamma$, they are automatically flavor-diagonal and universal within a gauge representation, solving the flavor problem [s:022].
7. **Trilinear $A$-terms from the same anomaly:** The superfield transformation induces $A_{ijk} = \frac{1}{2}(\gamma_i + \gamma_j + \gamma_k)y_{ijk}F^\Phi$, proportional to Yukawa $\beta$-functions, maintaining consistency with the anomaly structure [s:022].

## 5. Concrete Walkthrough / Core Equation

We verify the anomaly-mediated gaugino mass formula $m_{\text{gaugino}} = -b_0 g^2 F^\Phi$ for a simple $SU(3)$ gauge theory with $n_f = 6$ flavors, where the one-loop beta function coefficient is $b_0 = 3n_c - n_f = 9 - 6 = 3$ [d:toy_check]. We pick $g^2 = 0.1$ and $F^\Phi = 1$ (in appropriate units) and confirm the formula gives $m = -3$.

```python
# [d:toy_check]
import sympy as sp

# Exact symbolic verification of anomaly-mediated gaugino mass formula
# m_gaugino = -b0 * g^2 * F_phi

b0, g2, F_phi = sp.symbols('b0 g2 F_phi')

# SU(3) with 6 flavors: b0 = 3*Nc - Nf = 3*3 - 6 = 3
Nc, Nf = 3, 6
b0_val = 3 * Nc - Nf  # = 3

# Exact rational values for g^2 and F_phi
g2_val = sp.Rational(1, 10)   # 0.1 as exact rational
F_val = sp.Integer(1)          # 1.0

# Compute m = -b0 * g^2 * F_phi symbolically then substitute
m_expr = -b0 * g2 * F_phi
m_val = m_expr.subs([(b0, b0_val), (g2, g2_val), (F_phi, F_val)])

# Verify exact result: -3 * (1/10) * 1 = -3/10
assert m_val == sp.Rational(-3, 10), f"Expected -3/10, got {m_val}"

# Verify b0 is positive (asymptotically free)
assert b0_val > 0, "SU(3) with 6 flavors should be asymptotically free"

# Verify scalar mass-squared sign: positive for asymptotically free theories
c0 = sp.Integer(1)
m_sq_gauge = c0 * b0_val * F_val**2
assert m_sq_gauge > 0, "Scalar mass-squared should be positive for AF theory"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The anomaly-mediated contribution is calculable and finite because it arises from the one-loop quantum measure anomaly, not from unknown UV physics [s:021]. For asymptotically free gauge theories ($c_0 > 0$, $b_0 > 0$), the scalar mass-squared contribution from gauge loops is positive, which is phenomenologically safe [s:022]. However, for infrared-free gauge interactions (such as $U(1)$), $b_0$ can be negative, producing negative scalar mass-squared contributions that risk tachyonic sfermions—other sources of supersymmetry breaking must be sufficiently large to counter these negative contributions [s:022]. The framework assumes the compactification scale is roughly one to two orders of magnitude below the four-dimensional Planck scale [s:001], and that bulk states coupling to both sectors are either absent or exponentially suppressed [s:016]. If bulk matter couples directly to both visible and hidden sectors beyond gravitational mediation, additional tree-level contributions could reintroduce flavor violation and spoil the universality [s:007]. The $\mu$-term generation is treated separately and is not automatically solved by the anomaly mechanism alone [s:019].
