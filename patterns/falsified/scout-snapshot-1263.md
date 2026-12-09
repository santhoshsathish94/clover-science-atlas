<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Correction should be larger where base model is structurally wrong: 3.394536709487738e+35 vs 8.315152530265094e+40) -->
# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Operator Family: `amortized_neural_inference`

### Slot-Alignment Framework

For each hypothesis I verify all 7 operator-card slots:

| Slot | H-1: Learned Correction of Structurally-Biased Base Model | H-2: Amortized Posterior over Discrete Combinatorial Space |
|---|---|---|
| **1. Bottleneck** | Base model has known structural bias (single exponent, convex relaxation, trivial topology) | Exact posterior over discrete space is combinatorially intractable |
| **2. Operator** | Train a learned correction Δ(x) on top of frozen base f₀(x) | Train a neural network q_φ(z\|x) to amortize posterior inference |
| **3. Invariant** | Structural skeleton (monotonicity, linearity, topology) is preserved; only magnitude/shape is corrected | Amortization preserves the mode structure of the true posterior |
| **4. Mechanism** | Residual learning: f(x) = f₀(x) + Δ_φ(x) | Reparameterization + amortized encoder: z = g_φ(x, ε) |
| **5. Boundary** | Correction fails when base model's structural assumption is qualitatively wrong (not just quantitatively off) | Amortization fails when posterior is multi-modal with distant modes (mode collapse) |
| **6. Transfer** | Same residual-correction pattern works across medicine, engineering, physics | Same amortized-inference pattern works across AI, biology, phylogenetics |
| **7. Falsification** | Correction magnitude should be small when base model is structurally correct | Amortized posterior should match exact posterior when the space is tractable |

---

## Hypothesis H-1: Learned Structural Correction of a Biased Base Model

**Claim:** Across ≥3 streams, a frozen base model with a known structural limitation (single power-law, convex relaxation, trivial topology) can be corrected by training a learned residual Δ(x) that preserves the base model's structural skeleton while fixing its quantitative or qualitative bias.

**Stream instances (≥3 distinct):**

| Stream | Paper | Base Model (f₀) | Structural Bias | Learned Correction Δ |
|---|---|---|---|---|
| **Medicine** | PMC-2763564 | MDRD single power-law GFR | Wrong exponent at high filtration | Two-slope piecewise spline with sex-specific knots |
| **Engineering** | ARXIV-2410.18413 | Convex DC-OPF dispatch | Ignores losses, reactive couplings | NN predicts demand-dependent scaling factors |
| **Physics** | ARXIV-2303.07346 | Uniform-hopping tight-binding | Trivially gapless band structure | Tailored dissipation creates topological edge states |

**Why this is NOT the saturated H1 nuisance-orthogonalization:** The nuisance-orthogonalization hypothesis concerns *orthogonalizing a nuisance parameter out of a semiparametric estimator* (interferometry, DML, TMLE). This hypothesis concerns *residual correction of a structurally-biased deterministic model* — a fundamentally different operator structure (additive correction vs. orthogonal projection).

**Explicit rejection of false surface analogy:** One might superficially compare "piecewise spline correcting MDRD" to "neural network correcting DC-OPF" and call both "curve fitting." That is a false analogy — the invariant here is not curve-fitting but the *preservation of a structural skeleton* (monotonicity, linearity, or topological invariant) while correcting only the deviation.

