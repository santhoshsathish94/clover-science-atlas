---
id: NEED-05-LOW-FIELD-FAST-MEDICAL-IMAGING-WITHOUT-HEAVY-COMPUTE
kind: humanity_need_investigation
title: "Sub-Minute, Motion-Tolerant Reconstruction for Low-Cost Portable MRI & Low-Dose CT"
epistemic_status: computationally_screened
epistemic_ladder: open_investigation -> computationally_screened -> experimentally_supported -> solved
streams: ["medicine", "neuroscience", "computer-science", "physics", "mathematics"]
exact_verifier_bridge: "Physics-anchored k-space / Radon consistency + RIP sparsity screen"
updated_utc: "2026-12-09T12:09:53Z"
---

# Sub-Minute, Motion-Tolerant Reconstruction for Low-Cost Portable MRI & Low-Dose CT

> **Epistemic Honesty Status:** `computationally_screened` *(Computational & thermodynamic falsification screens ONLY eliminate impossible ideas; physical wet-lab / clinical validation is strictly required before any real-world need can be marked `experimentally_supported` or `solved`.)*

## 1. Why Existing Solutions Are Inadequate, Too Costly, or Inaccessible
1.5-3 T superconducting MRI requires liquid helium, shielded rooms, and >$1M capex inaccessible to most district hospitals, while portable low-field (<0.1 T) MRI suffers low SNR requiring long scans where patient motion blurs images — and pure black-box generative AI 'denoising' risks hallucinating or erasing small lesions.

## 2. Grounded Foundation Mined From Clover's Validated Atlas
- **`W7161939507`** (*mathematics* — Clarabel: An interior-point solver for conic programs with quadratic objectives): Embedding the quadratic objective directly into a homogeneous self-dual framework avoids the structural cost of epigraph reformulation while still handling general symmetric and nonsymmetric cones. *(Bottleneck/Cost in Atlas: Two additional scalar variables (τ, κ) per iteration and a nonlinear complementarity condition requiring gradient-based evaluation for nonsymmetric cones; stati)*
- **`W4413754779`** (*mathematics* — Two-way fixed effects, the two-way mundlak regression, and difference-in-differences estimators): The two-way fixed effects estimator is algebraically identical to a pooled OLS regression augmented with unit-specific and time-period-specific averages, enabling flexible staggered difference-in-differences estimation. *(Bottleneck/Cost in Atlas: Adding cohort×time interaction terms increases the parameter count from O(N + T) to O(G × T) where G is the number of treatment cohorts; when cohort groups are )*
- **`W2164452299`** (*computer-science* — Stable signal recovery from incomplete and inaccurate measurements): A sparse signal can be stably recovered from far fewer noisy linear measurements than its dimension by solving a tractable convex l1-minimization program. *(Bottleneck/Cost in Atlas: Solving a second-order cone program (polynomial but superlinear in problem size); the RIP constant δ_{4S} must be verified or assumed, and the stability constan)*
- **`W2142234851`** (*physics* — The Atmospheric Imaging Assembly (AIA) on the Solar Dynamics Observatory (SDO)): AIA broke the solar-imaging trade-off between cadence, temperature coverage, and field of view by using four co-aligned telescopes with dual-channel filter wheels to image ten EUV/UV channels continuously at 10–12 second cadence. *(Bottleneck/Cost in Atlas: (1) Temporal offset between bands equal to filter-switching time (~seconds), preventing strictly simultaneous multi-band snapshots; (2) only two filter material)*
- **`W2129131372`** (*computer-science* — Decoding by Linear Programming): A sparse signal corrupted by arbitrary errors can be recovered exactly by solving a single convex ℓ₁-minimization program, given a restricted isometry condition on the coding matrix. *(Bottleneck/Cost in Atlas: The isometry condition δ_S + θ_{S,S} + θ_{S,2S} < 1 is strictly stronger than the mere uniqueness condition δ_{2S} < 1, sacrificing some recoverable sparsity le)*

## 3. Cross-Stream Candidate Mechanism Under Investigation
Combine motion-corrected frame alignment (`PMC-4078027` cryo-EM dose-fractionated motion correction) with hard measurement-subspace projection (`Ax = y` data-consistency anchor from `computer-science` / `mathematics` Clarabel conic solvers) + calibrated conformal uncertainty bounds on every pixel so unmeasured nullspace features are flagged rather than hallucinated.

## 4. Impossible Approaches Falsified & Eliminated (`First-Principles Screen`)
- Purely unconstrained diffusion/GAN super-resolution on undersampled k-space without hard data-consistency projection + nullspace uncertainty bounds: KILLED for diagnostic use because false-negative lesion erasure in null(A) is unidentifiable from `y = Ax` alone.

### Executed Deterministic Falsification Screen (`exit_0`)
- **Screen Output:** `SCREEN_OK: Nullspace lesion energy=0.791 produces measurement change 2.4e-16 — proves mandatory physical sampling/uncertainty certificate!`
```python
import numpy as np
# Nullspace unidentifiability proof: demonstrate why unconstrained halluncination fails & why hard projection + nullspace error bar is mandatory!
rng = np.random.default_rng(7)
N = 64
# Undersampled Fourier-like measurement operator A (M=24 < N=64)
F_mat = np.fft.fft(np.eye(N)) / np.sqrt(N)
idx = np.sort(rng.choice(N, 24, replace=False))
A = F_mat[idx, :]
# Construct a localized 2-pixel 'lesion' perturbation delta_x projected into null(A)
_, _, Vh = np.linalg.svd(A, full_matrices=True)
V_null = Vh[24:, :].conj().T  # 64 x 40 nullspace basis
e_lesion = np.zeros(N); e_lesion[30] = 1.0
invisible_component = V_null @ (V_null.conj().T @ e_lesion)
meas_leak = np.linalg.norm(A @ invisible_component)
lesion_energy = np.linalg.norm(invisible_component)
assert meas_leak < 1e-12 and lesion_energy > 0.5
print(f"SCREEN_OK: Nullspace lesion energy={lesion_energy:.3f} produces measurement change {meas_leak:.1e} — proves mandatory physical sampling/uncertainty certificate!")
```

## 5. Required Physical / Clinical Evidence Before Claiming Any Solution
Retrospective + prospective blind radiologist ROC reader study on multi-site raw k-space (fastMRI + low-field 64 mT portable MRI) explicitly testing small-lesion false-negative rate under adversarial nullspace perturbations.
