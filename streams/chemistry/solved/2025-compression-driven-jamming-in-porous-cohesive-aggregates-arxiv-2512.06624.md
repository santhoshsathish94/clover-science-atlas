---
schema_version: '2.1'
id: ARXIV-2512.06624
kind: solved_problem
title: Compression-driven jamming in porous cohesive aggregates
year: 2025
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 4c0c2f9fb06900d7fa3e2ad714432e989acdb1cca437a2db949cf67c328190bf
one_sentence_insight: The jamming threshold of compressed porous cohesive aggregates
  depends strongly on the initial aggregation morphology, with DLA jamming at a packing
  fraction roughly 21% lower than RLA.
the_trick: Compress pre-formed porous aggregates (rather than starting from dispersed
  particles) and measure pressure as a function of packing fraction, revealing that
  P/k scales as (phi − phi_J)² — a qualitatively different exponent from purely repulsive
  systems where P/k scales linearly. By systematically varying the aggregation pathway
  (RLA, BPCA, DLA) and applying finite-size extrapolation, the morphology-dependent
  jamming point is cleanly extracted.
counterfactual: Without controlling for initial aggregate morphology, the jamming
  point would appear universal and the quadratic pressure scaling would go unnoticed,
  since prior work started from dispersed states where only the linear repulsive scaling
  is visible. The 21% spread in phi_J between DLA and RLA would remain hidden.
enabling_conditions:
- Three distinct off-lattice aggregation protocols (RLA, BPCA, DLA) producing controlled
  porous morphologies at multiple system sizes
- Unbreakable linear-spring contact model in DEM with exponentially shrinking wall
  and relaxation pauses to reach static equilibria
- Finite-size scaling ansatz phi_J = phi_{J,inf} − c·N^{−1/2} enabling extrapolation
  to the thermodynamic limit
- Pressure measured only in relaxed static configurations, avoiding dynamic artifacts
problem_structure:
  objects: Porous aggregates of soft frictionless particles (N = 1024–16384) formed
    by RLA, BPCA, or DLA coagulation, compressed by a shrinking circular wall in 2D
    discrete element simulation.
  unknown: The morphology-dependent jamming packing fraction phi_{J,∞} in the infinite-system
    limit and the critical exponent governing pressure scaling near phi_J.
  constraints: Contacts are unbreakable linear springs (F_e = (k/2)δ_ij n_ij, k =
    10); particles interact only through contact overlaps; system must reach mechanical
    equilibrium (static configuration) before pressure is measured; finite-size effects
    must be extrapolated via N^{−1/2} scaling.
  objective: Identify the jamming threshold phi_J for each morphology and determine
    the critical scaling exponent of P/k near phi_J, then extrapolate to the infinite-system
    limit.
  regime: Athermal 2D quasi-static compression of frictionless soft particles; packing
    fractions near the jamming transition; system sizes N = 1024–16384 extrapolated
    to N → ∞.
  invariants: Particle contact topology is preserved (unbreakable contacts); total
    particle number N is fixed during compression; the pressure vanishes identically
    below phi_J and the bulk modulus K varies continuously (no discontinuous jump)
    across the transition.
failed_attempts:
- approach: Jamming studies of cohesive frictionless particles starting from initially
    dispersed (unaggregated) states
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Starting from dispersed states never generates pre-formed porous
    clusters, so the influence of aggregation morphology on the jamming threshold
    and pressure scaling is entirely invisible — the key observable (morphology-dependent
    phi_J) is never accessed.
  span: s:009
- approach: Examining attractive forces on contact mechanics without systematically
    varying the aggregation pathway
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior work showed qualitatively different phi-dependence of the bulk
    modulus for attractive systems but did not separate the three distinct coagulation
    pathways (RLA, BPCA, DLA), so the morphology-specific shift in phi_J could not
    be identified or attributed.
  span: s:008
- approach: Assuming the linear pressure scaling P/k ∝ (phi − phi_J) from purely repulsive
    frictionless systems applies universally
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The linear scaling and discontinuous bulk modulus jump hold for repulsive
    systems but break down for cohesive porous aggregates, which instead follow a
    quadratic scaling P/k ∝ (phi − phi_J)² with a continuous bulk modulus — a regime
    change that the repulsive-system exponent cannot capture.
  span: s:041
