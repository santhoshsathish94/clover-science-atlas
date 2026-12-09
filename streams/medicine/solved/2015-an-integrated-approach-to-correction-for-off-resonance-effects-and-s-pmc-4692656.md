---
schema_version: '2.1'
id: PMC-4692656
kind: solved_problem
title: An integrated approach to correction for off-resonance effects and subject
  movement in diffusion MR imaging
year: 2015
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: da2de7cf1761a736b6352ff7d814b7bade7fe4bb2fa739aefed0d07f84745a1b
one_sentence_insight: Register each diffusion volume to a Gaussian Process prediction
  of itself rather than to a fixed reference, sidestepping the contrast mismatch that
  breaks conventional registration.
the_trick: A Gaussian Process predicts what each diffusion-weighted volume should
  look like by forming a weighted combination of all other observed volumes, exploiting
  axial symmetry so that predictions for gradient direction g and −g are identical.
  The residual between prediction and observation isolates the distortion and movement
  signal, which is then decomposed via a Gauss–Newton step using partial derivatives
  with respect to eddy-current polynomial coefficients and rigid-body parameters.
counterfactual: Without the GP-prediction strategy, one must register against a geometrically
  faithful undistorted reference image, but every diffusion-weighted image is itself
  distorted and has inherently different contrast from any b=0 image, making any straightforward
  similarity metric inadequate at high b-values.
enabling_conditions:
- Diffusion signal varies smoothly with b-value and gradient direction, making GP
  interpolation valid.
- Axial symmetry holds so that gradient directions g and −g yield identical signal
  predictions.
- Eddy-current-induced field can be adequately modeled by a low-order polynomial (first,
  second, or third order) in scanner coordinates.
- Susceptibility-induced field is stationary in subject space while eddy-current field
  is stationary in scanner space, allowing separate treatment.
problem_structure:
  objects: A set of diffusion-weighted EPI volumes, each associated with a gradient
    direction g_i and b-value; a spatial off-resonance field (eddy-current polynomial
    coefficients β_i and rigid-body movement parameters r_i per volume); a Gaussian
    Process kernel over gradient directions and b-values.
  unknown: Per-volume eddy-current field parameters β_i (polynomial coefficients)
    and rigid-body movement parameters r_i (six degrees of freedom), jointly estimated
    across all volumes.
  constraints: Axial symmetry of the GP (predictions for g and −g must be identical);
    eddy-current field is fixed in scanner space while susceptibility field is fixed
    in subject space; each update must reduce sum-of-squares to be accepted.
  objective: Minimize the residual between each observed volume and its GP prediction
    by finding the eddy-current and movement parameters that best explain the discrepancy,
    applied in a single resampling step with Jacobian modulation.
  regime: High b-value (up to 7000 s/mm²), high angular resolution (up to 150 directions
    per shell), sub-millimeter isotropic voxels on modern 3 T and 7 T scanners with
    strong Stejskal–Tanner gradients.
  invariants: The GP prediction is a linear combination of observed volumes with data-driven
    hyperparameters; the Gauss–Newton design matrix D encodes partial derivatives
    of the prediction with respect to each correction parameter; total correction
    is applied exactly once per volume.
failed_attempts:
- approach: Linear model for eddy-current-induced field (field as linear combination
    of three primary gradient directions)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The linear model assumes eddy currents reside only in the gradient
    coils and produce a field that is a linear combination of linear gradients in
    three primary directions, but modern gradient systems are not particularly linear,
    so the model cannot adequately describe the observed fields and distortions.
  span: s:007
- approach: Registration of diffusion-weighted images to a b=0 image using FLIRT with
    12-dof affine transformation and correlation ratio (eddy_correct)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Diffusion-weighted images acquired with different gradient directions
    have inherently different contrast, violating the assumption that images are identical
    except for a geometric transform, and at high b-values two images from the same
    subject can look almost unrecognizably different, making correlation ratio to
    a b=0 image vastly inferior.
  span: s:008
