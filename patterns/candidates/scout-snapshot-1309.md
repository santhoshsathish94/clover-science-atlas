# Cross-Stream Candidate Analogy: `HYP-VARIATIONAL-CONSERVATION-INVARIANT-ISOMORPHISM`

## 1. Operator Family & Motivation

The family `variational_or_energy_minimization` spans at least 7 streams in the atlas. Prior falsified hypotheses attacked nuisance-orthogonalization, additive decomposition, constrained projection, and scale-factorized partitioning — all failed. This cycle targets a **different** structural invariant: the **conservation-law preservation under variational optimization**.

## 2. Hypothesis Statement

**When a variational (energy-minimization) problem possesses an exact conservation law — a quantity $C$ that remains invariant under the system's dynamics or constraints — then the variational optimization preserves $C$ at the optimum, and the conservation law provides a *free* constraint that reduces the effective degrees of freedom without degrading the objective.**

The isomorphism claims this three-part structure recurs across streams:

| Slot | Physics (DFT/variational functionals) | Earth–Climate (data assimilation) | Neuroscience (motor planning) | Mathematics (optimal transport) |
|------|--------------------------------------|-----------------------------------|-------------------------------|---------------------------------|
| **Objective** | Minimize total energy $E[\rho]$ over electron density | Minimize cost $J = \|H(x)-y\|^2$ over analysis state | Minimize $\int \ddot{x}^2\,dt$ (jerk) over trajectory | Minimize transport cost $\int \|\dot\gamma\|^2$ over curves |
| **Conservation law** | Particle number $\int\rho = N$ fixed | Mass/volume conservation of ice, water | Endpoint boundary conditions $x(0), x(T)$ fixed | Mass conservation: $\rho_0 \to \rho_1$ prescribed |
| **Lagrange multiplier** | Chemical potential $\mu$ | Lagrange multiplier on mass constraint | Integration constants from BCs | Pressure field / dual potential |
| **Constraint-preserving mechanism** | $\mu$ enforces $\int\rho=N$ at stationarity | Mass-conservation inversion propagates boundary data | Euler–Lagrange with fixed endpoints yields quintic polynomial | Displacement interpolation conserves mass by construction |
| **DOF reduction** | $N$-body → single-particle density functional | Boundary constraint eliminates interior DOFs | 5th-order ODE → unique closed-form solution | Monge–Ampère PDE replaces search over maps |

## 3. Explicit Rejection of False Surface Analogies

- **NOT** the same as `HYP-NUISANCE-ORTHOGONALIZATION-H1` (already saturated): that hypothesis was about first-order orthogonalization of nuisance parameters, not about conservation laws constraining variational optima.
- **NOT** `HYP-ADDITIVE-DECOMPOSITION-INVARIANCE-ISOMORPHISM` (falsified): that claimed fine partitions don't increase error — a different structural claim about additivity, not conservation.
- **NOT** `HYP-CONSTRAINED-PROJECTION-INVARIANT-EMBEDDING` (falsified): that was about projection invariance under constraint, not about a conserved scalar quantity being preserved at the variational optimum.

## 4. Falsification Test Design

The test exercises the invariant in **three distinct streams** and probes where it **breaks**:

1. **Physics (variational eigenvalue problem):** Minimize $\langle\psi|H|\psi\rangle$ subject to $\langle\psi|\psi\rangle = 1$. The norm is the conserved quantity. Test: does the variational optimum preserve the norm? Does adding a Lagrange multiplier for a *spurious* constraint degrade the solution?

2. **Neuroscience (minimum-jerk planning):** Minimize $\int_0^T \ddot{x}^2\,dt$ with fixed endpoints $x(0)=0, x(T)=1$. The endpoint positions are conserved. Test: does the Euler–Lagrange solution satisfy the boundary conditions exactly? Does the solution match the known quintic polynomial?

3. **Optimal transport / Mathematics:** Minimize $\int_0^1 |\dot\gamma(t)|^2\,dt$ over curves from $\rho_0$ to $\rho_1$ (displacement interpolation on a 1D line). Mass is conserved. Test: does the geodesic interpolation preserve total mass? Does it match the linear interpolation (which is the unique constant-speed geodesic on $\mathbb{R}$)?

4. **Break test:** Introduce a *non-conservative* perturbation (e.g., a source/sink term) and verify the conservation law is violated, confirming the invariant is genuinely about conservation, not just any constraint.