operator_interface:
  requires:
  - A family of initial configurations parameterized by a controllable structural
    variable (e.g., morphology, porosity, connectivity) with known generation protocols
  - A monotone control parameter (e.g., compression) that can be swept quasi-statically
    to drive the system through a critical threshold
  - A measurable intensive or semi-intensive response quantity (e.g., pressure, energy)
    that vanishes or changes scaling at the threshold
  - Ability to vary system size N to perform finite-size extrapolation of the threshold
  produces:
  - A morphology-resolved critical threshold φ_J with quantified uncertainty from
    finite-size extrapolation
  - The critical scaling exponent (e.g., quadratic vs. linear) governing the response
    near the threshold
  - A continuous or discontinuous bulk-modulus signature distinguishing the universality
    class
  conflicts_with:
  - Systems where the structural variable cannot be independently controlled before
    the control sweep (e.g., self-assembling systems where structure and compression
    are coupled)
  - Systems where the response quantity does not cleanly vanish at a single threshold
    (e.g., glassy systems with continuous slowdown)
  - Very small system sizes where finite-size corrections deviate from the assumed
    N^{-1/2} scaling
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Prepare structurally distinct initial ensembles from a controlled
    generative family, apply a quasi-static control sweep to each, extract the critical
    threshold and scaling exponent via power-law fitting, and extrapolate to the infinite-system
    limit — thereby resolving how a structural control variable shifts a phase boundary
    and its universality class.

    '
  before_state: 'A set of initial configurations generated by distinct protocols from
    the same generative family, each producing a different structural morphology (e.g.,
    porosity, connectivity) but identical particle-level interaction rules. The system
    is at low density with no external control applied.

    '
  obstacle: 'The critical threshold and its scaling exponent are assumed universal
    across all initial structures, but in reality they depend on the pre-compression
    morphology. Starting from a single (or uncontrolled) initial structure conflates
    morphology effects with intrinsic critical behavior, yielding a biased threshold
    and potentially wrong exponent.

    '
  transformation: '(1) Generate multiple structurally distinct ensembles by varying
    the generative protocol while keeping interaction rules fixed. (2) Apply a quasi-static
    control parameter (compression) with intermediate relaxation to each ensemble.
    (3) Measure a response quantity as a function of the control parameter. (4) Fit
    the response to a power law (P ∝ (φ − φ_J)^α) in a bounded window above the threshold
    to extract α and φ_J per ensemble. (5) Extrapolate φ_J to N → ∞ via φ_J(N) = φ_{J,∞}
    − cN^{-β}.

    '
  invariant_exploited: 'The interaction rules (contact model, force law) are held
    invariant across morphologies, so any difference in the extracted critical exponent
    or threshold is attributable solely to the structural control variable. The power-law
    scaling form P ∝ (φ − φ_J)^α is itself an invariant of the universality class,
    and the finite-size correction N^{-β} provides a second independent scaling law
    enabling extrapolation.

    '
  cost_paid: 'Multiple independent realizations per morphology per system size (five
    realizations × three sizes × three morphologies = 45+ simulations). A bounded
    fitting window is required — too wide admits higher-order corrections, too narrow
    is dominated by noise. The finite-size extrapolation assumes a specific N^{-β}
    form that may break at extreme N. The most porous morphologies exhibit the largest
    extrapolation uncertainty.

    '
  preconditions:
  - The generative family must produce morphologically distinct but internally reproducible
    structures (low realization-to-realization variance within each morphology)
  - The control sweep must be quasi-static enough that the system remains in mechanical
    equilibrium (relaxation timescale ≫ compression timescale)
  - The response quantity must exhibit a clean power-law regime in a resolvable window
    above the threshold
  - System sizes must span enough decades in N to reliably fit the finite-size correction
    exponent
  failure_modes:
  - If the generative protocols produce morphologies that are too similar (e.g., both
    dense), the threshold differences fall within uncertainty and the morphology dependence
    is undetectable
  - If the most porous morphology is highly heterogeneous, individual realizations
    may not show a clean power law, degrading the fit and inflating extrapolation
    uncertainty
  - If the fitting window is too narrow (response too close to threshold), scatter
    in the response quantity dominates and the exponent cannot be reliably extracted
  - If the finite-size scaling exponent β differs from the assumed value, the extrapolated
    φ_{J,∞} carries systematic bias
  - If the contact model allows bond breaking during compression, the irreversible
    structural rearrangements may erase the memory of the initial morphology, collapsing
    all thresholds toward a single value
sources:
- id: ARXIV-2512.06624
  title: Compression-driven jamming in porous cohesive aggregates
  url: https://arxiv.org/abs/2512.06624
