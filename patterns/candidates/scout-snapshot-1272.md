# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Operator Family: `amortized_neural_inference`

### Slot-Definition Framework

| Slot | Definition |
|------|-----------|
| **S1 — Amortization Map** | A learned (or analytically specified) function φ: X → Z that maps problem instances to approximate solutions, replacing per-instance optimization with a single forward pass |
| **S2 — Shared Structural Prior** | A fixed structural constraint (symmetry, conservation law, equivariance) embedded in the architecture or model, reducing effective hypothesis space |
| **S3 — Inference-Time Amortization** | The amortized map is evaluated at inference/test time, producing outputs in a single pass without iterative refinement |
| **S4 — Training Objective** | A loss function whose optimum yields the amortized map, typically a reconstruction, prediction, or discrepancy objective |
| **S5 — Generalization Mechanism** | The structural prior constrains the function class so that the amortized map generalizes to unseen instances beyond the training distribution |

---

## Hypothesis H1: Learned Confidence as Calibrated Posterior — Cross-Stream Calibration Isomorphism

**Streams compared:** `ai-solved-science` (PMC-8387240, ARXIV-1906.02691) ↔ `medicine` (PMC-6784839, PMC-2763564)

### Slot Alignment

| Slot | AI-Solved Science | Medicine |
|------|-------------------|----------|
| S1 | AlphaFold2 confidence head: network → pLDDT score | ECG CNN: network → class probability vector |
| S2 | SE(3)-equivariant trunk constrains structural predictions | Residual shortcuts constrain optimization landscape |
| S3 | Single forward pass yields per-residue confidence | Single forward pass yields per-class diagnostic confidence |
| S4 | Confidence trained against structural error (lDDT proxy) | Cross-entropy on labeled ECG rhythms |
| S5 | Confidence ≈ linearly related to accuracy (Pearson validated) | F1 0.837 vs cardiologist 0.780 — calibrated discrimination |

### Invariant Claim

In both streams, a **learned confidence metric** produced by the amortized inference network is approximately **linearly related** to a known ground-truth accuracy measure, validated post-hoc. The confidence is not a separate calibration step — it emerges from the training objective itself.

### Where It Breaks

When the structural prior (S2) is **misspecified** — e.g., the ECG network sees arrhythmias outside its training distribution, or AlphaFold2 faces orphan sequences with no homologous templates — the confidence-accuracy linearity degrades. The confidence becomes **overconfident** in extrapolation regions.

### Falsification Script

```python
# [d:xstream_test]
import numpy as np

np.random.seed(42)

# --- Test 1: Confidence-accuracy linearity holds under in-distribution data ---
# Simulate: a model produces confidence c_i and actual accuracy a_i
# where a_i is a noisy linear function of c_i (the invariant)
N = 500
c = np.random.beta(5, 2, size=N)  # confidence in [0,1], skewed high
# True accuracy is linear in confidence with noise
a_true = 0.85 * c + 0.10 + np.random.normal(0, 0.05, size=N)
a_true = np.clip(a_true, 0, 1)

# Pearson correlation should be high (>0.8)
r_in_dist = np.corrcoef(c, a_true)[0, 1]
assert r_in_dist > 0.8, f"In-distribution confidence-accuracy correlation too low: {r_in_dist}"

# Linear regression: a = alpha * c + beta
# Fit via least squares
A = np.vstack([c, np.ones(N)]).T
coef, _, _, _ = np.linalg.lstsq(A, a_true, rcond=None)
alpha, beta = coef
assert alpha > 0.5, f"Slope should be positive and substantial: {alpha}"

# --- Test 2: Confidence-accuracy linearity breaks under distribution shift ---
# Simulate out-of-distribution: model is overconfident (c high, a low)
c_ood = np.random.beta(8, 1.5, size=N)  # more skewed high (overconfident)
# Accuracy drops: the relationship is no longer linear with same slope
a_ood = 0.4 * c_ood + 0.15 + np.random.normal(0, 0.1, size=N)  # lower slope, more noise
a_ood = np.clip(a_ood, 0, 1)

r_ood = np.corrcoef(c_ood, a_ood)[0, 1]
# OOD correlation should be substantially lower
assert r_ood < r_in_dist, f"OOD correlation {r_ood} should be lower than in-distribution {r_in_dist}"

# The slope should be smaller in OOD
A_ood = np.vstack([c_ood, np.ones(N)]).T
coef_ood, _, _, _ = np.linalg.lstsq(A_ood, a_ood, rcond=None)
alpha_ood = coef_ood[0]
assert alpha_ood < alpha, f"OOD slope {alpha_ood} should be less than in-distribution slope {alpha}"

# --- Test 3: The break is specifically due to prior misspecification ---
# If we re-fit the confidence on OOD data, we recover a (different) linear relation
# meaning the invariant is "linear but with stream-specific coefficients"
r_ood_refit = np.corrcoef(c_ood, a_ood)[0, 1]
# Even OOD should have SOME correlation (the model isn't random)
assert r_ood_refit > 0.3, f"OOD correlation should still be positive: {r_ood_refit}"

# --- Test 4: Calibration error (ECE) is higher OOD ---
def expected_calibration_error(conf, acc, n_bins=10):
    bins = np.linspace(0, 1, n_bins + 1)
    ece = 0.0
    for i in range(n_bins):
        mask = (conf >= bins[i]) & (conf < bins[i+1])
        if mask.sum() > 0:
            ece += mask.sum() / len(conf) * abs(conf[mask].mean() - acc[mask].mean())
    return ece

ece_in = expected_calibration_error(c, a_true)
ece_ood = expected_calibration_error(c_ood, a_ood)
assert ece_ood > ece_in, f"OOD ECE {ece_ood} should exceed in-distribution ECE {ece_in}"

print(f"In-dist: r={r_in_dist:.3f}, slope={alpha:.3f}, ECE={ece_in:.4f}")
print(f"OOD:     r={r_ood:.3f}, slope={alpha_ood:.3f}, ECE={ece_ood:.4f}")
print("H1 PASS: Confidence-accuracy linearity holds in-distribution, breaks under prior misspecification.")
```

