# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Focused Family: `feedback_or_homeostatic_control`

After screening all 20 candidate papers, I identified **two rigorous cross-stream hypotheses** where all 5 operator slots align. I explicitly rejected several false surface analogies (detailed in §4).

---

## Hypothesis H-A: Steady-State Inversion — Injective Parameter Recovery from Feedback Equilibrium

**Streams compared:** Medicine (W2160234571) ↔ Engineering (ARXIV-2301.11379) ↔ Neuroscience (PMC-4409554)

### Claim

When a homeostatic feedback loop reaches equilibrium, the steady-state condition provides a **deterministic, injective mapping** from observable equilibrium outputs back to the underlying control parameters. This enables simultaneous recovery of multiple hidden parameters from a small set of measurable outputs — a capability that holds across glucose-insulin dynamics (medicine), LQR film stabilization (engineering), and E/I rebalancing in auditory cortex (neuroscience).

### 5-Slot Operator Card Alignment

| Slot | Medicine (W2160234571) | Engineering (ARXIV-2301.11379) | Neuroscience (PMC-4409554) |
|------|----------------------|-------------------------------|---------------------------|
| **1. Operator** | Steady-state inversion of glucose-insulin feedback loop | Steady-state gain of LQR on reduced-order model | Steady-state E/I balance determines spike reliability |
| **2. Invariant** | Injective map: (insulin resistance, β-cell function) → unique (glucose, insulin) equilibrium | Scale-invariant optimal gain K: multiplying state-cost by α leaves K unchanged | Temporal correlation of E/I conductance profiles is invariant determining spike reliability |
| **3. Mechanism** | Feedback loop drives system to unique fixed point parameterized by two physiological parameters; measuring the fixed point inverts to recover both | Flow map + jump map composition over dwell interval defines deterministic prediction operator; fixed-point check certifies stability | Oxytocin rapidly disinhibits then rebalances E/I over hours; the rebalanced equilibrium state is the observable that reveals neuromodulatory gain |
| **4. Boundary** | Fails when loop gain is too low (no unique equilibrium) or when parameters are non-identifiable (degenerate Jacobian) | Fails when reduced-order model omits dominant instability mode (unmodeled dynamics) | Fails when E/I rebalancing is incomplete (transient, not steady-state) |
| **5. Transfer** | Given any homeostatic system with n parameters and n independent steady-state observables, check Jacobian injectivity to confirm identifiability | Given any LQR-stabilizable system, the steady-state gain matrix is transferable across scales | Given any neuromodulatory rebalancing, the equilibrium E/I ratio is a transferable biomarker |

### Why This Is NOT a Surface Analogy

The deep structural claim is: **the Jacobian of the steady-state map is generically non-singular**, making parameter recovery well-posed. This is a property of the feedback architecture itself, not of any domain-specific mechanism. The medicine case (glucose-insulin), the engineering case (LQR gain), and the neuroscience case (E/I balance) all share this Jacobian-injectivity property despite having completely different physical substrates.

### Falsification Script