solves:
- P-compression-driven-jamming-in-porous-cohesive-aggregates
uses:
- controlled-morphology-sample-preparation
- incremental-compression-with-relaxation
- critical-scaling-exponent-extraction
- finite-size-extrapolation
breaks_obstacle:
- morphology-blind-jamming-threshold-assumption
- wrong-critical-exponent-from-repulsive-scaling
depends_on: []
combines_with:
- ARXIV-2301.03565
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 54.15
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The jamming threshold $\phi_{\rm J}$ of compressed porous cohesive aggregates depends strongly on the initial aggregation morphology, with infinite-system extrapolations of $\phi_{\rm J} = 0.765 \pm 0.004$ for RLA, $0.727 \pm 0.004$ for BPCA, and $0.602 \pm 0.023$ for DLA [s:005].
- **The Trick:** Compress pre-formed porous aggregates (rather than starting from dispersed particles) and measure pressure $P$ as a function of packing fraction $\phi$, revealing that $P/k \propto (\phi - \phi_{\rm J})^2$ — a qualitatively different scaling from purely repulsive systems where $P/k \propto (\phi - \phi_{\rm J})$ [s:041].
- **Counterfactual:** Without controlling for initial aggregate morphology, the jamming point would appear universal; in reality, DLA aggregates jam at a packing fraction roughly 21% lower than RLA aggregates, a difference entirely attributable to pre-compression structure [s:038].

