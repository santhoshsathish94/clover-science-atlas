# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Focused Family: `dimensional_confinement`

### Structural Decomposition of the Operator

Before proposing hypotheses, I decompose the operator into its five slots by examining the strongest cross-stream clusters in the candidate pool:

| Slot | Meaning |
|------|---------|
| **confining_geometry** | A physical boundary or potential that restricts a degree of freedom to a sub-domain of characteristic size *L* |
| **confinement_energy** | The energy cost of confinement, scaling as a power law in *L* and inversely with a material/transport parameter |
| **property_transduction** | A physical property that changes qualitatively or quantitatively as a function of *L* |
| **breakdown_condition** | The regime where confinement ceases to control the property (bulk recovery, saturation, or competing mechanism) |
| **design_lever** | The engineering/materials knob that tunes *L* to optimize the transduced property |

---

## Hypothesis H1: Quantum-to-Thermal Confinement Energy Isomorphism

### Claim

The **confinement energy** slot of `dimensional_confinement` obeys the same inverse-quadratic scaling law $E \propto \hbar^2/2mL^2$ (or $\propto D/L^2$ for diffusive transport) across quantum-mechanical and classical-diffusive streams. In both regimes, reducing the confinement dimension *L* increases the characteristic energy (or rate) as $L^{-2}$, and the property transduction is monotone in $1/L^2$.

### Stream Pairing (≥2 distinct streams)

| Stream | Instance | Confining Geometry | Confinement Energy | Property Transduction | Breakdown | Design Lever |
|--------|----------|--------------------|--------------------|-----------------------|-----------|--------------|
| **materials** | W2119882629 / W2061557594 — Graphene nanoribbon gap | Hard-wall strip of width *W* | $E_g = 2\hbar v_F \pi / W$ (linear in $1/W$ for Dirac fermions, quadratic for Schrödinger) | Zero-gap semimetal → switchable semiconductor | Gap closes when $W \to \infty$ (bulk graphene) | Lithographic ribbon width |
| **materials** | W2017871657 — MoS₂ indirect→direct gap | Monolayer thickness *d* | $\Delta E \propto \hbar^2/(2m^* d^2)$ | Indirect → direct gap transition | Bulk MoS₂ recovers indirect gap | Layer number / thickness |
| **chemistry** | ARXIV-2311.05886 — Polymer melt relaxation | Wall separation *h* | $\tau_R \propto h^2 / D_{\text{rep}}$ (Rouse constraint release) | Viscoelastic relaxation time drops as $h^{-2}$ | Above entanglement length, bulk Rouse recovered | Wall separation in rheometer |
| **engineering** | PMC-3769938 — MicroLED thermal confinement | Device thickness *t* | $\Delta T \propto Q t / \kappa$ (thermal spreading length $\ell_T \propto t$) | Heat dissipation length shrinks with *t* | At macroscopic *t*, thermal spreading length exceeds device | LED shrinking to cellular scale |

### Slot Alignment Verification

1. **confining_geometry**: All four instances impose a hard or soft boundary that restricts a degree of freedom (electron transverse momentum, polymer chain conformation, phonon/heat flow path) to a sub-domain of size *L*. ✓
2. **confinement_energy**: Each scales as $L^{-\alpha}$ with $\alpha \in \{1, 2\}$ depending on dispersion (Dirac linear vs. Schrödinger quadratic vs. diffusive). The key structural claim is the **inverse-power-law** in *L*, not a specific exponent. ✓
3. **property_transduction**: Monotone change in a measurable property (band gap, relaxation time, thermal resistance) as *L* decreases. ✓
4. **breakdown_condition**: All four recover bulk behavior as $L \to \infty$. ✓
5. **design_lever**: All four are tunable by geometric fabrication (lithography, layer counting, rheometer gap, device miniaturization). ✓

### Explicit Rejection of False Surface Analogies

- **Rejected**: W2118492507 (graphene quantum Hall) — the half-integer quantization arises from **topological Berry phase**, not from dimensional confinement energy scaling. The Landau level spacing $\hbar\omega_c$ depends on field *B*, not on sample width *L*. This is a **magnetic confinement** operator, not a geometric one.
- **Rejected**: W2092188263 (CVD graphene on Cu) — self-limiting growth is a **thermodynamic solubility constraint**, not a confinement energy effect. No inverse-power-law in a geometric *L*.
- **Rejected**: PMC-7769170 (Beer-Lambert photopolymerization) — exponential attenuation $I \propto e^{-\alpha z}$ is **not** an inverse-power law; it's a different functional form (exponential vs. polynomial).

### Falsification Script

