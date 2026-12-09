---
schema_version: '2.1'
id: ARXIV-2402.08735
kind: solved_problem
title: Magneto-optical Hall response in generic Weyl semimetals
year: 2024
streams:
- materials
solved_by: Human
epistemic_status: theoretical
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: b5946a7e573d5f6edcf300eedab43ed15961ee69ed14f3265ac026e8335fbe09
one_sentence_insight: The optical Hall conductivity of a two-node Weyl semimetal can be obtained in closed
  form by deforming Kramers–Kronig principal-value integrals into contour integrals around identified
  branch cuts and poles.
the_trick: Identify every singularity of the known dissipative response function—simple poles at ω'=ω
  and square-root branch points where g[k_i]=0 or g'[k_i]=0—then deform the Kramers–Kronig integration
  contour into dogbone and hairpin contours that wrap these singularities, converting an intractable principal-value
  integral into an analytical expression for the reactive (Hall) component.
counterfactual: Without contour deformation, computing the Hall conductivity requires brute-force numerical
  evaluation of principal-value integrals at every frequency, making it impossible to extract the piecewise
  structure of the DC Hall conductivity as a function of chemical potential, tilt, or node separation
  analytically.
enabling_conditions:
- The dissipative (imaginary) parts of the response tensor χ_xx and χ_xy are already known in closed form
  from prior work.
- The Weyl Hamiltonian admits a separable structure g(k_z) and h(k_z) that makes Landau-level energies
  and transition matrix elements analytically tractable.
- The clean (zero-scattering, ε→0) limit is assumed so that Landau levels remain sharp delta-function
  peaks, enabling identification of discrete poles and branch points.
- Charge-conjugate node pairs are included so that spurious chiral-Landau-level contributions cancel,
  yielding physically consistent results.
problem_structure:
  objects: A generalized Weyl semimetal Hamiltonian H = ħv_F[h(k_z)σ⁰ + k_xσ^x + k_yσ^y + g(k_z)σ^z] coupled
    to a magnetic field B=(0,0,B), producing Landau levels E_{n,λ}(k_z) with chiral and normal branches
    indexed by n and band index λ.
  unknown: The full frequency-dependent magneto-optical conductivity tensor σ_μν(ω), specifically the
    reactive (real) and Hall (σ_xy) components, in closed analytical form.
  constraints: Weyl nodes must appear in charge-conjugate pairs (fermion doubling / chiral anomaly). The
    response function must satisfy Kramers–Kronig causality. The dissipative part is already known; only
    the reactive part via principal-value integration remains.
  objective: Derive closed-form analytical expressions for both dissipative and reactive components of
    the magneto-optical conductivity tensor, and extract the DC Hall conductivity as a function of chemical
    potential, tilt, and node separation.
  regime: Clean (zero-scattering) limit at finite magnetic field and arbitrary frequency, for a generic
    two-node Weyl semimetal with polynomial band dispersions.
  invariants: Chiral Landau level contributions cancel between charge-conjugate nodes. The number of poles
    to the left of ω in the complex plane determines whether hairpin or dogbone contour deformation is
    needed. Fermi-Dirac occupation factors and current-operator matrix elements are fixed by the band
    structure.
failed_attempts:
- approach: Analytical study of simplified single-node Weyl semimetal models
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Single-node models are unphysical because Weyl nodes must come in charge-conjugate pairs
    due to the chiral anomaly and fermion doubling, and they produce a spurious non-cancelling chiral
    Landau level contribution that leads to predictions disagreeing with experiments.
  span: s:002
- approach: Numerical lattice simulations including multiple nodes
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Numerical studies with multiple nodes were restricted to either the high-field quantum
    limit or DC transport, missing the full frequency-dependent optical response across all regimes.
  span: s:005
- approach: Direct evaluation of Kramers–Kronig principal-value integrals without contour deformation
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The dissipative response function contains both simple poles and square-root branch singularities
    whose locations depend on the band structure through g(k_z) and g'(k_z), making direct principal-value
    integration intractable in closed form without identifying and deforming around these singularities.
  span: s:014