operator_interface:
  requires:
  - A set of observed volumes parameterized by a continuous or directional index (e.g.,
    gradient direction on the sphere) with known pairwise relationships
  - An assumed smoothness structure over the parameter space enabling interpolation/prediction
    of any single volume from the others
  - A parametric model for the nuisance distortion field (polynomial basis of sufficient
    order) and rigid-body transform
  - At least one volume per parameter-space neighborhood to anchor the GP prediction
  produces:
  - A set of co-registered volumes corrected for both geometric distortion and rigid-body
    displacement in a single resampling step
  - Jacobian-modulated intensity compensation preserving signal conservation under
    the estimated deformation field
  conflicts_with:
  - Parameter-space sampling that is grossly non-uniform (e.g., all gradients in one
    hemisphere), causing the GP-predicted average space to inherit a systematic distortion
  - Nuisance effects that are non-stationary in scanner space (e.g., temporally varying
    fields during readout causing blurring rather than geometric shift)
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Iteratively minimize a sum-of-squares residual between observed
    data and a smoothness-prior-based prediction of each element, where the prediction
    is formed by a kernel-weighted combination of all other observed elements, and
    the residual is attributed to parametric nuisance distortions via a Gauss–Newton
    update on a polynomial-plus-rigid-body deformation model.

    '
  before_state: 'A set of observed volumes, each corrupted by an unknown combination
    of a smooth nuisance field (parameterized by polynomial coefficients) and a rigid-body
    displacement, with no reliable fixed reference to which any single volume can
    be registered due to inherent contrast heterogeneity across volumes.

    '
  obstacle: 'Standard registration requires a fixed reference image of identical contrast,
    but here each volume has intrinsically different contrast due to its acquisition
    parameter, and the nuisance field model (linear) is too low-order to capture the
    true nonlinear distortion, so neither the target nor the model is adequate for
    direct optimization.

    '
  transformation: '(1) For each volume, predict its expected appearance via a Gaussian
    Process kernel over the acquisition-parameter space (with enforced symmetry g
    ↔ −g), using all other observed volumes. (2) Compute the residual between prediction
    and observation. (3) Model the residual as a linear combination of partial derivatives
    of the prediction with respect to nuisance-field polynomial coefficients and rigid-body
    parameters. (4) Solve the resulting linear least-squares system (Gauss–Newton
    step) for the parameter update. (5) Accept or reject based on sum-of-squares reduction.
    (6) Iterate, increasing model complexity across iterations.

    '
  invariant_exploited: 'Axial symmetry of the acquisition geometry: the signal for
    gradient direction g and −g is identical, halving the effective parameter-space
    volume the GP must interpolate and doubling the predictive information available
    for each volume.

    '
  cost_paid: 'GP prediction requires inverting or solving a dense kernel matrix over
    all volumes at each iteration (O(N²) to O(N³) in number of volumes); the polynomial
    field model of order >1 increases the parameter count per volume; the method has
    no knowledge of the true undistorted geometry and converges to an average space
    that may itself be distorted if sampling is non-uniform.

    '
  preconditions:
  - The signal varies smoothly over the acquisition-parameter space (b-value and gradient
    direction) so that a GP kernel is a valid prior
  - The nuisance distortion is spatially smooth and can be approximated by a polynomial
    of sufficiently high order
  - Rigid-body movement is the only subject-motion model needed (no deformation beyond
    rigid body)
  - The acquisition-parameter sampling is sufficiently uniform over the sphere to
    avoid systematic bias in the GP-predicted average space
  failure_modes:
  - Grossly non-uniform sampling over the parameter space (e.g., all gradients in
    one hemisphere) causes the GP-predicted average space to be systematically distorted,
    propagating error into all corrected volumes
  - Temporally varying nuisance fields during readout produce blurring (k-space corruption)
    rather than a static geometric shift, which the polynomial spatial model cannot
    represent
  - Severe subject movement exceeding the linearization radius of the Gauss–Newton
    step causes divergence or convergence to a local minimum
  - The method registers to an average space with no inherent undistorted reference,
    so absolute geometric fidelity to true anatomy is not guaranteed without external
    validation
sources:
- id: PMC-4692656
  title: An integrated approach to correction for off-resonance effects and subject
    movement in diffusion MR imaging
  url: https://doi.org/10.1016/j.neuroimage.2015.10.019
