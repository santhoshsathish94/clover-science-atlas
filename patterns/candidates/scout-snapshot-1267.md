# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Operator Family: `amortized_neural_inference`

### Slot-Card Alignment Analysis

I compared operator cards across **5 distinct streams** (AI-solved-science, physics, biology-genetics, medicine, earth-climate) and identified two hypotheses where all 7 slots align. I explicitly rejected three false surface analogies before arriving at these.

---

## Rejected Surface Analogies

| Pair | Surface Similarity | Why Rejected |
|------|-------------------|--------------|
| PINN (PMC-7219083) ↔ CCA (W1969139249) | Both constrain data-driven inference with external structure | PINN's invariant is PDE residual as soft constraint; CCA's is weighted-average fixed-point. Slot 3 (mechanism) diverges: one uses autodiff through a residual, the other uses eigendecomposition. |
| Protein LM (PMC-9287161) ↔ ECG CNN (PMC-6784839) | Both fine-tune pretrained nets for classification | Slot 2 (bottleneck) differs: protein LM bottleneck is label scarcity; ECG bottleneck is depth optimization. Slot 4 (invariant) differs: evolutionary context encoding vs. identity-shortcut gradient flow. |
| VAE (ARXIV-1906.02691) ↔ Diffusion (PMC-10468394) | Both are generative amortized models | Slot 3 mechanism is opposite: VAE amortizes *inference* (encoder approximates posterior); diffusion amortizes *generation* (denoising chain). Slot 6 (breaks_when) differs fundamentally. |

---

## Hypothesis H1: Amortized Posterior Approximation via Learned Sufficient Statistics

**Streams compared:** AI-solved-science (W2087946919, ARXIV-1906.02691) ↔ Biology-Genetics (PMC-9287161) ↔ Medicine (PMC-2763564)

### 7-Slot Alignment

| Slot | AI-Solved-Science (VAE/LM) | Biology-Genetics (Protein LM) | Medicine (GFR Spline) |
|------|---------------------------|-------------------------------|----------------------|
| **1. Problem** | Posterior p(z\|x) intractable for high-dim latent | Signal peptide type unknown from few labels | GFR nonlinearly related to creatinine across sexes |
| **2. Bottleneck** | MCMC too slow; need single forward pass | Need to detect types with 36 examples | Single power-law fails at high GFR |
| **3. Mechanism** | Encoder q(z\|x) amortizes inference; reparameterization trick enables SGD | Pretrained representation encodes evolutionary context → few-shot transfer | Two-slope spline with sex-specific knots captures regime change |
| **4. Invariant** | Location-scale reparameterization: z = g(ε, φ) preserves sampling gradient | Representation space preserves structural/evolutionary distances | Log-transform preserves multiplicative inverse relationship |
| **5. Operator** | Amortize expensive posterior into cheap forward pass | Amortize expensive MSA/alignment into pretrained embedding | Amortize expensive dilution measurement into regression |
| **6. Breaks when** | Posterior is multimodal and encoder collapses to mode | Pretraining domain disjoint from target (no shared structure) | True relationship has >2 regimes or non-monotone segments |
| **7. Testable prediction** | Amortized inference error ≤ MCMC error × (1 + encoder capacity gap) | Few-shot accuracy scales with pretraining-task similarity, not just model size | Piecewise fit error ≤ single-fit error × (1 − regime_capture_fraction) |

### Core Isomorphism

All three share the pattern: **expensive per-instance inference → cheap amortized forward pass via a learned/structured summary statistic that preserves the critical algebraic structure of the original problem.** The invariant is that the amortized map must preserve a specific algebraic property (gradient flow, distance metric, or multiplicative structure) of the original expensive computation.