operator_interface:
  requires:
  - A causal linear response function whose dissipative (imaginary) part is known in closed form or semi-analytic
    form
  - The dissipative response must have isolated singularities (poles and/or branch points) in the complex
    frequency plane with known locations
  - The response function must satisfy analyticity in the upper half-plane (causality) for Kramers–Kronig
    to apply
  - A discrete or continuous spectrum with quantized transition energies enabling summation over intermediate
    states
  produces:
  - Closed-form reactive (real) component of the response function via contour deformation around identified
    singularities
  - Piecewise-analytic DC and finite-frequency transport coefficients parameterized by system Hamiltonian
    parameters
  - Analytical selection rules (theta-function constraints) determining which transitions contribute at
    each frequency
  conflicts_with:
  - Finite-temperature regime where Matsubara poles modify the analytic structure and causality is altered
  - Strong-disorder regime where the clean-limit Landau level quantization breaks down and the singularity
    structure becomes non-isolated
  - Systems where the dissipative response is not available in closed form, preventing identification
    of singularity locations
operator_card:
  operator_class: change_of_representation
  abstract_form: 'A causal response function''s reactive component is obtained by deforming a principal-value
    integration contour into closed paths (dogbone and hairpin) that wrap the isolated singularities of
    the known dissipative component in the complex frequency plane, converting an intractable integral
    into a sum of residue and branch-cut contributions.

    '
  before_state: 'A complex-valued response function whose imaginary (dissipative) part is known analytically
    as a sum over discrete transitions with theta-function constraints, but whose real (reactive) part
    is only expressible as a principal-value Hilbert transform integral that cannot be evaluated in closed
    form due to coupled pole and square-root branch-point singularities.

    '
  obstacle: 'The principal-value integral over the dissipative response contains both simple poles (at
    the evaluation frequency) and square-root branch points (at transition thresholds determined by the
    band structure), whose interplay prevents direct analytical evaluation; brute-force numerical quadrature
    at every frequency obscures the piecewise structure and parameter dependence of the result.

    '
  transformation: 'Classify all singularities of the integrand (simple poles vs. square-root branch points),
    determine whether branch cuts are finite or extend to infinity based on the parity of poles to the
    left of the evaluation point, then deform the real-axis integration contour into dogbone contours
    around finite branch cuts and hairpin contours extending to infinity, evaluating each via residue
    calculus and branch-cut integration to yield a closed-form expression for the reactive component.

    '
  invariant_exploited: 'Causality (analyticity of the response function in the upper half of the complex
    frequency plane) guarantees that the contour can be deformed without crossing singularities, and the
    Kramers–Kronig dispersion relation is an exact consequence of this analyticity combined with the Cauchy
    integral theorem.

    '
  cost_paid: 'Requires explicit classification of all singularities (poles and branch points) as functions
    of the evaluation frequency and system parameters, which becomes combinatorially complex when multiple
    transition channels contribute; the DC limit requires careful ordering of limits and integrations
    and is numerically delicate; results assume zero scattering (clean limit), producing delta-function
    peaks that must be broadened phenomenologically to match experiment.

    '
  preconditions:
  - The response function is causal (analytic in the upper half-plane), ensuring Kramers–Kronig applicability
  - The dissipative part is available in closed or semi-analytic form with identifiable singularity structure
  - Singularities are isolated (finitely many poles and branch points at any given frequency), not dense
    or chaotic
  - The system is in the zero-temperature, zero-scattering limit so that Landau-level quantization and
    sharp spectral features hold
  failure_modes:
  - At finite temperature, additional Matsubara poles appear in the lower half-plane, modifying the analytic
    structure and invalidating the zero-temperature contour deformation
  - When singularities become dense or accumulate (e.g., in the continuum limit of a dense spectrum),
    isolated dogbone/hairpin decomposition breaks down
  - In the DC limit (ω→0), the ordering of limits and integrations becomes ambiguous, requiring separate
    treatment and risking incorrect results
  - If the dissipative response is only available numerically (not analytically), singularity locations
    cannot be identified symbolically, defeating the purpose of contour deformation
  dimension_preserving: false
  bijective: false