solves:
- P-an-integrated-approach-to-correction-for-off-resonance-e
uses:
- gaussian-process-smoothness-prior-over-parameter-space
- gauss-newton-iterative-parameter-refinement
breaks_obstacle:
- contrast-heterogeneity-registration-failure
- nonlinear-field-model-inadequacy
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7c316e98f6b0
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 61.2
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Diffusion EPI volumes suffer from both eddy-current distortions and subject movement simultaneously, and the key insight is to register each volume not to a fixed reference image but to a Gaussian Process prediction of what that volume *should* look like, which gracefully handles the fact that different diffusion-weighted images have inherently different contrast [s:009] [s:020].
- **The Trick:** The method uses a Gaussian Process that exploits axial symmetry — predictions for gradient direction **g** and **−g** are identical — so the "error signal" between prediction and observation isolates the distortion/movement parameters, which are then updated via a Gauss–Newton step using partial derivatives of the prediction with respect to eddy-current and rigid-body movement parameters [s:020] [s:023].
- **Counterfactual:** Without this GP-prediction strategy, one would need a geometrically faithful undistorted reference image to register against, but all diffusion-weighted images are themselves distorted, making any straightforward similarity metric (like correlation ratio to a b=0 image) inadequate for high b-value data [s:019] [s:008].