## 1. What Was the Problem?
Soft-matter systems — granular materials, emulsions, foams, cellular tissues — jam into rigid solids above a critical packing fraction $\phi$ [s:007]. Most prior jamming studies focused on purely repulsive, frictionless particles starting from initially dispersed states [s:009]. However, real materials feature interparticle cohesion that drives aggregation *before* compression, producing porous clusters whose morphology depends on the coagulation pathway [s:009]. The key unsolved question was: how does the pre-compression aggregate structure — RLA, BPCA, or DLA — influence the subsequent jamming threshold and the critical scaling of pressure near $\phi_{\rm J}$? Prior work overlooked this because it started from dispersed states, never from pre-formed porous aggregates [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was twofold. First, most jamming studies of cohesive, frictionless particles started from initially dispersed states, thereby overlooking how pre-compression structure influences mechanical response [s:009]. Second, while the impact of attractive forces on contact mechanics had been examined — showing qualitatively different $\phi$-dependence of bulk modulus compared to purely repulsive systems [s:008] — nobody had systematically varied the *aggregation pathway* (RLA vs. BPCA vs. DLA) and tracked how each morphology shifts $\phi_{\rm J}$. The pressure scaling for purely repulsive frictionless particles is $P/k = A(\phi - \phi_{\rm J})$ with a discontinuous bulk modulus jump at $\phi_{\rm J}$ [s:041], but whether cohesive porous aggregates follow the same or a different exponent was unknown. Without DEM simulations on pre-formed aggregates of controlled morphology, the critical exponent and its morphology dependence could not be extracted [s:009].

## 3. What Solution Worked
The solution was to prepare three distinct types of porous aggregates — RLA, BPCA, and DLA — using established off-lattice aggregation protocols [s:017], then compress each via DEM with a shrinking circular wall [s:022]. A two-step procedure was used: first, the wall radius $R_{\rm wall}$ decreases exponentially with timescale $\tau_{\rm comp} = 10^6$ [s:024]; second, the configuration is relaxed at constant $R_{\rm wall}$ for $\tau_{\rm relax} = 2 \times 10^5$ [s:024]. The unbreakable contact model was used for main results, where $F_{\rm e} = (k/2)\delta_{ij}\bm{n}_{ij}$ with $k=10$ and contacts never break once formed [s:012]. By plotting $(P/k)^{1/2}$ versus $\phi$, a clear linear relationship emerged for RLA and BPCA, confirming $P/k \propto (\phi - \phi_{\rm J})^2$ [s:028]. Finite-size scaling via $\phi_{\rm J} = \phi_{{\rm J},\infty} - cN^{-1/2}$ yielded converged infinite-system jamming points [s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Aggregate preparation:** Three morphologies are generated off-lattice — RLA (sequential attachment, densest), BPCA (ballistic sticking, intermediate), DLA (random-walk sticking, most porous) — each at $N = 1024, 4096, 16384$ with five independent realizations [s:017][s:025].
2. **DEM compression:** The wall radius shrinks exponentially as $R_{\rm wall}(t) = R_{\rm wall,ini}\exp(-t/\tau_{\rm comp})$ with $\tau_{\rm comp}=10^6$, then relaxes at fixed radius for $\tau_{\rm relax}=2\times10^5$ [s:024].
3. **Contact model:** Unbreakable linear spring with $F_{\rm e}=(k/2)\delta_{ij}\bm{n}_{ij}$, $k=10$; attractive force acts when $\delta_{ij}<0$, repulsive when $\delta_{ij}>0$ [s:012].
4. **Pressure extraction:** Normalized pressure $P/k$ is measured in relaxed static configurations and plotted as $(P/k)^{1/2}$ vs. $\phi$ [s:026].
5. **Critical scaling fit:** Least-squares fitting of $P/k = A(\phi - \phi_{\rm J})^2$ in the range $0.005 < (P/k)^{1/2} < 0.04$ (RLA/BPCA) or $< 0.02$ (DLA) extracts $\phi_{\rm J}$ and $A$ [s:029].
6. **Finite-size extrapolation:** $\phi_{\rm J}$ is fitted to $\phi_{{\rm J},\infty} - cN^{-1/2}$ across three system sizes, yielding converged $\phi_{{\rm J},\infty}$ values [s:038].
7. **Bulk modulus:** From $K/k = 2A\phi(\phi - \phi_{\rm J})$, $K$ varies continuously across $\phi_{\rm J}$ — unlike the discontinuous jump in repulsive systems [s:040][s:041].

## 5. Concrete Walkthrough / Core Equation
Consider a toy system with a known jamming point $\phi_{\rm J}$ and amplitude $A$. The core relation is $P/k = A(\phi - \phi_{\rm J})^2$ for $\phi > \phi_{\rm J}$ [s:029]. The bulk modulus follows $K/k = 2A\phi(\phi - \phi_{\rm J})$ [s:040]. Below $\phi_{\rm J}$, both $P$ and $K$ vanish [s:029]. The key distinction from repulsive systems: here $(P/k)^{1/2}$ is linear in $\phi$, not $P/k$ itself [s:028][s:041]. We verify these relations numerically with a constructed example [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy parameters chosen for verification
phi_J = 0.70
A = 1.0

# Test packing fractions above and below phi_J
phi_above = np.array([0.72, 0.75, 0.80])
phi_below = np.array([0.65, 0.68, 0.69])

# Core relation: P/k = A * (phi - phi_J)^2 for phi > phi_J, else 0 [s:029]
P_above = A * (phi_above - phi_J)**2
P_below = np.where(phi_below > phi_J, A * (phi_below - phi_J)**2, 0.0)

# Verify: (P/k)^{1/2} is linear in phi above phi_J [s:028]
sqrt_P_above = np.sqrt(P_above)
expected_sqrt = np.sqrt(A) * (phi_above - phi_J)
assert np.allclose(sqrt_P_above, expected_sqrt, atol=1e-12), \
    "sqrt(P/k) should be linear in (phi - phi_J)"

# Verify bulk modulus: K/k = 2*A*phi*(phi - phi_J) [s:040]
K_above = 2 * A * phi_above * (phi_above - phi_J)
# K should be continuous at phi_J (K -> 0 as phi -> phi_J+)
assert np.isclose(K_above[0], 2 * A * 0.72 * 0.02, atol=1e-12), \
    "Bulk modulus formula check"

# Verify P = 0 below phi_J [s:029]
assert np.all(P_below == 0.0), "Pressure must vanish below phi_J"

# Verify specific value: phi=0.75 -> P/k = A*(0.75-0.70)^2 = 0.0025
assert np.isclose(A * (0.75 - phi_J)**2, 0.0025, atol=1e-14), \
    "P/k at phi=0.75 should be 0.0025"

print("All checks passed.")
```

## 6. Verification & Where It Breaks
The $(P/k)^{1/2}$ vs. $\phi$ linear relationship holds with high accuracy for RLA and BPCA at $N=16384$ [s:042]. However, for DLA aggregates — the most porous morphology — the linear trend is less clear in some realizations (e.g., DLA-16384-4), though others (e.g., DLA-16384-2, DLA-4096-1) do show approximately linear behavior [s:028]. The fitting range is bounded: below $(P/k)^{1/2} < 0.005$, values of $P/k$ exhibit considerable scatter, limiting how close to $\phi_{\rm J}$ one can reliably fit [s:029]. The breakable contact model (where contacts break at $\delta_{ij} = -2\delta_{\rm c}$ with $\delta_{\rm c}=0.01$) was tested separately but not used for main results [s:014][s:016]. The finite-size extrapolation assumes $\phi_{\rm J} = \phi_{{\rm J},\infty} - cN^{-1/2}$, which is empirical; deviations from this $N^{-1/2}$ scaling at very large or very small $N$ could introduce systematic error [s:038]. The DLA extrapolation carries the largest uncertainty ($\pm 0.023$), reflecting both morphological heterogeneity and weaker scaling collapse [s:005].