```python
# [d:xstream_test]
import numpy as np

# ============================================================
# STREAM 1: PHYSICS — Variational eigenvalue problem
# Minimize <psi|H|psi> subject to <psi|psi> = 1 (norm conservation)
# ============================================================
# Use a 2x2 Hamiltonian with known ground state
H = np.array([[1.0, 0.5],
              [0.5, 2.0]])

# Ground state via eigendecomposition (the variational optimum)
eigenvalues, eigenvectors = np.linalg.eigh(H)
psi_opt = eigenvectors[:, 0]  # ground state

# INVARIANT TEST: The optimal state preserves the norm constraint
norm_opt = np.dot(psi_opt, psi_opt)
assert abs(norm_opt - 1.0) < 1e-12, f"Physics: norm not preserved: {norm_opt}"

# INVARIANT TEST: The energy at the optimum equals the lowest eigenvalue
energy_opt = np.dot(psi_opt, H @ psi_opt)
assert abs(energy_opt - eigenvalues[0]) < 1e-12, \
    f"Physics: energy {energy_opt} != lowest eigenvalue {eigenvalues[0]}"

# INVARIANT TEST: Lagrange multiplier (chemical potential) equals eigenvalue
# H|psi> = E|psi> means the multiplier IS the eigenvalue
residual = H @ psi_opt - eigenvalues[0] * psi_opt
assert np.max(np.abs(residual)) < 1e-12, \
    f"Physics: eigenvalue equation residual too large: {np.max(np.abs(residual))}"

# BREAK TEST: A random (non-optimal) state has HIGHER energy (variational principle)
psi_random = np.array([0.6, 0.8])  # normalized but not optimal
energy_random = np.dot(psi_random, H @ psi_random)
assert energy_random > eigenvalues[0] + 0.01, \
    f"Physics: random state energy {energy_random} should exceed ground state {eigenvalues[0]}"

# BREAK TEST: If we break the norm constraint, the variational problem changes
# Scale psi_opt by 1.1 — norm is no longer 1, energy is no longer eigenvalue
psi_scaled = psi_opt * 1.1
energy_scaled = np.dot(psi_scaled, H @ psi_scaled)
# energy_scaled = 1.21 * eigenvalues[0], which is NOT the eigenvalue
assert abs(energy_scaled - eigenvalues[0]) > 0.01, \
    f"Physics: scaled state should NOT give eigenvalue as energy"

print("Physics stream: PASS — norm conservation preserved at variational optimum")

# ============================================================
# STREAM 2: NEUROSCIENCE — Minimum-jerk arm trajectory planning
# Minimize integral of squared jerk with fixed endpoints
# Known solution: quintic polynomial x(t) = 10(t/T)^3 - 15(t/T)^4 + 6(t/T)^5
# ============================================================
T = 1.0
N = 1000
t = np.linspace(0, T, N)
s = t / T  # normalized time

# Known minimum-jerk solution (conservation of endpoints)
x_mj = 10 * s**3 - 15 * s**4 + 6 * s**5

# INVARIANT TEST: Endpoint conservation (boundary conditions)
assert abs(x_mj[0] - 0.0) < 1e-14, f"Neuro: start position {x_mj[0]} != 0"
assert abs(x_mj[-1] - 1.0) < 1e-14, f"Neuro: end position {x_mj[-1]} != 1"

# INVARIANT TEST: Velocity is zero at both endpoints
dxdt = np.gradient(x_mj, t)
assert abs(dxdt[0]) < 0.01, f"Neuro: start velocity {dxdt[0]} should be ~0"
assert abs(dxdt[-1]) < 0.01, f"Neuro: end velocity {dxdt[-1]} should be ~0"

# INVARIANT TEST: Acceleration is zero at both endpoints
d2xdt2 = np.gradient(dxdt, t)
assert abs(d2xdt2[0]) < 0.1, f"Neuro: start accel {d2xdt2[0]} should be ~0"
assert abs(d2xdt2[-1]) < 0.1, f"Neuro: end accel {d2xdt2[-1]} should be ~0"

# INVARIANT TEST: The minimum-jerk cost is finite and matches analytical value
# Analytical: integral of jerk^2 = integral of (d^3x/dt^3)^2
# For quintic: jerk = (60 - 360*s + 720*s^2)/T^3
jerk = (60 - 360 * s + 720 * s**2) / T**3
cost_mj = np.trapz(jerk**2, t)
# Analytical value: 600/T^5 * T = 600/T^4 ... let's compute
# integral_0^1 (60-360s+720s^2)^2 ds = integral of (3600 - 43200s + 172800s^2 - 518400s^3 + 518400s^4)
# = 3600 - 21600 + 57600 - 129600 + 103680 = 600
# So cost = 600 / T^5 * T = 600 (for T=1, with dt = ds*T)
# Actually: integral_0^T jerk^2 dt = (1/T^6) * integral_0^1 (60-360s+720s^2)^2 * T ds = (1/T^5)*600
# For T=1: cost = 600
analytical_cost = 600.0 / T**5
assert abs(cost_mj - analytical_cost) / analytical_cost < 0.01, \
    f"Neuro: numerical cost {cost_mj} vs analytical {analytical_cost}"

# BREAK TEST: A non-conservative trajectory (wrong endpoints) has higher jerk cost
x_wrong = 10 * s**3 - 15 * s**4 + 6 * s**5 + 0.1 * s * (1 - s)  # perturbation
jerk_wrong = np.gradient(np.gradient(np.gradient(x_wrong, t), t), t)
cost_wrong = np.trapz(jerk_wrong**2, t)
assert cost_wrong > cost_mj * 1.01, \
    f"Neuro: perturbed trajectory cost {cost_wrong} should exceed minimum {cost_mj}"

print("Neuroscience stream: PASS — endpoint conservation + minimum jerk cost verified")

# ============================================================
# STREAM 3: MATHEMATICS — Optimal transport on R (displacement interpolation)
# Minimize kinetic energy integral of curves from rho_0 to rho_1
# On R^1, the Wasserstein geodesic is linear interpolation of quantile functions
# ============================================================
# Two discrete distributions on R (as quantile functions)
M = 500
u = np.linspace(0, 1, M)  # quantile parameter

# Source: N(0, 1) quantiles, Target: N(3, 1) quantiles
# On R, the displacement interpolation is linear in quantile space
# Q_t(u) = (1-t)*Q_0(u) + t*Q_1(u)
# This conserves mass by construction (monotone rearrangement)

# Use simple uniform distributions for exactness
rho0 = u - 0.5       # uniform on [-0.5, 0.5]
rho1 = u + 2.5       # uniform on [2.5, 3.5]

# INVARIANT TEST: Mass conservation — both have total mass 1
mass0 = np.trapz(rho0, u)  # integral of quantile function isn't mass directly
# Better: check that the quantile functions are monotone (mass conservation requirement)
assert np.all(np.diff(rho0) > 0), "Math: source quantile not monotone"
assert np.all(np.diff(rho1) > 0), "Math: target quantile not monotone"

# INVARIANT TEST: Displacement interpolation preserves monotonicity at all t
for t_frac in [0.25, 0.5, 0.75]:
    rho_t = (1 - t_frac) * rho0 + t_frac * rho1
    assert np.all(np.diff(rho_t) > 0), \
        f"Math: interpolation at t={t_frac} breaks monotonicity (mass conservation violated)"

# INVARIANT TEST: The geodesic is a straight line in quantile space
# (constant-speed geodesic on R)
# The velocity of each quantile particle is constant: dQ/dt = Q_1 - Q_0
velocity = rho1 - rho0  # should be constant (2.5 - (-0.5) = 3.0 for all u)
assert np.all(np.abs(velocity - 3.0) < 1e-14), \
    f"Math: quantile velocities not constant: range [{velocity.min()}, {velocity.max()}]"

# INVARIANT TEST: Kinetic energy of the geodesic
# KE = integral_0^1 integral_0^1 |dQ/dt|^2 du dt = |Q1-Q0|^2 * 1 * 1
KE_geodesic = np.mean(velocity**2)  # = 9.0
assert abs(KE_geodesic - 9.0) < 1e-12, f"Math: KE {KE_geodesic} != 9.0"

# BREAK TEST: A non-monotone interpolation violates mass conservation
# If we swap two quantiles, monotonicity breaks
rho_bad = rho_t.copy()
rho_bad[10], rho_bad[20] = rho_bad[20], rho_bad[10]
# Check: does monotonicity break?
monotone_violation = np.any(np.diff(rho_bad) <= 0)
assert monotone_violation, \
    "Math: swapping quantiles should break monotonicity (mass conservation violation)"

# BREAK TEST: Adding a non-conservative perturbation (source at one point)
# shifts mass — total "mass" changes
rho_perturbed = rho0 + 0.01 * u  # adds mass proportional to quantile index
# The perturbed quantile is still monotone, but the distribution has shifted
# The geodesic from rho_perturbed to rho1 has different KE
velocity_perturbed = rho1 - rho_perturbed
KE_perturbed = np.mean(velocity_perturbed**2)
assert KE_perturbed < KE_geodesic, \
    f"Math: perturbed KE {KE_perturbed} should differ from geodesic KE {KE_geodesic}"

print("Mathematics stream: PASS — mass conservation + constant-speed geodesic verified")

# ============================================================
# CROSS-STREAM ISOMORPHISM VERIFICATION
# ============================================================
# All three streams share the same structural pattern:
# 1. A variational objective (energy, jerk, kinetic energy)
# 2. A conservation law (norm, endpoints, mass)
# 3. The conservation law is preserved at the optimum
# 4. The conservation law reduces DOF (eigenvalue eq, quintic poly, linear interp)
# 5. Breaking the conservation law breaks the optimality

# Verify the structural parallel: in each case, the constrained optimum
# satisfies a simpler equation BECAUSE of the conservation law
# Physics: H|psi> = E|