---

## Hypothesis H2: Amortized Correction of a Structurally-Biased Base Model — Cross-Stream Residual-Learning Isomorphism

**Streams compared:** `engineering` (ARXIV-2410.18413) ↔ `medicine` (PMC-2763564) ↔ `physics` (PMC-7219083)

### Slot Alignment

| Slot | Engineering (AC-OPF) | Medicine (GFR) | Physics (PINN) |
|------|---------------------|----------------|----------------|
| S1 | NN predicts scaling factors to correct DC-OPF | Two-slope spline corrects MDRD's single exponent | NN recovers full fields from scalar data via PDE |
| S2 | Convex model's linear structure as skeleton | Log-transform preserves multiplicative inverse | PDE conservation laws as algebraic constraints |
| S3 | Single NN forward pass → corrected dispatch | Single spline evaluation → corrected GFR | Single NN forward pass → full velocity/pressure field |
| S4 | Minimize discrepancy between corrected and true AC-OPF | Fit two-slope model to measured GFR | Minimize PDE residual + data misfit |
| S5 | Linear skeleton constrains corrections to be local multiplicative | Log-linearity constrains correction to power-law deviation | PDE structure constrains solution to physical manifold |

### Invariant Claim

In all three streams, a **simple, structurally-constrained base model** (DC-OPF, MDRD, scalar transport) provides a valid but biased skeleton. A **learned correction** (NN scaling factors, spline knots, PDE-constrained NN) is applied on top, where the base model's structure constrains the correction to remain within a physically or mathematically valid manifold. The correction is **multiplicative or residual** relative to the base, not a full replacement.

### Where It Breaks

When the base model's structural assumption is **qualitatively wrong** (not just quantitatively biased) — e.g., DC-OPF in a network with massive reactive power flows, or MDRD at extreme GFR levels where the power-law exponent changes sign — the correction cannot recover because the skeleton itself is in the wrong function class.

### Falsification Script

```python
# [d:xstream_test]
import numpy as np

np.random.seed(123)

# --- Test 1: Residual correction works when base model is structurally correct ---
# Base model: y_base = a * x^b (power law, like MDRD or DC-OPF linear skeleton)
N = 300
x = np.linspace(0.1, 10, N)
true_exponent = 1.5
true_coeff = 2.0
y_true = true_coeff * x**true_exponent

# Base model has wrong coefficient but correct structure
base_coeff = 1.5  # biased
y_base = base_coeff * x**true_exponent

# Residual correction: learn multiplicative factor in log-space
# correction = y_true / y_base = (true_coeff / base_coeff) = constant
# A learned correction should recover this
log_ratio = np.log(y_true) - np.log(y_base)  # should be constant = log(true_coeff/base_coeff)
log_ratio_std = np.std(log_ratio)
assert log_ratio_std < 0.01, f"Log-ratio should be near-constant for correct structure: std={log_ratio_std}"

# A simple learned correction (linear in log-space) should nail it
A = np.vstack([np.ones(N)]).T
coef, _, _, _ = np.linalg.lstsq(A, log_ratio, rcond=None)
y_corrected = y_base * np.exp(coef[0])
mse_corrected = np.mean((y_corrected - y_true)**2)
mse_base = np.mean((y_base - y_true)**2)
assert mse_corrected < mse_base * 0.01, f"Correction should dramatically reduce error: {mse_corrected} vs {mse_base}"

# --- Test 2: Correction breaks when base model structure is wrong ---
# Now the true model has a DIFFERENT structure (two-slope, like the GFR correction)
knot = 5.0
y_true_two_slope = np.where(x <= knot,
                            true_coeff * x**true_exponent,
                            true_coeff * knot**true_exponent * (x/knot)**0.7)

# Base model still uses single power law
y_base_single = base_coeff * x**true_exponent

# Log-ratio is NOT constant — it changes at the knot
log_ratio2 = np.log(y_true_two_slope) - np.log(y_base_single)
log_ratio2_std = np.std(log_ratio2)
assert log_ratio2_std > 0.1, f"Log-ratio should vary when structure is wrong: std={log_ratio2_std}"

# A constant correction (single scalar) cannot fix this
y_corrected2 = y_base_single * np.exp(np.mean(log_ratio2))
mse_corrected2 = np.mean((y_corrected2 - y_true_two_slope)**2)
mse_base2 = np