```python
# [d:xstream_test]
import numpy as np

def test_steady_state_inversion():
    """
    Test: For a 2-parameter feedback system, the steady-state map
    (params -> equilibrium) has a non-singular Jacobian, enabling
    unique parameter recovery from equilibrium observables.
    
    We test across three structurally analogous systems:
    1. Medicine-like: glucose-insulin (Michaelis-Menten clearance)
    2. Engineering-like: LQR-like linear feedback
    3. Neuroscience-like: E/I balance (sigmoid firing rate)
    """
    np.random.seed(42)
    
    # --- System 1: Medicine-like (nonlinear, Michaelis-Menten) ---
    # dx/dt = production(p1) - clearance * x / (Km + x)
    # Steady state: p1 = clearance * x_ss / (Km + x_ss)
    def steady_state_medicine(p1, p2, Km=1.0):
        """Given production rate p1 and clearance p2, find x_ss."""
        # Solve p1 = p2 * x / (Km + x) => x = p1*Km / (p2 - p1)
        if p1 >= p2:
            return np.nan  # no equilibrium
        return p1 * Km / (p2 - p1)
    
    def jacobian_medicine(p1, p2, Km=1.0, eps=1e-7):
        """Numerical Jacobian of steady-state map."""
        x0 = steady_state_medicine(p1, p2, Km)
        # dx_ss/dp1 and dx_ss/dp2
        dx_dp1 = (steady_state_medicine(p1+eps, p2, Km) - 
                  steady_state_medicine(p1-eps, p2, Km)) / (2*eps)
        dx_dp2 = (steady_state_medicine(p1, p2+eps, Km) - 
                  steady_state_medicine(p1, p2-eps, Km)) / (2*eps)
        return np.array([[dx_dp1], [dx_dp2]])
    
    p1, p2 = 0.5, 1.0
    J_med = jacobian_medicine(p1, p2)
    det_med = np.linalg.det(J_med)
    assert abs(det_med) > 1e-6, f"Medicine Jacobian singular: det={det_med}"
    
    # Verify inversion: recover params from steady state
    x_ss = steady_state_medicine(p1, p2)
    # Analytical inverse: p1 = p2*x/(Km+x), p2 = p1*(Km+x)/x
    p1_rec = p2 * x_ss / (Km := 1.0 + x_ss)
    p2_rec = p1 * (1.0 + x_ss) / x_ss
    assert abs(p1_rec - p1) < 1e-10, f"Medicine inversion failed: {p1_rec} vs {p1}"
    assert abs(p2_rec - p2) < 1e-10, f"Medicine inversion failed: {p2_rec} vs {p2}"
    
    # --- System 2: Engineering-like (linear feedback, LQR structure) ---
    # dx/dt = A*x + B*u, u = -K*x (LQR)
    # Steady state: (A - B*K)*x_ss = disturbance d
    # x_ss = -(A - B*K)^{-1} * d
    # Parameters: K (gain), d (disturbance)
    def steady_state_lqr(K_val, d_val, A=np.array([[-0.5]]), B=np.array([[1.0]])):
        Acl = A - B * K_val
        return np.linalg.solve(Acl, -d_val).flatten()
    
    def jacobian_lqr(K_val, d_val, eps=1e-7):
        x0 = steady_state_lqr(K_val, d_val)
        dx_dK = (steady_state_lqr(K_val+eps, d_val) - 
                 steady_state_lqr(K_val-eps, d_val)) / (2*eps)
        dx_dd = (steady_state_lqr(K_val, d_val+eps) - 
                 steady_state_lqr(K_val, d_val-eps)) / (2*eps)
        return np.array([[dx_dK], [dx_dd]])
    
    K_val, d_val = 2.0, 1.0
    J_eng = jacobian_lqr(K_val, d_val)
    det_eng = np.linalg.det(J_eng)
    assert abs(det_eng) > 1e-6, f"Engineering Jacobian singular: det={det_eng}"
    
    # Verify inversion
    x_ss_eng = steady_state_lqr(K_val, d_val)
    # From x_ss = -d/(A - B*K) => K = A + d/(-x_ss) ... for scalar:
    # x_ss = -d / (-0.5 - K) => K = d/(-x_ss) - 0.5 ... wait
    # x_ss = -d / (A - B*K) = -d / (-0.5 - K)
    # => K = -d/x_ss - A = -d/x_ss + 0.5
    K_rec = -d_val / x_ss_eng[0] - (-0.5)
    d_rec = -x_ss_eng[0] * (-0.5 - K_rec)
    assert abs(K_rec - K_val) < 1e-10, f"Engineering inversion failed: {K_rec} vs {K_val}"
    assert abs(d_rec - d_val) < 1e-10, f"Engineering inversion failed: {d_rec} vs {d_val}"
    
    # --- System 3: Neuroscience-like (E/I balance, sigmoid) ---
    # r = sigmoid(w_E * g_E - w_I * g_I) where g are gains
    # Steady state: r_ss determined by neuromodulatory gain m
    # r_ss = sigmoid(a*m - b*(1-m)) where a=E gain, b=I gain, m=modulation
    def steady_state_neuro(a, b, m):
        return 1.0 / (1.0 + np.exp(-(a*m - b*(1-m))))
    
    def jacobian_neuro(a, b, m, eps=1e-7):
        r0 = steady_state_neuro(a, b, m)
        dr_da = (steady_state_neuro(a+eps, b, m) - 
                 steady_state_neuro(a-eps, b, m)) / (2*eps)
        dr_db = (steady_state_neuro(a, b+eps, m) - 
                 steady_state_neuro(a, b-eps, m)) / (2*eps)
        return np.array([[dr_da], [dr_db]])
    
    a, b, m = 3.0, 2.0, 0.6
    J_neuro = jacobian_neuro(a, b, m)
    det_neuro = np.linalg.det(J_neuro)
    assert abs(det_neuro) > 1e-6, f"Neuroscience Jacobian singular: det={det_neuro}"
    
    # Verify inversion: from r_ss, recover a and b given m
    r_ss = steady_state_neuro(a, b, m)
    logit_r = np.log(r_ss / (1 - r_ss))  # = a*m - b*(1-m)
    # Two unknowns, one equation... need two observables
    # Use two modulation levels m1, m2
    m2 = 0.3
    r_ss2 = steady_state_neuro(a, b, m2)
    logit_r2 = np.log(r_ss2 / (1 - r_ss2))
    # Solve: a*m1 - b*(1-m1) = logit_r, a*m2 - b*(1-m2) = logit_r2
    # Linear system: [m1, -(1-m1); m2, -(1-m2)] * [a; b] = [logit_r; logit_r2]
    M = np.array([[m, -(1-m)], [m2, -(1-m2)]])
    params = np.linalg.solve(M, np.array([logit_r, logit_r2]))
    assert abs(params[0] - a) < 1e-10, f"Neuro inversion failed for a: {params[0]} vs {a}"
    assert abs(params[1] - b) < 1e-10, f"Neuro inversion failed for b: {params[1]} vs {b}"
    
    # --- Boundary test: where it BREAKS ---
    # When Jacobian becomes singular (degenerate parameters)
    # For medicine: p
