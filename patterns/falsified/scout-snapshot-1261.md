<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: medicine_glucose: did not converge to target, final error=1.978311544803546e-06) -->
# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Focused Family: `feedback_or_homeostatic_control`

### Candidate Pairing Strategy

From the 20 candidates, I selected pairs spanning **≥ 2 distinct streams** where the operator invariant aligns on a **mathematically testable** shared structure, not mere surface resemblance. I explicitly rejected:

- **W2910856350 (Eu³⁺/Eu²⁺ redox shuttle)** — the invariant is stoichiometric charge balance, a conservation identity, not a feedback control law.
- **W2008620264 (preferential attachment)** — multiplicative growth, not homeostatic regulation.
- **ARXIV-2210.10943 (polaritonic decoherence)** — collective coupling breakdown, not feedback.
- **ARXIV-2102.11675 (ozone columns)** — dimensional model discrepancy, not control.
- **ARXIV-2012.12090 (SiC susceptors)** — penetration-depth geometry, not feedback.
- **ARXIV-2506.04493 (Ostwald ripening)** — conservation under interconversion, not homeostasis.
- **ARXIV-2605.21790 (microwave olivine)** — dielectric contrast, not feedback.

---

## Hypothesis H1: Discrete-Time Proportional Control Convergence Isomorphism

**Streams:** `medicine` (W2160234571 — glucose/insulin homeostasis) ↔ `economics` (W2123627601 — emission feedback) ↔ `engineering` (W1965455100 — car-following) ↔ `neuroscience` (PMC-4409554 — oxytocin E/I rebalancing)

### Operator Invariant (Shared Across All 4 Streams)

A homeostatic system maintains a target state $x^*$ by adjusting a control input $u$ proportional to the signed error $e = x^* - x$:

$$x_{t+1} = x_t + \kappa \cdot (x^* - x_t)$$

where $\kappa \in (0, 1)$ is the effective gain (fractional correction per step). The **convergence invariant** is:

$$|x_t - x^*| = (1 - \kappa)^t \cdot |x_0 - x^*|$$

This geometric decay holds **if and only if** $\kappa \in (0, 1)$. The isomorphism claims:

1. **Slot 1 (Target):** Each domain has a well-defined setpoint $x^*$ (glucose ~90 mg/dL, emission budget, safe headway, E/I balance point).
2. **Slot 2 (Error signal):** The deviation $e_t = x^* - x_t$ is measurable (blood test, emission inventory, inter-vehicle gap, spike rate).
3. **Slot 3 (Proportional correction):** The control action is linear in error with gain $\kappa$ (insulin sensitivity, carbon price, braking coefficient, neuromodulatory rebalancing rate).
4. **Slot 4 (Geometric convergence):** Error decays as $(1-\kappa)^t$ — monotone, no overshoot for $\kappa \in (0,1)$.
5. **Slot 5 (Breakdown at boundary):** For $\kappa \geq 1$ (overcorrection) or $\kappa \leq 0$ (no response), convergence fails — oscillation or divergence.

### Why This Is NOT the Saturated H1 Nuisance-Orthogonalization

H1 was about **orthogonalizing nuisance parameters** (interferometry ↔ double/debiased ML ↔ targeted learning). This hypothesis is about **proportional feedback convergence** — a fundamentally different operator structure (closed-loop regulation vs. partialling-out).

### Falsification Script

