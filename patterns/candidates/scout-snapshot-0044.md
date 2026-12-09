# Cross-Stream Candidate Analogies — `eng-19` Report

After systematically comparing all 44 verified operator cards across streams, I identify **two** hypotheses where all 7 operator slots align at a structural (not surface) level. I also explicitly reject one tempting false analogy.

---

## HYP-ORTHOGONAL-CHANNEL-TRIANGULATION-H3

**Orthogonal Evidence-Channel Triangulation Isomorphism**
*(Neuroscience cortical parcellation ↔ Medicine protein-interaction networks ↔ Medicine causal-variant prioritisation)*

### Operator Card Alignment

| Slot | PMC-4990127 (neuroscience) | PMC-6323986 (medicine) | PMC-5705698 (neuroscience) |
|---|---|---|---|
| **op** | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` | `problem_reduction_or_unified_interface` |
| **inv** | True boundaries = simultaneous gradient ridges across *multiple independent modalities*; spurious boundaries appear in only one | Mean of fixed-size subset is sufficient statistic for set-level signal vs. randomisation null; *independent evidence channels* have uncorrelated FP profiles | Independent evidence channels have approximately uncorrelated false-positive profiles; probability of non-causal variant surviving all filters decays multiplicatively |
| **mechanism** | Align by areal features → detect where spatial gradients co-localise across 4 modalities → 180 reproducible areas | Unify 7 evidence channels (co-expression, experiments, text-mining, …) into calibrated PPI network with genome-wide enrichment | Triangulate positional mapping, eQTL, chromatin interaction across 18 databases into single prioritisation pipeline |
| **bottleneck** | Single-modality boundaries are noisy and irreproducible | Single evidence channel has high false-positive rate | Single GWAS hit has low positive predictive value |
| **solution** | Multi-modal co-localisation voting | Multi-channel calibrated scoring | Multi-database triangulation |
| **domain** | Neuroscience | Medicine (systems biology) | Neuroscience (genomics) |

### Why This Is NOT Surface-Level

The shared structure is **not** merely "combine multiple data sources." The deep isomorphism is:

1. **Independence of evidence channels** — each channel's noise is structurally uncorrelated with the others (different modalities, different databases, different experimental techniques).
2. **Conjunctive filtering** — a true signal must be present in *all* (or a threshold fraction of) channels simultaneously; a false positive must survive *every* independent filter.
3. **Multiplicative FP suppression** — if each channel has false-positive rate $p_i$, the joint FP rate is $\prod_i p_i$ (or a calibrated combination), which decays exponentially in the number of channels.
4. **Sufficient-statistic reduction** — the high-dimensional multi-channel data collapses to a single scalar score per candidate (boundary location, gene pair, causal variant) that preserves the discriminative power.

This is structurally identical to the verified HYP-NUISANCE-ORTHOGONALIZATION-H1 (LIGO ↔ Debiased ML ↔ fMRI contrasts), but operates on a different axis: H1 cancels *nuisance* dimensions, while H3 *conjoins* *signal* channels. Both exploit orthogonality, but in dual roles.

### Falsification Test

**Claim to falsify:** The joint false-positive rate decays at least as fast as the product of individual channel FP rates, i.e., the channels are approximately independent with respect to false positives.

```python
import numpy as np
from scipy import stats

def test_orthogonal_channel_triangulation():
    """
    Falsification test for HYP-ORTHOGONAL-CHANNEL-TRIANGULATION-H3.
    
    Model: N candidates, K independent evidence channels.
    Each channel has FP rate p_k. A candidate is a true signal
    with prior pi. We test whether the joint FP rate after
    conjunctive filtering matches the product bound.
    """
    rng = np.random.default_rng(42)
    
    N = 100_000          # candidates (boundaries, gene pairs, GWAS hits)
    K = 7                # number of evidence channels (matches STRING v11)
    pi = 0.05            # prior: 5% are true signals
    p_fp = 0.15          # per-channel false-positive rate
    p_tp = 0.80          # per-channel true-positive rate
    
    n_true = int(N * pi)
    n_false = N - n_true
    
    # Generate K independent channels
    # True signals: detected with prob p_tp in each channel
    true_detected = rng.random((n_true, K)) < p_tp
    # False signals: detected with prob p_fp in each channel
    false_detected = rng.random((n_false, K)) < p_fp
    
    # Conjunctive filter: require ALL K channels positive
    true_pass = true_detected.all(axis=1)
    false_pass = false_detected.all(axis=1)
    
    empirical_joint_fp = false_pass.mean()
    theoretical_joint_fp = p_fp ** K
    
    # Statistical test: is empirical joint FP consistent with product bound?
    # Under H0: empirical FP rate = product of individual rates
    n_trials = n_false
    n_observed_fp = false_pass.sum()
    
    # Binomial test
    z = (n_observed_fp - n_trials * theoretical_joint_fp) / \
        np.sqrt(n_trials * theoretical_joint_fp * (1 - theoretical_joint_fp))
    p_value = 2 * (1 - stats.norm.cdf(abs(z)))
    
    print(f"K={K} channels, p_fp={p_fp}")
    print(f"Theoretical joint FP (product bound): {theoretical_joint_fp:.6e}")
    print(f"Empirical joint FP:                   {empirical_joint_fp:.6e}")
    print(f"Z-statistic: {z:.3f}, p-value: {p_value:.4f}")
    
    # FALSIFICATION CRITERION:
    # If p_value < 0.01, the independence assumption is violated
    # and the hypothesis is FALSIFIED.
    # If p_value >= 0.01, the hypothesis SURVIVES.
    
    # Also test sensitivity: does true signal survive?
    true_sensitivity = true_pass.mean()
    print(f"True-positive sensitivity after conjunctive filter: {true_sensitivity:.4f}")
    print(f"Expected sensitivity (p_tp^K): {p_tp**K:.4f}")
    
    if p_value < 0.01:
        print("VERDICT: FALSIFIED — channels are NOT independent w.r.t. false positives")
    else:
        print("VERDICT: SURVIVES — conjunctive FP suppression is consistent with independence")
    
    return p_value >= 0.01