sources:
- id: ARXIV-2402.08735
  title: Magneto-optical Hall response in generic Weyl semimetals
  url: https://arxiv.org/abs/2402.08735
solves:
- P-magneto-optical-hall-response-in-generic-weyl-semimetals
uses:
- landau_level_quantization
- linear_response_kubo_formula
- kramers_kronig_hilbert_transform
- complex_contour_deformation
breaks_obstacle:
- principal_value_integral_intractability
- single_node_model_unphysicality
- numerical_only_frequency_dependent_response
depends_on: []
combines_with:
- ARXIV-2008.07521
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 51.44
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The optical Hall conductivity of a generic Weyl semimetal with two charge-conjugate nodes can be obtained in closed form by applying Kramers–Kronig relations to the already-known dissipative response, converting principal-value integrals into contour integrals around branch cuts and poles in the complex frequency plane [s:012][s:014].
- **The Trick:** Identify the singularities of the dissipative response function—simple poles at $\omega'=\omega$ and square-root branch points where $g[k_i(\omega',n)]=0$ or $g'[k_i(\omega',n)]=0$—then deform the Kramers–Kronig integration contour into dogbone and hairpin contours that wrap these singularities, yielding an analytical expression for the reactive (Hall) component [s:014][s:015][s:016].
- **Counterfactual:** Without this contour-deformation trick, computing the Hall conductivity would require brute-force numerical evaluation of principal-value integrals at every frequency, making it impossible to extract the piecewise structure of the DC Hall conductivity as a function of chemical potential, tilt, or node separation analytically [s:017][s:036].