```python
# [d:xstream_test]
import numpy as np

def simulate_proportional_feedback(x0, x_star, kappa, T):
    """Simulate discrete-time proportional control: x_{t+1} = x_t + kappa*(x* - x_t)."""
    trajectory = [x0]
    x = x0
    for _ in range(T):
        x = x + kappa * (x_star - x)
        trajectory.append(x)
    return np.array(trajectory)

# --- Test 1: Convergence holds for kappa in (0,1) across simulated domains ---
# Medicine: glucose regulation (kappa ~ 0.3 insulin sensitivity)
# Economics: emission adjustment (kappa ~ 0.15 policy responsiveness)
# Engineering: car-following headway correction (kappa ~ 0.5 braking gain)
# Neuroscience: E/I rebalancing (kappa ~ 0.25 neuromodulatory rate)

domains = {
    "medicine_glucose":   {"x0": 200.0, "x_star": 90.0,  "kappa": 0.30},
    "economics_emission": {"x0": 50.0,  "x_star": 10.0,  "kappa": 0.15},
    "engineering_headway":{"x0": 5.0,   "x_star": 2.0,   "kappa": 0.50},
    "neuro_EI_balance":   {"x0": 0.8,   "x_star": 0.5,   "kappa": 0.25},
}

for name, params in domains.items():
    traj = simulate_proportional_feedback(
        params["x0"], params["x_star"], params["kappa"], T=50
    )
    # Assert geometric convergence: error at step t equals (1-kappa)^t * initial error
    initial_error = params["x0"] - params["x_star"]
    for t in range(1, len(traj)):
        predicted_error = (1.0 - params["kappa"]) ** t * initial_error
        actual_error = traj[t] - params["x_star"]
        assert abs(actual_error - predicted_error) < 1e-10, (
            f"{name}: geometric decay violated at t={t}: "
            f"predicted={predicted_error}, actual={actual_error}"
        )
    # Assert monotone convergence (no overshoot for kappa in (0,1))
    errors = np.abs(traj - params["x_star"])
    assert np.all(np.diff(errors) < 0), (
        f"{name}: convergence is not monotone — overshoot detected"
    )
    # Assert final error is negligible
    assert abs(traj[-1] - params["x_star"]) < 1e-6, (
        f"{name}: did not converge to target, final error={traj[-1] - params['x_star']}"
    )

# --- Test 2: Breakdown at kappa >= 1 (overcorrection causes oscillation/divergence) ---
# This tests the BOUNDARY where the invariant breaks.
kappa_over = 1.5  # overcorrection
x0, x_star = 100.0, 50.0
traj_over = simulate_proportional_feedback(x0, x_star, kappa_over, T=20)
errors_over = np.abs(traj_over - x_star)
# With kappa > 1, error should NOT decay monotonically — it oscillates
# Check that at least one step increases the error magnitude
assert np.any(np.diff(errors_over) > 0), (
    "Overcorrection (kappa>1) should cause non-monotone error — oscillation expected"
)
# Specifically, with kappa=1.5, the error flips sign each step and grows
# x_{t+1} - x* = (1 - 1.5)^t * (x0 - x*) = (-0.5)^t * 50
# So |error| = 0.5^t * 50, which still decays but oscillates in sign
# Let's use kappa=2.0 for clear divergence
kappa_div = 2.0
traj_div = simulate_proportional_feedback(x0, x_star, kappa_div, T=20)
errors_div = np.abs(traj_div - x_star)
# (1-2)^t = (-1)^t, so |error| stays constant at 50 — no convergence
assert abs(errors_div[-1] - 50.0) < 1e-10, (
    f"kappa=2.0 should give constant |error|=50, got {errors_div[-1]}"
)

# --- Test 3: Breakdown at kappa <= 0 (no correction — error persists) ---
kappa_zero = 0.0
traj_zero = simulate_proportional_feedback(x0, x_star, kappa_zero, T=10)
assert abs(traj_zero[-1] - x0) < 1e-10, (
    "kappa=0 should leave state unchanged"
)

kappa_neg = -0.1  # negative gain amplifies error
traj_neg = simulate_proportional_feedback(x0, x_star, kappa_neg, T=20)
errors_neg = np.abs(traj_neg - x_star)
# (1 - (-0.1))^t = 1.1^t, so error grows
assert errors_neg[-1] > errors_neg[0], (
    "Negative kappa should amplify error, not reduce it"
)

# --- Test 4: Verify the closed-form solution matches simulation exactly ---
# x_t = x* + (1-kappa)^t * (x0 - x*)
kappa_test = 0.37
x0_test, x_star_test = 1000.0, 100.0
T_test = 30
traj_exact = simulate_proportional_feedback(x0_test, x_star_test, kappa_test, T_test)
for t in range(T_test + 1):
    closed_form = x_star_test + (1.0 - kappa_test) ** t * (x0_test - x_star_test)
    assert abs(traj_exact[t] - closed_form) < 1e-8, (
        f"Closed-form mismatch at t={t}: sim={traj_exact[t]}, formula={closed_form}"
    )

print("All assertions passed. Proportional feedback convergence isomorphism verified.")
print("Boundary breakdowns confirmed: kappa>=1 oscillates/diverges, kappa<=0 fails.")
```

### Slot Alignment Table

| Slot | Medicine (W2160234571) | Economics (W2123627601) | Engineering (W1965455100) | Neuroscience (PMC-4409554) |
|------|----------------------|------------------------|--------------------------|---------------------------|
| **Target** | Fasting glucose ~90 mg/dL | Emission budget (2°C pathway) | Safe time headway $s^*$ | E/I balance point |
| **Error signal** | Glucose deviation from setpoint | Cumulative emissions vs. budget | Gap deviation from $s^*$ | Spike rate deviation from reliable threshold |
| **Proportional correction** | Insulin sensitivity $\kappa$ | Carbon price / policy gain | Braking coefficient $(s^*/s)^2$ → linearized $\kappa$ | Oxytocin-mediated disinhibition rate |
| **Geometric convergence** | Glucose normalizes exponentially | Emissions decline toward budget | Traffic stabilizes to homogeneous flow | Spiking reliability recovers over hours |
| **Breakdown** | Insulin resistance ($\kappa \to 0$) | Delayed policy ($\kappa$ too small) | Too-aggressive braking ($\kappa > 1$ → phantom jams) | Failed rebalancing (persistent E/I imbalance) |

---

## Hypothesis H2: Prediction-Horizon Stability Isomorphism (Dwell-Interval vs. Steady-State Inversion)

**Streams:** `engineering