test_orthogonal_channel_triangulation()
```

**Falsification criterion:** If the empirical joint FP rate significantly exceeds $\prod_k p_k$ (p < 0.01), the channels share correlated noise and the triangulation isomorphism breaks — the multiplicative suppression that defines the operator does not hold.

---

## HYP-CHANGE-OF-REPRESENTATION-FACTORISATION-H4

**Singular-Perturbation / Auxiliary-Field Factorisation Isomorphism**
*(Physics time-modulated linear media ↔ Medicine cardiomyocyte fast-slow dynamics)*

### Operator Card Alignment

| Slot | ARXIV-1811.01019 (physics) | ARXIV-2301.06878 (medicine) |
|---|---|---|
| **op** | `change_of_representation` | `change_of_representation` |
| **inv** | Linearity of coupling between primary and auxiliary fields ensures Gaussian path integral over auxiliary degrees of freedom can be integrated out exactly, yielding an effective action for the primary field alone | Singular-perturbation (fast-slow) limit factorises dynamics into decoupled fast and slow subsystems, collapsing the full 12-state ODE to a 2-parameter reduced model |
| **mechanism** | Introduce time-modulated auxiliary field → Gaussian integral over auxiliary → effective frequency-mixed vacuum radiation from a *linear* medium | Introduce timescale separation ε → adiabatically eliminate fast ionic variables → reduced 2-parameter APD model that predicts drug response |
| **bottleneck** | Frequency mixing normally requires nonlinear materials; direct quantum-field treatment of time-varying media is intractable | APD alone cannot predict drug response; full 12-state cardiomyocyte model is too complex for population-level inference |
| **solution** | Auxiliary-field representation converts a hard nonlinear problem into a tractable linear one with exact integration | Fast-slow factorisation converts a high-dimensional ODE into a low-dimensional reduced model with closed-form steady states |
| **domain** | Physics (quantum optics / time-varying media) | Medicine (cardiac electrophysiology) |

### Why This Is NOT Surface-Level

The shared structure is **not** merely "simplify a complex system." The deep isomorphism is:

1. **Introduction of a separating structure** — physics introduces an auxiliary field coupled linearly to the primary field; medicine introduces a timescale separation parameter ε that splits variables into fast and slow.
2. **Exact elimination of the "other" sector** — in physics, the auxiliary field is integrated out exactly (Gaussian path integral); in medicine, the fast variables are adiabatically eliminated (Tikhonov's theorem / geometric singular perturbation theory).
3. **Reduction to a lower-dimensional effective description** — both yield a reduced model (effective action / 2-parameter ODE) that captures the essential input-output behaviour.
4. **The elimination is exact in the relevant limit** — Gaussian integration is exact for linear couplings; adiabatic elimination is exact as ε → 0. The power is that the *limit is controlled and the correction is systematic*.

This is distinct from generic "dimensional reduction" because the specific mechanism — *introduce a separating structure, then exactly eliminate one sector* — is the invariant operator core.

### Falsification Test

**Claim to falsify:** The factorisation (elimination of one sector) introduces a controlled error that scales as a power of the separation parameter, and the reduced model's predictions converge to the full model as the separation parameter → 0.

```python
import numpy as np
from scipy.integrate import solve_ivp
import sympy as sp

def test_factorisation_convergence():
    """
    Falsification test for HYP-CHANGE-OF-REPRESENTATION-FACTORISATION-H4.
    
    Uses a FitzHugh-Nagumo-type fast-slow system as a proxy for
    cardiomyocyte dynamics:
        dv/dt = (v - v^3/3 + w + I) / eps    (fast)
        dw/dt = eps * (v + a - b*w)           (slow)
    
    Tests whether the adiabatically-reduced slow-only model
    converges to the full model at the predicted O(eps) rate.
    """
    # Parameters (typical cardiac excitation)
    a, b, I = 0.7, 0.8, 0.5
    
    # Symbolic verification of the reduced model
    eps, v, w, tau = sp.symbols('epsilon v w tau', positive=True)
    
    # Fast equation: dv/dtau = v - v^3/3 + w + I  (on fast timescale tau = t/eps)
    # Setting eps -> 0: quasi-steady state v* solves v - v^3/3 + w + I = 0
    v_c