## 1. What Was the Problem?
Weyl semimetals are predicted to host distinctive magneto-optical signatures arising from their Landau level structure, including a chiral (zeroth) Landau level that produces asymmetrically spaced absorption peaks [s:004]. However, analytical studies of magneto-optical conductivity in these materials have almost exclusively considered toy models with only a single Weyl node, even though the chiral anomaly fundamentally requires Weyl nodes to appear in charge-conjugate pairs [s:001][s:002]. Numerical studies that include multiple nodes are typically restricted to high-field quantum limits or DC transport, leaving the full frequency-dependent optical Hall conductivity of realistic multi-node Weyl semimetals unanalyzed [s:005]. The real bottleneck is that the Hall (transverse, $\sigma_{xy}$) component of the conductivity tensor is notoriously difficult to compute analytically because it requires evaluating the reactive part of the response function, which is related to the dissipative part through Kramers–Kronig principal-value integrals that are hard to evaluate in closed form [s:002][s:012]. Without a closed-form Hall conductivity, it is impossible to systematically study how tilt, node separation, node energy offset, and chemical potential affect the magneto-optical response of realistic Weyl systems with two or more nodes [s:005][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior analytical work on magneto-optical conductivity in Weyl semimetals fell into two camps, each with a critical limitation [s:005]. The first camp studied simplified single-node models analytically, which is unphysical because Weyl nodes must come in charge-conjugate pairs due to the chiral anomaly and fermion doubling [s:002][s:004]. Single-node models also produce a spurious contribution from the chiral Landau level that does not cancel, leading to predictions that disagree with experiments [s:004][s:006]. The second camp relied on numerical lattice simulations that could include multiple nodes but were restricted to either the high-field quantum limit or DC transport, missing the full frequency-dependent optical response [s:005]. The specific technical bottleneck for deriving the Hall conductivity analytically is that it requires evaluating principal-value integrals via Kramers–Kronig relations, and the dissipative response function for generic Weyl systems contains both simple poles and square-root branch singularities whose locations depend on the band structure through $g(k_z)$ and $g'(k_z)$ [s:011][s:014]. Prior work had derived the dissipative (imaginary) parts of $\chi_{xx}$ and $\chi_{xy}$ but had not completed the Kramers–Kronig step to obtain the reactive (real) parts needed for the full conductivity tensor [s:011][s:012].

## 3. What Solution Worked
The author derived closed-form analytical expressions for both the reactive and dissipative components of the magneto-optical conductivity tensor for a generic Weyl semimetal described by the Hamiltonian $H = \hbar v_F [h(k_z)\sigma^0 + k_x\sigma^x + k_y\sigma^y + g(k_z)\sigma^z]$, where $h(k_z)$ introduces tilt and $g(k_z)$ locates the Weyl nodes [s:008]. The key step was applying Kramers–Kronig relations to the known dissipative response, identifying all singularities (simple poles at $\omega'=\omega$ and square-root branch points where $g[k_i]=0$ or $g'[k_i]=0$), and deforming the integration contour into dogbone and hairpin contours around these singularities [s:014][s:015][s:016]. This framework was then applied to a concrete two-node model with fourth-order polynomial dispersions $g(k_z) = \gamma(k_z^2 - \alpha^2)(k_z^2 + \beta^2)$ and $h(k_z) = ak_z^4 + bk_z^3 + ck_z^2 + dk_z + e$, with inversion-symmetric nodes at $k_z = \pm\alpha$ [s:018]. The DC Hall conductivity was also obtained analytically by taking the $\omega \to 0$ limit of the Kramers–Kronig expression, revealing a piecewise-smooth structure as a function of chemical potential and tilt [s:017][s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Start from the generalized Weyl Hamiltonian** with tilt function $h(k_z)$ and node-position function $g(k_z)$, couple to a magnetic field $\mathbf{B}=(0,0,B)$ via minimal coupling, and diagonalize to obtain Landau levels $E_{n,\lambda}(k_z) = \hbar v_F[h(k_z) + \lambda\sqrt{g^2(k_z) + 2n/l_B^2}]$ for $n \geq 1$ and a chiral level $E_0(k_z)$ [s:009].
2. **Write the one-loop response function** $\chi_{\mu\nu}(\omega)$ using linear response theory, summing over Landau level indices and integrating over $k_z$, with Fermi-Dirac occupation factors and matrix elements of the current operator [s:010].
3. **Simplify the dissipative (imaginary) parts** of $\chi_{xx}$ and $\chi_{xy}$ into a compact form involving coefficients $A_n^{\lambda\lambda'}(k_i)$ evaluated at the roots $k_i$ of $g(k_i)=0$, with theta-function constraints on allowed transitions [s:011].
4. **Apply Kramers–Kronig relations** to convert dissipative components into reactive components, requiring evaluation of principal-value integrals over $\omega'$ [s:012].
5. **Identify all singularities** in the integrand: simple poles at $\omega'=\omega$ and square-root branch points where $g[k_i(\omega',n)]=0$ or $g'[k_i(\omega',n)]=0$, whose locations are determined by the band structure [s:014].
6. **Deform the integration contour** into dogbone contours around finite branch cuts and hairpin contours extending to infinity (when branch cuts extend to infinity), depending on whether $\omega$ has an even or odd number of poles to its left [s:015][s:016].
7. **Assemble the full conductivity** via the Kubo formula $\sigma_{\mu\nu}(\omega) = [\chi_{\mu\nu}(\omega) - \chi_{\mu\nu}(0)]/(i\omega)$, noting that $\chi_{\mu\nu}(0)$ vanishes in the clean limit because Landau levels are non-degenerate [s:013].
8. **Apply to a two-node model** with fourth-order polynomials, showing that the chiral level contribution cancels between charge-conjugate nodes, and that type-II tilting or trivial Fermi pockets enable intraband transitions that produce a non-trivial Hall response [s:018][s:020][s:024][s:028].