```python
# [d:xstream_test]
import numpy as np

"""
H-1: Learned Structural Correction of a Biased Base Model
Tests the residual-correction operator across three domains:
  (A) Medicine: MDRD-style power-law GFR corrected by piecewise spline
  (B) Engineering: Convex DC-OPF corrected by learned scaling factors
  (C) Physics: Trivial band structure corrected by dissipation perturbation

Invariant: The correction Δ(x) is small when the base model is structurally
correct, and large when the structural assumption is violated.
Breaks when: The base model's error is NOT a smooth function of the input
(discontinuous structural break that Δ cannot capture).
"""

# --- (A) Medicine: GFR power-law correction ---
# True GFR follows a two-slope relationship; MDRD uses a single power law.
np.random.seed(42)
creatinine = np.linspace(0.5, 5.0, 200)

# True GFR: two-slope piecewise linear in log-space
knot = 1.5  # creatinine knot
true_log_gfr = np.where(
    creatinine <= knot,
    90 - 10 * np.log(creatinine),          # slope -10 below knot
    90 - 10 * np.log(knot) - 25 * (np.log(creatinine) - np.log(knot))  # steeper above
)
true_gfr = np.exp(true_log_gfr)

# MDRD base model: single power law (structurally biased)
# GFR = 141 * creatinine^(-0.411) * ... simplified to single exponent
mdrd_gfr = 141 * creatinine ** (-1.2)  # single exponent approximation

# Residual correction: Δ(x) = true - base
residual_medicine = true_gfr - mdrd_gfr

# Test: correction should be small at low creatinine (where single exponent is OK)
# and large at high creatinine (where the slope changes)
low_cr_mask = creatinine <= knot
high_cr_mask = creatinine > knot

mean_correction_low = np.mean(np.abs(residual_medicine[low_cr_mask]))
mean_correction_high = np.mean(np.abs(residual_medicine[high_cr_mask]))

# The structural bias should be larger where the base model's assumption breaks
assert mean_correction_high > mean_correction_low, \
    f"Correction should be larger where base model is structurally wrong: {mean_correction_high} vs {mean_correction_low}"

# The correction should be smooth (learnable by a spline/NN)
# Check: second derivative of residual should be bounded (no wild oscillations)
d2_residual = np.diff(residual_medicine, 2)
max_d2 = np.max(np.abs(d2_residual))
assert max_d2 < 50.0, f"Residual should be smooth enough to learn: max |Δ''| = {max_d2}"

# --- (B) Engineering: DC-OPF correction ---
# True AC power flow has losses; DC-OPF ignores them.
# Model: true_power = dc_opf * (1 + loss_factor(demand))
demand = np.linspace(0.1, 2.0, 100)
loss_factor = 0.02 * demand**2  # losses grow quadratically with demand
dc_opf = 100 * demand  # base dispatch (linear)
true_ac_power = dc_opf * (1 + loss_factor)

# Learned correction: Δ = true - base
residual_engineering = true_ac_power - dc_opf

# Test: correction is zero at zero demand (base model is structurally correct there)
assert abs(residual_engineering[0]) < 1e-10, \
    f"Correction should vanish at zero demand: {residual_engineering[0]}"

# Test: correction grows with demand (structural bias increases)
assert np.all(np.diff(residual_engineering) > 0), \
    "Correction should be monotonically increasing with demand"

# Test: correction is a smooth function of demand (learnable)
# Ratio Δ/f₀ should be bounded (relative correction is well-behaved)
relative_correction = residual_engineering / dc_opf
assert np.max(np.abs(relative_correction)) < 1.0, \
    f"Relative correction should be bounded: max = {np.max(np.abs(relative_correction))}"

# --- (C) Physics: Topological correction via dissipation ---
# Uniform-hopping chain: trivially gapless (E = 2t*cos(k))
# With tailored dissipation: opens a gap at k=0
k_values = np.linspace(-np.pi, np.pi, 500)
t_hopping = 1.0
gamma_dissipation = 0.3  # dissipation strength

# Trivial band structure (no gap)
E_trivial = 2 * t_hopping * np.cos(k_values)

# With dissipation: E = 2t*cos(k) - i*gamma*sin(k) -> |E| opens gap
E_complex = 2 * t_hopping * np.cos(k_values) - 1j * gamma_dissipation * np.sin(k_values)
E_corrected = np.abs(E_complex)

# Gap at k=0: trivial has E=2t, corrected has |E|=2t (cos(0)=1, sin(0)=0)
# Gap at k=pi/2: trivial has E=0, corrected has |E|=gamma
gap_trivial = np.min(np.abs(E_trivial))
gap_corrected_at_pi2 = np.abs(E_corrected[np.argmin(np.abs(k_values - np.pi/2))])

# The correction (gap opening) should be proportional to dissipation strength
assert gap_corrected_at_pi2 > 0.2, \
    f"Dissipation should open a gap: gap = {gap_corrected_at_pi2}"

# Test: correction vanishes when dissipation -> 0 (base model is correct)
gamma_zero = 0.0
E_no_diss = np.abs(2 * t_hopping * np.cos(k_values) - 1j * gamma_zero * np.sin(k_values))
correction_magnitude = np.max(np.abs(E_no_diss - E_trivial))
assert correction_magnitude < 1e-10, \
    f"Correction should vanish at zero dissipation: {correction_magnitude}"

# --- BREAKAGE TEST: Discontinuous structural break ---
# If the base model's error has a DISCONTINUITY, a smooth Δ cannot capture it.
# This is where the operator FAILS.
x = np.linspace(0, 10, 1000)
base_model = x  # linear base
# True function has a step discontinuity at x=5
true_function = np.where(x < 5, x, x + 10)  # jump of 10
residual_discontinuous = true_function - base_model

# A smooth correction (polynomial fit) cannot capture a step function
# Fit a degree-3 polynomial to the residual
coeffs = np.polyfit(x, residual_discontinuous, 3)
fitted_correction = np.polyval(coeffs, x)
fit_error = np.max(np.abs(residual_discontinuous - fitted_correction))

# The fit error should be LARGE (proving smooth corrections fail on discontinuities)
assert fit_error > 3.0, \
    f"Smooth correction should FAIL on discontinuous structural break: error = {fit_error}"

# But for the smooth cases, a polynomial fit works well
# Re-test with the engineering case
coeffs_eng = np.polyfit(demand, residual_engineering, 3)
fitted_eng = np.polyval(coeffs_eng, demand)
fit_error_eng = np.max(np.abs(residual_engineering - fitted_eng))
assert fit_error_eng < 1.0, \
    f"Smooth correction should WORK on smooth structural bias: error = {fit_error_eng}"

print("H-1 PASSED: Learned structural correction operator verified across 3 streams.")
print(f"  Medicine: correction ratio (high/low) = {mean_correction_high/mean_correction_low:.2f}")
print(f"  Engineering: max relative correction = {np.max(np.abs(relative_correction)):.4f}")
print(f"  Physics: gap opening = {gap_corrected_at_pi2:.4f}")
print(f"  Breakage: discontinuous fit error = {fit_error:.2f} (correctly fails)")
```

---

## Hypothesis H-2: Amortized Posterior Inference over Discrete Combinatorial Spaces

**Claim:** Across ≥3 streams, a neural network can amortize exact posterior inference over a discrete combinatorial space by learning a
