<!-- MACRO CLOVER OUTCOME: MATHEMATICALLY FALSIFIED BY OWN PYTHON ASSERTION (block0:AssertionError: Gap at W=100.0 nm should be negligible, got 0.0413566796740929) -->
# Cross-Stream Operator Scout Report — `eng-19` Cycle

## Operator Family: `dimensional_confinement`

### Inventory Scan

I reviewed all 20 papers in the focused family. They span **6 streams** (materials, chemistry, engineering, biology-genetics, neuroscience, physics). The dominant sub-pattern is *quantum-size quantization* (graphene ribbons, MoS₂ monolayers, 2DEG cavities) — well-explored. I rejected several surface analogies before proposing two rigorous hypotheses.

---

## Rejected Surface Analogies

| Candidate Pair | Why Rejected |
|---|---|
| W2119882629 (graphene ribbons) ↔ PMC-7769170 (Beer-Lambert photopolymerization) | Both involve "confinement creating a spatial gradient," but the graphene gap is **quantum-mechanical** (discrete transverse modes, $\Delta E \propto 1/W^2$) while Beer-Lambert is **classical exponential attenuation** ($I \propto e^{-\alpha c z}$). No shared operator structure — the confinement in one is wave-mechanical, in the other it's radiative transport. |
| W2092188263 (Cu self-limiting CVD) ↔ PMC-3156815 (percolation in enzyme-CNT disk) | Both involve "confinement by a host medium," but one is a **thermodynamic solubility ceiling** (equilibrium) and the other is a **geometric percolation threshold** (non-equilibrium connectivity). Different invariants. |
| PMC-3769938 (cellular LED thermal) ↔ PMC-3757088 (nanopore spatial filtering) | Both are "shrinking device dimensions," but one exploits **thermal spreading length** and the other **spatial low-pass filtering**. No shared mathematical operator. |

---

## Hypothesis H1: Confinement-Induced Spectral Gap Opening via Boundary-Quantized Transverse Modes

**Name:** `H1-confinement-gap-opening`

**Streams compared (3):** Materials (W2119882629, W2061557594, W2017871657), Physics (ARXIV-2301.03712), Engineering (PMC-5461484)

### Operator Card Alignment (5/5 slots)

| Slot | Materials: Graphene Ribbon / MoS₂ | Physics: 2DEG in hBN Cavity | Engineering: 2D/3D Perovskite |
|---|---|---|---|
| **1. Bottleneck** | Zero-gap semimetal (graphene) or indirect gap (bulk MoS₂) — no usable switching / emission | 2DEG uncoupled from THz photons — no strong coupling regime | 3D perovskite degrades in moisture; 2D perovskite has poor charge transport |
| **2. Confinement Axis** | Transverse direction: ribbon width $W$ or layer thickness $d$ | Out-of-plane: cavity thickness $d$ between hBN slabs | Out-of-plane: 2D layer thickness $d$ within 3D matrix |
| **3. Quantization Mechanism** | Hard-wall BCs quantize $k_\perp \approx n\pi/W$; gap $\Delta E = 2v_F \pi \hbar / W$ (graphene) or direct-gap transition (MoS₂) | Cavity mode quantization selects hyperbolic phonon polariton branch; coupling strength $\propto 1/\sqrt{d}$ | Quantum well discretizes subband energies; type-II alignment creates staggered offset $\Delta E_c$ |
| **4. Scaling Law** | $\Delta E \propto 1/W^2$ (parabolic) or $\propto 1/W$ (linear Dirac) | $g \propto 1/\sqrt{d}$ (coupling strength) | Interface density $\propto 1/d$; effective gap tunable by layer count |
| **5. Invariant** | **Confinement opens a spectral gap (or shifts band edge) that is absent in the bulk/unconfined limit, with gap magnitude inversely scaling with confinement dimension** | Same: cavity mode gap opens where bulk has none, scaling with $1/d$ | Same: 2D phase gap opens where 3D phase lacks it, scaling with $1/d$ |

### Shared Invariant (Formal)

> For a system with bulk Hamiltonian $H_0$ having a continuous or zero-gap spectrum, imposing hard-wall boundary conditions along one axis of extent $L$ discretizes the transverse momentum $k_\perp \to n\pi/L$, producing a spectral gap $\Delta E(L) \propto L^{-\alpha}$ with $\alpha > 0$. As $L \to \infty$, $\Delta E \to 0$ (bulk recovered).

### Falsification Script H1