## 5. Concrete Walkthrough / Core Equation
Consider a minimal toy model: a single Weyl node with a linear dispersion $g(k_z) = k_z$ (no tilt, $h=0$), so the Landau levels are $E_{n,\lambda} = \hbar v_F \lambda\sqrt{k_z^2 + 2n/l_B^2}$. The chiral level is $E_0 = 0$. The dissipative response $\text{Im}[\chi_{xx}(\omega)]$ has a simple pole structure at $\omega' = \omega$ and branch points at $\omega'_n = \sqrt{2n}/l_B$ (in units where $\hbar v_F = 1$). The Kramers–Kronig relation requires computing $\text{Re}[\chi_{xx}(\omega)] = \text{PV}\int d\omega' \, \text{Im}[\chi_{xx}(\omega')]/(\omega'-\omega)$. For a single Lorentzian-type peak in $\text{Im}[\chi]$ centered at $\omega_0$ with width $\Gamma$, the principal value integral yields a dispersive (odd) lineshape. We verify this with a concrete numerical check: the Hilbert transform of a Lorentzian gives a dispersion profile, confirming the Kramers–Kronig machinery works on a simple case before applying it to the full Landau level sum [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy model: Im[chi(w')] is a Lorentzian centered at w0 with width Gamma
# KK relation: Re[chi(w)] = PV integral of Im[chi(w')]/(w'-w) dw' / pi
# Analytical result: Re[chi(w)] = (w - w0) / ((w - w0)^2 + Gamma^2)

w0 = 2.0
Gamma = 0.5

# Analytical Hilbert transform of a Lorentzian
w_test = np.array([1.0, 2.0, 3.0, 0.5, 4.0])
analytical = (w_test - w0) / ((w_test - w0)**2 + Gamma**2)

# Numerical PV integration using symmetric exclusion around the pole
def pv_integrate(func, w, n_points=500001):
    """Principal value integral of func(w')/(w'-w) dw' / pi"""
    result = np.zeros_like(w)
    for i, wi in enumerate(w):
        # Build grid excluding a small symmetric interval around the pole
        eps = 1e-6
        left = np.linspace(-50, wi - eps, n_points // 2)
        right = np.linspace(wi + eps, 50, n_points // 2)
        grid = np.concatenate([left, right])
        integrand = func(grid) / (grid - wi)
        result[i] = np.trapezoid(integrand, grid) / np.pi
    return result

def lorentzian(wp):
    return Gamma / ((wp - w0)**2 + Gamma**2)

numerical = pv_integrate(lorentzian, w_test, n_points=500001)

# Verify agreement
assert np.allclose(numerical, analytical, atol=1e-3), \
    f"KK check failed! numerical={numerical}, analytical={analytical}"
print("Kramers-Kronig toy check PASSED: Hilbert transform of Lorentzian matches dispersive lineshape.")
```

## 6. Verification & Where It Breaks
The framework is verified by applying it to a two-node Weyl model and checking that: (1) the chiral Landau level contribution cancels between charge-conjugate nodes, consistent with the requirement that Weyl nodes come in pairs [s:020][s:006]; (2) interband transition peaks in $\sigma_{xx}$ appear at energies matching Landau level spacings, consistent with single-node results [s:020]; (3) type-II tilting produces intraband transitions and a non-vanishing Hall conductivity $\sigma_{xy}$, while untilted type-I nodes give $\sigma_{xy}=0$ [s:022][s:024]; and (4) trivial Fermi pockets (formed away from Weyl nodes) produce Hall response similar to type-II systems [s:028]. The DC Hall conductivity shows piecewise-smooth structure as a function of chemical potential and tilt, and the node separation $\alpha$ follows a rational polynomial fit $\sigma_{xy}^{\text{DC}}(\alpha) = c_1/(\alpha^3 + c_2\alpha^2 + c_3\alpha + c_4)$ with fitted coefficients $(c_1,c_2,c_3,c_4) = 10^3 \cdot (0.0224, 0.2516, 1.7408, -1.9876)$ [s:035][s:038]. The framework breaks down in the clean limit when comparing to experiments, because all results assume $\epsilon \to 0$ (zero scattering), producing unrealistically sharp peaks not seen experimentally [s:030]. At finite temperature, additional Matsubara poles appear in the lower half-plane, and the very notion of causality underlying Kramers–Kronig relations becomes modified, making the analytical contour method significantly more complicated [s:039][s:040]. The DC limit itself is numerically unstable because it requires careful ordering of limits and integrations [s:017].
