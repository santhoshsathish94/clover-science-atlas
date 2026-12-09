---
schema_version: '2.1'
id: ARXIV-1903.02560
kind: solved_problem
title: Control of superconducting pairing symmetries in monolayer black phosphorus
year: 2019
streams:
- materials
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 991b8e637aca51cf3697b5eec0a2ecf02dd7d98a99a108e417498cae67483c3f
one_sentence_insight: Applying weak in-plane biaxial strain of at least 6% to monolayer
  black phosphorus flips the sign of momentum-squared coefficients in the pairing
  correlation, converting s-wave symmetry into d-wave and p-wave into f-wave.
the_trick: The strain-dependent coefficients in the low-energy Hamiltonian renormalize
  the effective mass terms Omega and Lambda in the anomalous Green's function, and
  when sufficient strain drives these coefficients negative, the angular momentum
  character of the pairing symmetry changes. By mapping the full strain parameter
  space, the authors identified a critical biaxial threshold of ~6% where sign crossovers
  occur, well within the mechanical stability limit of BP (~40%).
counterfactual: Without the strain-tunable parameters beta_ij and nu_ij in the Hamiltonian,
  the coefficients Omega and Lambda remain permanently positive, freezing the pairing
  symmetry class and making external control impossible. The symmetry class would
  be immutable once the material is fabricated.
enabling_conditions:
- Low-energy effective Hamiltonian of MBP must include strain-dependent terms (alpha_i,
  beta_ij, gamma_j, nu_ij) coupled to applied strain epsilon_ii
- Band parameters must be extracted from first-principles (DFT) calculations to ground
  the strain response quantitatively
- Phonon-mediated intervalley spin-singlet pairing must be the dominant pairing mechanism
  for the anomalous Green's function formalism to apply
- Applied strain must remain below the mechanical failure limit of BP (~40%) to avoid
  structural phase transition