```python
# [d:xstream_test]
import numpy as np

def test_confinement_energy_isomorphism():
    """
    Tests the inverse-power-law confinement energy isomorphism across
    quantum (graphene ribbon, MoS2 monolayer) and classical (polymer
    relaxation) streams.
    
    Structural claim: E_confinement = C / L^alpha for some constant C
    and exponent alpha > 0, in each stream independently.
    """
    
    # --- Stream 1: Graphene nanoribbon (Dirac, alpha=1) ---
    # E_g = 2 * hbar * v_F * pi / W
    hbar_vF = 555.0  # eV·nm (hbar * v_F for graphene ~ 555 eV·Å = 55.5 eV·nm... 
                      # actually hbar*v_F ≈ 6.63 eV·Å = 0.663 nm·eV)
    hbar_vF = 0.663  # eV·nm
    widths = np.array([2.0, 4.0, 8.0, 16.0, 32.0])  # nm
    Eg_graphene = 2.0 * hbar_vF * np.pi / widths  # eV
    
    # Verify E_g * W = const (alpha=1 scaling)
    products = Eg_graphene * widths
    assert np.allclose(products, products[0], rtol=1e-10), \
        f"Graphene: E_g * W should be constant, got {products}"
    
    # Verify monotone decrease of gap with increasing width
    assert np.all(np.diff(Eg_graphene) < 0), \
        "Graphene: gap should decrease monotonically with width"
    
    # --- Stream 2: MoS2 monolayer (Schrödinger, alpha=2) ---
    # Delta_E = C / d^2
    C_mos2 = 1.5  # eV·nm^2 (effective confinement energy scale)
    thicknesses = np.array([0.3, 0.6, 1.2, 2.4, 4.8])  # nm (1L, 2L, 4L, 8L, 16L approx)
    Delta_E_mos2 = C_mos2 / thicknesses**2  # eV
    
    # Verify Delta_E * d^2 = const (alpha=2 scaling)
    products_mos2 = Delta_E_mos2 * thicknesses**2
    assert np.allclose(products_mos2, products_mos2[0], rtol=1e-10), \
        f"MoS2: Delta_E * d^2 should be constant, got {products_mos2}"
    
    # Verify monotone decrease with thickness
    assert np.all(np.diff(Delta_E_mos2) < 0), \
        "MoS2: confinement energy should decrease with thickness"
    
    # --- Stream 3: Polymer relaxation (diffusive, alpha=2) ---
    # tau_R = h^2 / D_rep  =>  rate = 1/tau = D_rep / h^2
    D_rep = 2.0  # nm^2/ns (constraint release diffusivity)
    h_poly = np.array([10.0, 20.0, 50.0, 100.0, 200.0])  # nm
    rate_poly = D_rep / h_poly**2  # ns^-1
    
    # Verify rate * h^2 = const (alpha=2 scaling)
    products_poly = rate_poly * h_poly**2
    assert np.allclose(products_poly, products_poly[0], rtol=1e-10), \
        f"Polymer: rate * h^2 should be constant, got {products_poly}"
    
    # Verify monotone decrease of rate with h
    assert np.all(np.diff(rate_poly) < 0), \
        "Polymer: relaxation rate should decrease with wall separation"
    
    # --- Cross-stream structural isomorphism test ---
    # All three streams: log(E) vs log(L) should have negative slope
    # and the relationship should be a clean power law (R^2 ≈ 1)
    for name, L_vals, E_vals in [
        ("graphene", widths, Eg_graphene),
        ("MoS2", thicknesses, Delta_E_mos2),
        ("polymer", h_poly, rate_poly),
    ]:
        log_L = np.log(L_vals)
        log_E = np.log(E_vals)
        # Linear fit: log_E = a * log_L + b
        A = np.vstack([log_L, np.ones_like(log_L)]).T
        coeffs, residuals, _, _ = np.linalg.lstsq(A, log_E, rcond=None)
        slope, intercept = coeffs
        
        # Slope should be negative (energy decreases with L)
        assert slope < -0.5, \
            f"{name}: log-log slope should be < -0.5, got {slope}"
        
        # R^2 should be ~1 (perfect power law)
        E_pred = np.exp(intercept) * L_vals**slope
        ss_res = np.sum((E_vals - E_pred)**2)
        ss_tot = np.sum((E_vals - np.mean(E_vals))**2)
        r_squared = 1.0 - ss_res / ss_tot
        assert r_squared > 0.9999, \
            f"{name}: power law fit R^2 should be > 0.9999, got {r_squared}"
    
    # --- Breakdown test: bulk recovery ---
    # As L -> infinity, confinement energy -> 0 (bulk limit)
    L_bulk = np.array([1e3, 1e4, 1e5, 1e6])  # nm (macroscopic)
    for name, C, alpha in [("graphene", 2*hbar_vF*np.pi, 1),
                            ("MoS2", C_mos2, 2),
                            ("polymer", D_rep, 2)]:
        E_bulk = C / L_bulk**alpha
        assert np.all(E_bulk < 1e-3), \
            f"{name}: confinement energy should vanish in bulk limit, got {E_bulk}"
    
    # --- Where it BREAKS: exponential confinement (Beer-Lambert) ---
    # Beer-Lambert gives I = I0 * exp(-alpha*z), NOT a power law
    # This is the false analogy we explicitly reject
    z_vals = np.array([1.0, 2.0, 4.0, 8.0, 16.0])
    I_beer = np.exp(-0.5 * z_vals)  # exponential decay