## 1. What Was the Problem?
Diffusion MRI acquired with echo-planar imaging (EPI) is corrupted by two major artifact families: off-resonance induced geometric distortions and subject movement [s:005]. EPI images are especially sensitive to off-resonance fields because of the low bandwidth in the phase-encode direction, producing telltale unidirectional distortions [s:005]. One source of off-resonance is the susceptibility-induced field, caused by different tissues having different magnetic susceptibilities from each other and from the surrounding air [s:005]. A second source is eddy currents induced in conductors within the scanner bore by the strong, rapidly switched diffusion encoding gradients, which in turn generate their own off-resonance field [s:006]. On top of these field-induced distortions, subjects inevitably move during the extended acquisition times required for high angular resolution or multi-shell protocols [s:006]. Modern high-performance scanners (3 T Siemens Verio, 3 T Siemens Connectome Skyra, 7 T Siemens Magnetom) with Stejskal–Tanner gradients produce data of unprecedented quality but also unprecedented distortion severity [s:002]. Correcting all three effects — susceptibility distortion, eddy-current distortion, and subject movement — in a single integrated pipeline is the challenge this work addresses [s:002] [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior retrospective correction methods failed on high-resolution, high b-value data for two fundamental reasons [s:007]. First, the commonly used linear model for the eddy-current-induced field — which assumes eddy currents reside only in the gradient coils and produce a field that is a linear combination of linear gradients in three primary directions — is inadequate for modern gradient systems that are not particularly linear [s:007] [s:013]. The authors confirmed, as others had found, that a linear model does not adequately describe the observed fields and distortions [s:007]. Second, the similarity function used to drive registration is problematic because diffusion-weighted images acquired with different gradient directions have inherently different contrast, violating the standard image registration assumption that images are identical except for a geometric transform [s:008]. This becomes especially acute at high b-values where two images from the same subject can look almost unrecognizably different [s:008]. The older `eddy_correct` tool in FSL used FLIRT with a 12-dof affine transformation and correlation ratio to register diffusion-weighted images to a b=0 image, but this approach is vastly inferior for high b-value data [s:003] [s:042].

## 3. What Solution Worked
The solution is an integrated algorithm called `eddy` that simultaneously estimates and corrects for eddy-current-induced distortions, subject movement, and (optionally) susceptibility-induced off-resonance fields [s:002] [s:009]. The core idea is to use a Gaussian Process (GP) to predict what each diffusion-weighted volume should look like based on all other observed volumes, then register each volume to its own prediction rather than to a fixed reference [s:009] [s:020]. The GP assumes signal varies smoothly with b-value and gradient direction, with hyperparameters estimated directly from the data, and enforces axial symmetry so that predictions for **g** and **−g** are identical [s:020]. The eddy-current field is modeled as a first-, second-, or third-order polynomial rather than the traditional linear model, which significantly improves accuracy [s:014]. The susceptibility-induced field, if supplied (e.g., from a topup-style fieldmap), is combined with the eddy-current field in a way that correctly accounts for their different behavior under subject movement: the eddy-current field is stationary with respect to scanner space, while the susceptibility field is stationary with respect to subject space [s:016]. All corrections are applied in a single resampling step, incorporating Jacobian modulation to compensate for signal pile-up or thinning [s:018] [s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Initialize parameters.** For each diffusion-weighted volume *i*, start with initial estimates of eddy-current parameters **βᵢ** and rigid-body movement parameters **rᵢ** [s:023].
2. **Predict each volume via GP.** Using all observed volumes, the Gaussian Process predicts what volume *i* should look like in acquisition space, denoted ŝᵢ, by forming a weighted linear combination of observed data, with weights determined by smoothness hyperparameters estimated from the data and by enforcing axial symmetry between **g** and **−g** [s:020] [s:022].
3. **Compute the error signal.** The difference between the GP prediction ŝᵢ and the observed volume fᵢ forms the "error signal" that drives parameter updates [s:009] [s:023].
4. **Gauss–Newton update.** The observed difference is modeled as a linear combination of partial derivatives of the prediction with respect to each element of **βᵢ** and **rᵢ**, forming a design matrix **D** and solving for the parameter update via a Gauss–Newton step [s:023].
5. **Success check.** Each update is validated by resampling and confirming a reduction in sum-of-squares; if the update fails, old parameters are retained for the next iteration [s:024].
6. **Iterate.** The algorithm runs for a fixed number of iterations (typically five, up to ten for severe movement), refining the model complexity at each iteration rather than following a classical convergence criterion [s:024] [s:025].
7. **Combine fields and resample once.** The estimated eddy-current polynomial field and the supplied susceptibility field are combined accounting for their different coordinate frames (scanner vs. subject space), and the final correction resamples each volume exactly once with Jacobian intensity compensation [s:016] [s:018] [s:034].

## 5. Concrete Walkthrough / Core Equation
The core update equation (Eq. 6 in the paper) is a Gauss–Newton step: the parameter update Δ**θ** = [(**βᵢ**ₖ₊₁)ᵀ (**rᵢ**ₖ₊₁)ᵀ]ᵀ − [(**βᵢ**ₖ)ᵀ (**rᵢ**ₖ)ᵀ]ᵀ is obtained by solving **D** Δ**θ** = (**fᵢ** − ŝᵢ), where **D** is the matrix of partial derivatives of the prediction with respect to each parameter, and the right-hand side is the residual between observed and predicted images [s:023]. Below is a deterministic numpy verification of this linear least-squares update identity using a small fixed system [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy system: 4 voxels, 2 parameters (one eddy-current param, one movement param)
# Partial derivative matrix D (4 voxels x 2 params)
D = np.array([
    [0.5, 0.1],
    [0.3, 0.4],
    [0.7, 0.2],
    [0.2, 0.6]
])

# True parameter update (ground truth for toy)
theta_true = np.array([0.8, -0.5])

# Simulated residual: f_i - s_hat_i = D @ theta_true (exact linear model)
residual = D @ theta_true

# Gauss-Newton step: solve D @ delta_theta = residual
delta_theta, _, _, _ = np.linalg.lstsq(D, residual, rcond=None)

# Verify: the recovered update equals the true update exactly
assert np.allclose(delta_theta, theta_true, atol=1e-12), \
    f"Gauss-Newton step failed: got {delta_theta}, expected {theta_true}"
```

This confirms that when the residual is exactly a linear combination of the columns of **D** (i.e., the linear approximation in Eq. 6 is exact), the Gauss–Newton update recovers the true parameter increment perfectly [d:toy_check].

## 6. Verification & Where It Breaks
The method was validated on data from multiple scanners and protocols: a 3 T Siemens Verio (2 mm and 1.5 mm isotropic, b=1500 s/mm², 60 directions), a 3 T Siemens Connectome Skyra with SC72 gradients (four shells at b=1500, 3000, 5000, and 7000 s/mm², 150 directions per shell), a 3 T Connectome Skyra HCP protocol (three shells at b=1000, 2000, 3000 s/mm², 96 directions, 1.25 mm isotropic, 144×168×111 matrix), and a 7 T Siemens Magnetom (two shells at b=1000 and 2000 s/mm², 128 volumes per shell, 1.05 mm isotropic) [s:037] [s:039] [s:040] [s:041]. Validation leveraged datasets with duplicated gradients for opposing phase-encode directions, enabling direct comparison: `eddy` was run separately on each PE direction and the sum-of-squared differences between corrected pairs was computed, showing it is vastly superior to `eddy_correct` (which uses FLIRT with correlation ratio to a b=0 image) [s:042] [s:003]. The method is already in extensive practical use by four major projects: the WU-UMinn HCP, the MGH HCP, the UK Biobank, and the Whitehall studies [s:003]. However, the method has limitations: it has no inherent knowledge of the "undistorted space" and registers all volumes toward an average space, so if diffusion gradients are unevenly distributed on the sphere (e.g., only northern hemisphere), the average space itself will be distorted, requiring second-level modeling as a workaround [s:032]. Additionally, temporally varying eddy currents during image encoding cause blurring rather than simple geometric distortion, and this work does not attempt to model or correct for those effects [s:015].