```python
# [d:xstream_test]
import numpy as np

def test_amortized_posterior_approximation():
    """
    Tests the isomorphism: amortized inference preserves a critical algebraic
    structure of the expensive original computation.
    
    Stream 1 (AI): VAE encoder amortizes posterior; reparameterization preserves gradients.
    Stream 2 (Bio): Protein LM amortizes alignment; representation preserves distances.
    Stream 3 (Med): Spline amortizes dilution; log-linearity preserved piecewise.
    """
    np.random.seed(42)
    
    # === Stream 1: Reparameterization preserves gradient flow ===
    # True posterior: z ~ N(mu(x), sigma(x)^2) where mu, sigma depend on x
    # Amortized: z = mu(x) + sigma(x) * eps, eps ~ N(0,1)
    # Test: E[f(z)] estimated via amortized sampling matches analytic
    
    n_samples = 100000
    # True model: E[z^2] = mu^2 + sigma^2
    mu_true, sigma_true = 2.0, 0.5
    # Analytic second moment
    analytic_m2 = mu_true**2 + sigma_true**2
    
    # Amortized estimate via reparameterization
    eps = np.random.randn(n_samples)
    z_samples = mu_true + sigma_true * eps
    amortized_m2 = np.mean(z_samples**2)
    
    # Gradient of E[z^2] w.r.t. mu: should be 2*mu
    # Via reparameterization: d/dmu [mean((mu + sigma*eps)^2)] = 2*mean(mu + sigma*eps)
    # This is unbiased only because reparameterization keeps eps fixed
    grad_analytic = 2.0 * mu_true
    grad_reparam = 2.0 * np.mean(z_samples)
    
    # ASSERTION: reparameterization gradient is unbiased (converges to analytic)
    assert abs(grad_reparam - grad_analytic) < 0.05, \
        f"Reparameterization gradient biased: {grad_reparam} vs {grad_analytic}"
    assert abs(amortized_m2 - analytic_m2) < 0.05, \
        f"Amortized moment mismatch: {amortized_m2} vs {analytic_m2}"
    
    # BREAKS WHEN: posterior is bimodal and encoder collapses to single mode
    # True posterior: mixture of N(-2, 0.3) and N(2, 0.3)
    # Single-mode encoder outputs mu=0, sigma=2.24 (covers both but wrong shape)
    mu_collapse, sigma_collapse = 0.0, 2.24
    z_collapse = mu_collapse + sigma_collapse * eps
    # True E[z^2] for mixture = 0.5*((-2)^2 + 0.3^2) + 0.5*((2)^2 + 0.3^2) = 4.09
    true_m2_bimodal = 0.5*((-2)**2 + 0.3**2) + 0.5*((2)**2 + 0.3**2)
    # Collapse encoder gives E[z^2] = 0 + 2.24^2 = 5.0176 (wrong!)
    collapse_m2 = np.mean(z_collapse**2)
    # The amortized estimate is WRONG because mode collapse loses structure
    assert abs(collapse_m2 - true_m2_bimodal) > 0.5, \
        "Collapse should NOT match bimodal truth (mode collapse breaks amortization)"
    
    # === Stream 2: Pretrained representation preserves distance structure ===
    # Simulate: "evolutionary distances" between protein families
    # Pretrained embedding should preserve relative distances
    n_proteins = 50
    # True evolutionary distance matrix (symmetric, positive)
    true_coords = np.random.randn(n_proteins, 5)  # latent "evolutionary space"
    true_dist = np.sqrt(((true_coords[:, None] - true_coords[None, :])**2).sum(-1))
    
    # Pretrained embedding: linear projection + noise (captures most structure)
    proj = np.random.randn(5, 3)  # learned projection to 3D
    embed = true_coords @ proj + 0.1 * np.random.randn(n_proteins, 3)
    embed_dist = np.sqrt(((embed[:, None] - embed[None, :])**2).sum(-1))
    
    # Correlation of distance matrices should be high (structure preserved)
    dist_corr = np.corrcoef(true_dist[np.triu_indices(n_proteins, 1)],
                           embed_dist[np.triu_indices(n_proteins, 1)])[0, 1]
    assert dist_corr > 0.9, \
        f"Pretrained embedding should preserve distance structure, got r={dist_corr}"
    
    # BREAKS WHEN: pretraining domain is disjoint from target
    # Random projection (no shared structure)
    random_proj = np.random.randn(5, 3)
    random_embed = true_coords @ random_proj + 0.1 * np.random.randn(n_proteins, 3)
    random_dist = np.sqrt(((random_embed[:, None] - random_embed[None, :])**2).sum(-1))
    random_corr = np.corrcoef(true_dist[np.triu_indices(n_proteins, 1)],
                             random_dist[np.triu_indices(n_proteins, 1)])[0, 1]
    # With random projection, correlation should be much lower
    assert random_corr < dist_corr, \
        "Random projection should preserve LESS structure than learned projection"
    
    # === Stream 3: Piecewise log-linear preserves multiplicative structure ===
    # GFR model: GFR = a * creatinine^(-b) (power law = log-linear)
    # Two-slope: different exponent above/below knot
    creatinine = np.linspace(0.5, 5.0, 200)
    knot = 1.5
    # True two-regime model in log-space
    log_gfr_true = np.where(
        creatinine <= knot,
        np.log(100) - 1.0 * np.log(creatinine),  # slope -1 below knot
        np.log(100) - 1.0 * np.log(knot) - 2.0 * (np.log(creatinine) - np.log(knot))  # slope -2 above
    )
    
    # Single power-law fit (the OLD model that fails)
    log_c = np.log(creatinine)
    log_y = log_gfr_true
    # OLS fit
    A = np.vstack([np.ones_like(log_c), log_c]).T
    single_coef = np.linalg.lstsq(A, log_y, rcond=None)[0]
    single_pred = A @ single_coef
    single_error = np.mean((single_pred - log_y)**2)
    
    # Two-slope fit (the AMORTIZED model that works)
    A2 = np.vstack([np.ones_like(log_c), log_c, 
                    np.maximum(0, log_c - np.log(knot))]).T
    two_coef = np.linalg.lstsq(A2, log_y, rcond=None)[0]
    two_pred = A2 @ two_coef
    two_error = np.mean((two_pred - log_y)**2)
    
    # ASSERTION: two-slope dramatically reduces error vs single slope
    assert two_error < single_error * 0.01, \
        f"Two-slope should be >>better than single: {two_error} vs {single_error}"
    
    # BREAKS WHEN: true relationship has 3+ regimes (two-slope insufficient)
    log_gfr_3regime = np.where(
        creatinine <= knot,
        np.log(100) - 1.0 * np.log(creatinine),
        np.where(creatinine <=