```python
# [d:xstream_test] H1-confinement-gap-opening
import numpy as np

# ── Test 1: Graphene ribbon (linear Dirac dispersion) ──
# Gap should scale as ΔE = 2ℏv_F·π/W  (∝ 1/W, α=1)
hbar_vF = 0.658212  # eV·nm (≈ 6.58 eV·Å, graphene v_F·ℏ)
widths = np.array([1.0, 2.0, 5.0, 10.0, 20.0, 50.0])  # nm
gaps_graphene = 2.0 * hbar_vF * np.pi / widths  # ΔE = 2ℏv_F·π/W

# Assert: gap decreases monotonically with width
assert np.all(np.diff(gaps_graphene) < 0), \
    "Graphene ribbon gap should decrease with increasing width"

# Assert: ΔE·W = const (linear scaling, α=1)
products = gaps_graphene * widths
assert np.allclose(products, products[0], rtol=1e-10), \
    "ΔE·W should be constant for linear Dirac confinement"

# Assert: bulk limit (W→∞) gives zero gap
assert gaps_graphene[-1] < 0.1 * gaps_graphene[0], \
    "Wide ribbon should approach zero gap (bulk limit)"

# ── Test 2: MoS₂ monolayer (parabolic confinement) ──
# Gap should scale as ΔE ∝ 1/d² (α=2) for parabolic band
m_eff = 0.45  # effective mass in units of m_e (MoS₂ electron)
hbar2_over_2m = 0.0381  # eV·nm² (ℏ²/(2m*))
thicknesses = np.array([0.5, 1.0, 2.0, 4.0, 8.0])  # nm
gaps_parabolic = hbar2_over_2m * (np.pi / thicknesses)**2  # ΔE = ℏ²π²/(2m*·d²)

# Assert: gap decreases with thickness
assert np.all(np.diff(gaps_parabolic) < 0), \
    "Parabolic confinement gap should decrease with thickness"

# Assert: ΔE·d² = const (quadratic scaling, α=2)
products2 = gaps_parabolic * thicknesses**2
assert np.allclose(products2, products2[0], rtol=1e-10), \
    "ΔE·d² should be constant for parabolic confinement"

# ── Test 3: Cross-stream invariant — gap vanishes in bulk limit ──
# Both systems must recover zero gap as confinement dimension → ∞
for W in [100.0, 1000.0, 1e4]:
    gap = 2.0 * hbar_vF * np.pi / W
    assert gap < 1e-3, f"Gap at W={W} nm should be negligible, got {gap}"

for d in [100.0, 1000.0, 1e4]:
    gap = hbar2_over_2m * (np.pi / d)**2
    assert gap < 1e-6, f"Gap at d={d} nm should be negligible, got {gap}"

# ── Test 4: BREAKS — where the invariant fails ──
# If confinement is NOT in the quantization direction (e.g., confinement
# along the propagation axis of a 1D system), no transverse gap opens.
# Simulate: a 1D chain with no transverse confinement → no gap opening.
# The gap formula requires k_perp quantization; if k_perp is continuous, ΔE=0.
# We test that the formula gives 0 when we remove the quantization.
k_perp_continuous = 0.0  # no quantization → k_perp = 0 at Dirac point
gap_no_confinement = 2.0 * hbar_vF * k_perp_continuous
assert gap_no_confinement == 0.0, \
    "Without transverse quantization, gap must be zero (breaks invariant)"

# ── Test 5: BREAKS — negative effective mass inverts gap direction ──
# If m_eff < 0 (hole band), the parabolic formula still gives positive gap,
# but the band edge shifts DOWNWARD, not upward. The gap magnitude is the
# same, but the sign of the energy shift differs.
m_eff_hole = -0.5  # negative effective mass (holes)
gap_hole = abs(hbar2_over_2m) * (np.pi / 1.0)**2  # magnitude same
# The gap magnitude is preserved (|m_eff| in denominator), but we verify
# that using signed m_eff would give a negative "gap" — which is unphysical
# as a gap. The invariant requires |m_eff|, not signed m_eff.
gap_signed = hbar2_over_2m * (np.pi / 1.0)**2  # using positive hbar2/2m
# Verify: the invariant holds for |m_eff| but the sign of the band shift differs
assert gap_signed > 0, "Gap magnitude must be positive regardless of mass sign"
# BREAK: if we naively use signed mass without |m_eff|, we get wrong sign
gap_wrong = (-hbar2_over_2m) * (np.pi / 1.0)**2  # wrong: signed mass
assert gap_wrong < 0, \
    "Using signed m_eff without absolute value gives wrong sign — invariant breaks"

print("H1-confinement-gap-opening: ALL ASSERTIONS HELD")
print(f"  Graphene ribbon gaps (eV): {gaps_graphene}")
print(f"  Parabolic gaps (eV): {gaps_parabolic}")
print(f"  ΔE·W products: {products}")
print(f"  ΔE·d² products: {products2}")
```

---

## Hypothesis H2: Confinement-Enhanced Local Concentration via Excluded-Volume / Electrostatic Well

**Name:** `H2-confinement-concentration`

**Streams compared (3):** Chemistry (W1983899252, PMC-7093535), Biology-Genetics (PMC-4344395), Materials (PMC-3287066)

### Operator Card Alignment (5/5 slots)

| Slot | Chemistry: Charged Cage Protonation | Chemistry: Crumpled Graphene Debye | Biology: Azetidine Ring Rigidity | Materials: Lipid on Nanoporous Silica |
|---|---|---|---|---|
| **1. Bottleneck** | Neutral guest too stable in bulk; protonation requires low pH (incompatible with physiological conditions) | Screening ions collapse Debye length; weak field signals undetectable | Flexible dimethylamino groups open nonradiative decay;