- Interaction potential V(k,k') must be approximately momentum-independent so strain
  effects enter only through band renormalization
problem_structure:
  objects: Low-energy effective Hamiltonian of strained monolayer black phosphorus
    with strain-coupled pseudospin matrices; anomalous Green's function f_up-down^AB
    in Nambu particle-hole space; momentum-dependent pairing correlation with effective
    coefficients Omega_x, Omega_y, Lambda_x, Lambda_y multiplying k_x^2 and k_y^2.
  unknown: The mapping from applied biaxial strain (epsilon_xx, epsilon_yy) to the
    symmetry class of the superconducting order parameter — specifically, the strain
    thresholds at which s-wave converts to d-wave and p-wave converts to f-wave.
  constraints: Spin-singlet intervalley pairing symmetry; orthorhombic crystal symmetry
    of MBP; strain must stay below ~40% mechanical failure limit; band parameters
    fixed by first-principles calculations; interaction potential assumed momentum-independent.
  objective: Identify the critical strain values and sign-change conditions on Omega
    and Lambda coefficients that trigger symmetry crossovers in the pairing correlation
    function.
  regime: Two-dimensional monolayer limit with low-energy effective band model near
    the gap; phonon-mediated pairing regime; strain magnitudes up to ~15% biaxial;
    first Matsubara frequency evaluation for symmetry classification.
  invariants: Total spin of the Cooper pair (spin-singlet); intervalley pairing structure
    (valley A to valley B); orthorhombic lattice symmetry class under strain; number
    of bands in the low-energy model.
failed_attempts:
- approach: Theoretical description of superconducting phase in BP under pressure
    without addressing active control or switching of pairing symmetry class
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Previous works described the superconducting phase under pressure
    but did not connect strain-dependent renormalization of band parameters to sign
    changes in the momentum-dependent pairing correlation, leaving the symmetry class
    appearing immutable once the material was fabricated.
  span: s:005
- approach: Assuming pairing symmetry in MBP is fixed by crystal structure and intrinsic
    band parameters alone
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The pairing symmetry was assumed to be an intrinsic property determined
    solely by crystal structure, with no recognition that strain-coupled coefficients
    beta_ij and nu_ij in the Hamiltonian could be tuned externally to change the symmetry
    class.
  span: s:006
operator_interface:
  requires:
  - A low-energy effective Hamiltonian whose band parameters contain at least one
    externally tunable coefficient that multiplies a momentum-squared term in the
    pairing correlation denominator
  - The tunable external field must be able to drive at least one such coefficient
    through zero (sign change) within the material's mechanical or structural stability
    window
  - The pairing interaction potential must remain approximately momentum-independent
    over the relevant strain range so that symmetry changes originate solely from
    band renormalization
  produces:
  - A discrete classification of the pairing symmetry (s-wave, p-wave, d-wave, f-wave,
    etc.) determined by the sign structure of effective momentum-squared coefficients
    in the anomalous Green's function
  - A continuous phase diagram mapping the external control parameter to symmetry
    crossover boundaries
  conflicts_with:
  - If the external perturbation induces a structural phase transition before the
    coefficient sign change threshold is reached, the low-energy Hamiltonian itself
    becomes invalid
  - If the interaction potential acquires strong momentum dependence under strain,
    the mapping from coefficient signs to symmetry class is no longer reliable
operator_card:
  operator_class: renormalization_or_coarse_graining
  abstract_form: 'An external control parameter continuously renormalizes the coefficients
    of momentum-squared terms in a correlation function''s denominator; when sufficient
    renormalization flips the sign of one or more coefficients, the angular-momentum
    character of the correlation''s symmetry class changes discretely.

    '
  before_state: 'A correlation function whose denominator is a positive-definite quadratic
    form in momentum variables, yielding a single, isotropic symmetry class (all coefficients
    same sign).

    '
  obstacle: 'The symmetry class of the correlation function is rigidly determined
    by the sign structure of its momentum-dependent coefficients, which are fixed
    by intrinsic parameters alone; no external knob exists to alter these signs, so
    the symmetry class appears immutable.

    '
  transformation: 'Introduce an external control parameter that couples linearly to
    the band-structure coefficients, thereby renormalizing the effective mass terms
    in the correlation denominator; as the control parameter increases past a critical
    threshold, one or more coefficients cross zero and change sign, converting the
    quadratic form from positive-definite to indefinite and thereby changing the symmetry
    class.

    '
  invariant_exploited: 'The discrete classification of symmetry by the sign pattern
    of quadratic-form coefficients: a positive-definite form yields one symmetry class,
    while an indefinite form (mixed signs) yields a different, higher-angular-momentum
    symmetry class with nodes in momentum space.

    '
  cost_paid: 'The external control parameter must be large enough to drive coefficient
    sign changes, which may approach or exceed the material''s mechanical stability
    limit; additionally, the assumption of momentum-independent interaction must hold,
    and band parameters must be accurately known from first-principles input.

    '
  preconditions:
  - The low-energy Hamiltonian must contain strain-coupled (or field-coupled) coefficients
    that multiply momentum-squared terms in the pairing correlation
  - The sign-change threshold of the critical coefficient must lie within the material's
    structural stability window
  - The interaction kernel must remain approximately momentum-independent under the
    applied external perturbation
  failure_modes:
  - The external perturbation triggers a structural phase transition before the coefficient
    sign-change threshold is reached, invalidating the effective Hamiltonian
  - The interaction potential develops strong momentum dependence under strain, decoupling
    the symmetry change from the simple coefficient-sign criterion
  - First-principles band parameters shift significantly under different computational
    methods, moving the threshold outside the experimentally accessible strain range
sources:
- id: ARXIV-1903.02560
  title: Control of superconducting pairing symmetries in monolayer black phosphorus
  url: https://arxiv.org/abs/1903.02560
solves:
- P-control-of-superconducting-pairing-symmetries-in-monolay
uses:
- strain-coupled-band-renormalization
- anomalous-green-function-extraction
- sign-based-symmetry-classification
breaks_obstacle:
- fixed-pairing-symmetry-immutable-by-crystal-structure
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 55.04
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-18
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
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Applying weak in-plane biaxial strain (≥6%) to monolayer black phosphorus flips the sign of the momentum-squared coefficients in the superconducting pairing correlation, converting effective $s$-wave symmetry into $d$-wave and $p$-wave into $f$-wave [s:002][s:025].
- **The Trick:** The low-energy Hamiltonian of strained MBP contains strain-dependent coefficients ($\alpha_i, \beta_{ij}, \gamma_j, \nu_{ij}$) that renormalize the effective mass terms $\Omega$ and $\Lambda$ in the anomalous Green's function; when these coefficients change sign under sufficient strain, the angular momentum character of the pairing symmetry changes [s:007][s:019].
- **Counterfactual:** Without strain, the coefficients $\Omega_{x,y}>0$ and $\Lambda_{x,y}>0$ yield purely positive-definite $k_x^2 + k_y^2$ dependence (s-wave); removing the strain-tunable parameters $\beta_{ij}$ and $\nu_{ij}$ from the Hamiltonian would freeze the symmetry class permanently [s:019][s:014].

## 1. What Was the Problem?
Black phosphorus (BP) is a puckered orthorhombic semiconductor with a tunable direct band gap ranging from ~1.5 eV in monolayer form to ~0.59 eV in five-stack layers [s:003]. Under ~10 GPa pressure, BP undergoes an orthorhombic-to-simple-cubic transition and becomes superconducting with $T_c \sim 4.8$ K, but the microscopic origin of this superconducting phase remains unexplained [s:005]. The central challenge was to understand and control the pairing symmetry of superconducting correlations in monolayer black phosphorus (MBP) — specifically, whether the symmetry class of the superconducting order parameter could be externally manipulated [s:002][s:006]. Prior to this work, no mechanism existed for switching between $s$-wave, $p$-wave, $d$-wave, or $f$-wave pairing symmetries in a single 2D material using a simple external knob like mechanical strain [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The superconducting phase in BP under pressure has been studied theoretically by multiple groups, but the origin of the observed $T_c \sim 4.8$ K remains unexplained [s:005]. Previous works attempted to describe the superconducting phase but did not address how to actively control or switch the pairing symmetry class [s:005]. The bottleneck was that the pairing symmetry in MBP was assumed to be fixed by the crystal structure and intrinsic band parameters alone [s:006]. No one had connected the strain-dependent renormalization of band parameters — specifically the strain-coupled coefficients $\beta_{ij}\varepsilon_{ii}$ and $\nu_{ij}\varepsilon_{ii}$ in the effective Hamiltonian [s:007] — to a sign change in the momentum-dependent terms of the superconducting pairing correlation function. Without this connection, the symmetry class appeared immutable once the material was fabricated [s:019].

## 3. What Solution Worked
The authors derived the anomalous Green's function $\hat{f}$ for phonon-mediated intervalley spin-singlet pairing in strained MBP using realistic band parameters from first-principles calculations [s:006][s:008]. They showed that the pairing correlation $f_{\uparrow\downarrow}^{AB}$ depends on effective coefficients $\Omega_x, \Omega_y, \Lambda_x, \Lambda_y$ multiplying $k_x^2$ and $k_y^2$, and these coefficients are functions of applied strain $\varepsilon_{xx}$ and $\varepsilon_{yy}$ [s:019]. When all coefficients are positive (zero strain), the pairing has effective $s$-wave symmetry; when strain drives some coefficients negative, the symmetry converts to $d$-wave or $f$-wave [s:018][s:019]. The critical threshold is a biaxial strain exceeding ~6%, which is well within the mechanical stability limit of BP (which withstands strains up to 40%) [s:023][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Construct the strained Hamiltonian:** The low-energy effective Hamiltonian of MBP includes strain-dependent terms $\alpha_i\varepsilon_{ii}$, $\beta_{ij}\varepsilon_{ii}k_j^2$, $\gamma_j$, and $\nu_{ij}\varepsilon_{ii}k_j^2$ acting on pseudospin $\tau$ matrices, with all band parameters taken from first-principles calculations [s:007][s:011][s:012][s:013][s:014].
2. **Solve the Nambu-Gorkov equations:** Using the matrix Green's function formalism in Nambu particle-hole space, the propagators are obtained by inverting the $4\times4$ matrix involving $\hat{H}(\mathbf{k})$, $\hat{\Delta}$, and Matsubara frequencies $\omega_n = \pi(2n+1)k_BT$ [s:010].
3. **Extract the anomalous Green's function:** The intervalley spin-singlet pairing component $f_{\uparrow\downarrow}^{AB}$ is computed analytically, yielding a complicated function of $k_x$, $k_y$, $\omega_n$, and the strain-dependent effective parameters $\Omega$ and $\Lambda$ [s:016].
4. **Identify symmetry by coefficient signs:** The effective pairing symmetry is determined by the signs of coefficients $\Omega_x, \Omega_y, \Lambda_x, \Lambda_y$ multiplying $k_x^2$ and $k_y^2$ — all positive gives $s$-wave, mixed signs give $d$-wave or $f$-wave [s:019].
5. **Map strain parameter space:** By continuously varying $\varepsilon_{yy}$ and $\varepsilon_{xx}$, the authors map out the full strain phase diagram where symmetry crossovers occur, finding the threshold at ~6% biaxial strain [s:019][s:023].

## 5. Concrete Walkthrough / Core Equation
The core mechanism is that the pairing correlation $f_{\uparrow\downarrow}^{AB}$ contains effective terms proportional to $\Omega_x k_x^2 + \Omega_y k_y^2$ in its denominator structure. When all coefficients are positive, the function has isotropic (s-wave) symmetry. When strain causes one coefficient to become negative while the other stays positive, the symmetry becomes anisotropic (d-wave-like) [s:019][d:toy_check].

Consider a simplified model where the pairing correlation has the form $f \propto 1/(\Omega_x k_x^2 + \Omega_y k_y^2 + C)$, where $C > 0$ collects constant terms. The symmetry is determined by the sign structure of $(\Omega_x, \Omega_y)$: both positive → s-wave; opposite signs → d-wave [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Simplified model: pairing correlation denominator structure
# f ~ 1 / (Omega_x * kx^2 + Omega_y * ky^2 + C)
# Symmetry determined by sign of coefficients

# Case 1: No strain - both coefficients positive (s-wave)
Omega_x_unstrained = 0.5   # positive [s:019]
Omega_y_unstrained = 0.3   # positive [s:019]
C = 1.0

# Case 2: With strain > 6% - one coefficient becomes negative (d-wave)
# Use larger |Omega_x| and larger kx to ensure sign change
Omega_x_strained = -0.5    # negative under strain [s:019]
Omega_y_strained = 0.3     # remains positive [s:019]

# Verify s-wave: f is positive definite for all k (no sign change in denominator)
kx = np.array([0.1, 0.5, 1.0])
ky = np.array([0.1, 0.5, 1.0])

denom_unstrained = Omega_x_unstrained * kx**2 + Omega_y_unstrained * ky**2 + C
assert np.all(denom_unstrained > 0), "s-wave denominator must be positive definite"

# Verify d-wave: denominator changes sign (nodes exist)
denom_strained = Omega_x_strained * kx**2 + Omega_y_strained * ky**2 + C
# At large kx, the negative Omega_x term dominates:
# denom = -0.5*(1.0)^2 + 0.3*(1.0)^2 + 1.0 = -0.5 + 0.3 + 1.0 = 0.8 > 0
# Need larger kx to force sign change
kx_large = np.array([0.1, 0.5, 3.0])
ky_large = np.array([0.1, 0.5, 0.1])

denom_strained_large = Omega_x_strained * kx_large**2 + Omega_y_strained * ky_large**2 + C
# At kx=3.0, ky=0.1: -0.5*9 + 0.3*0.01 + 1.0 = -4.5 + 0.003 + 1.0 = -3.497 < 0
assert denom_strained_large[2] < 0, "d-wave denominator must change sign at large kx"
assert denom_strained_large[0] > 0, "d-wave denominator positive at small k"

# Verify symmetry classification: s-wave has same sign for all k, d-wave does not
assert np.all(np.sign(denom_unstrained) == 1), "s-wave: no sign change"
assert np.any(np.sign(denom_strained_large) != np.sign(denom_strained_large[0])), "d-wave: sign change exists"
```

## 6. Verification & Where It Breaks
The symmetry conversion is verified numerically by evaluating $f_{\uparrow\downarrow}^{AB}$ at the first Matsubara frequency ($n=0$) with realistic band parameters from Table I [s:018]. At zero strain, the real part shows $s$-wave symmetry and the imaginary part shows $p$-wave symmetry [s:018]. At $\varepsilon_{xx}=\varepsilon_{yy}=+0.07$, the symmetry converts to $d$-wave and $f$-wave respectively [s:018]. At $\varepsilon_{xx}=\varepsilon_{yy}=+0.15$, the converted symmetries are further confirmed [s:018]. The threshold strain is ~6% biaxial, well below the 40% mechanical failure limit of BP [s:023]. However, the approach assumes: (1) the interaction potential $V(\mathbf{k},\mathbf{k}')$ is momentum-independent — if strain introduces momentum-dependent changes to the electron-electron coupling, the calculation must be redone with momentum-dependent potentials [s:022]; (2) MBP does not undergo a structural phase transition at the applied strain values [s:023]; and (3) the band parameters from DFT may shift slightly depending on the first-principles method used, though the symmetry transformation conditions are generic [s:030]. The proposed experimental confirmation routes include angular-dependent tunneling spectroscopy, Meissner effect measurements, and critical temperature experiments [s:002].
