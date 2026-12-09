---
schema_version: '2.1'
id: ARXIV-1410.0682
kind: solved_problem
title: Observation of Majorana fermions in ferromagnetic atomic chains on a superconductor
year: 2014
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2f7478f7b1dc0786c5a63d6712394ba75c52948aaeb3fff1e4bf2baec2a3d389
raw_observation:
  what_was_getting_in_the_way: Earlier proposals for Majorana quasi-particles relied on exotic superfluid
    ³He, fractional quantum Hall states, or correlated superconductors, and later shifted to semiconductor
    nanowires where Kondo effects and disorder created ambiguous zero-bias peaks that could mimic Majorana
    signatures without genuine topological superconductivity [s:003][s:014].
  what_changed: The authors fabricated ferromagnetic Fe atomic chains directly on a Pb(110) superconductor
    surface, exploiting Pb's strong spin-orbit coupling and Fe's exchange-split minority bands to create
    a one-dimensional topological superconductor, then used spin-polarized STM to confirm ferromagnetism
    and spectroscopic imaging to resolve zero-energy end states localized at chain ends [s:005][s:007][s:009][s:011].
  what_moved: Spatially resolved zero-energy end states appeared precisely at chain termini with a measured
    p-wave gap of around 100 μeV, distinct from bulk Yu-Shiba-Rusinov in-gap states, and vanished when
    superconductivity was suppressed by a 0.1 T field—ruling out Kondo and disorder explanations [s:011][s:013][s:014].
one_sentence_insight: Placing a ferromagnetic atomic chain on a spin-orbit-coupled superconductor naturally
  produces an odd number of minority-spin bands crossing the Fermi level, guaranteeing Majorana end states
  without requiring helical spin textures or fine-tuned external fields.
the_trick: Use STM's atomic-scale spatial and spectral resolution to simultaneously confirm the ferromagnetic
  chain, measure the induced pairing gap, and localize zero-energy states to chain ends—correlating all
  three signatures in the same system [s:004][s:012]. By fabricating Fe chains directly on Pb(110), the
  strong spin-orbit coupling of the substrate and the exchange-split minority bands of the ferromagnet
  combine to make topological superconductivity ubiquitous across nearly all chemical potential values,
  removing the need for fine-tuned helical spin textures [s:005][s:006]. Spin-polarized STM then independently
  verified ferromagnetism via hysteresis loops, closing the last loophole that could have attributed zero-bias
  peaks to Kondo impurities [s:009].
counterfactual: Without the atomic-chain geometry on a strong spin-orbit superconductor, or without spin-polarized
  STM to verify ferromagnetism in situ, the zero-bias peaks could not be distinguished from Kondo resonances
  or trivial Andreev bound states [s:014][s:009].
enabling_conditions:
- Strong spin-orbit coupling of the Pb(110) substrate surface
- Ferromagnetic exchange splitting in sub-monolayer Fe atomic chains producing an odd number of minority-spin
  bands at the Fermi level
- Spin-polarized STM capable of confirming ferromagnetic order via hysteresis loops in the same measurement
- Spectroscopic-imaging STM resolving zero-energy end states spatially localized to chain termini at 1.4
  K
- Control magnetic field (0.1 T) sufficient to suppress Pb superconductivity and eliminate gap features
  as a falsification test
problem_structure:
  objects: One-dimensional ferromagnetic Fe atomic chains (sub-monolayer, up to 500 Å long) on a Pb(110)
    superconducting surface, characterized by tight-binding band structure with exchange splitting J,
    spin-orbit coupling λ, and chemical potential μ.
  unknown: Whether zero-energy end states localized at chain termini are genuine Majorana quasi-particles
    arising from a topological superconducting phase, as opposed to trivial Andreev bound states or Kondo
    resonances.
  constraints: The minority-spin band must have an odd number of Fermi-surface crossings for the topological
    invariant to be nontrivial; superconductivity must be present (Pb gap Δ = 1.36 meV); thermal broadening
    at 1.4 K limits energy resolution to ~100 μeV; multiple transport channels can produce multiple Majorana
    modes at the same end that may couple and split.
  objective: Demonstrate spatially resolved, spectroscopically confirmed zero-energy end states consistent
    with Majorana quasi-particles in a single atomic-scale platform where ferromagnetism, spin-orbit coupling,
    and superconductivity coexist.
  regime: Quasi-one-dimensional atomic-scale ferromagnetic chains on a conventional s-wave superconductor
    surface, at temperatures well below the Pb critical field, in the regime of strong exchange splitting
    where topological superconductivity is ubiquitous across chemical potential values.
  invariants: Parity of the number of minority-spin Fermi-surface crossings (odd ⇒ topological, even ⇒
    trivial); spatial localization of zero-bias peaks exclusively at chain termini; suppression of all
    gap features and zero-bias peaks when superconductivity is destroyed by external field.
failed_attempts:
- approach: Superfluid ³He, fractional quantum Hall states, or correlated superconductors as platforms
    for Majorana quasi-particles
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These exotic platforms did not offer the atomic-scale spatial and spectral resolution
    needed to independently verify ferromagnetism, measure the induced pairing gap, and localize zero-energy
    states to chain ends in a single system, leaving the Majorana interpretation unverifiable [s:003][s:004].
  span: s:003
- approach: Semiconductor nanowire platforms with strong spin-orbit coupling proximitized by s-wave superconductors
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Kondo resonances from magnetic impurities and disorder effects produced zero-bias peaks
    indistinguishable from Majorana signatures, making it impossible to confirm whether the observed end
    states were genuinely topological [s:014].
  span: s:014
- approach: Theoretical proposal requiring spatially modulated helical spin arrangements in magnetic atom
    chains
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Helical spin configurations are much less common in atomic chains than simple ferromagnetic
    or antiferromagnetic ones and are more susceptible to disorder, making them experimentally fragile
    and difficult to realize in a controlled setting [s:005].
  span: s:005
operator_interface:
  requires:
  - A one-dimensional confined electronic channel with at least two distinct spin-split subbands, at least
    one of which crosses the Fermi level an odd number of times
  - Proximity-induced pairing gap from a surrounding condensate with strong spin-orbit coupling
  - Spatially resolved spectroscopic probe capable of distinguishing end-localized from bulk-delocalized
    in-gap states and of independently verifying magnetic order via field-dependent hysteresis
  produces:
  - Zero-energy end states spatially localized to chain termini, confirmed by (a) spatial localization
    at boundaries, (b) suppression under a field that destroys the parent condensate, and (c) a measured
    sub-band gap consistent with theoretical prediction
  - A topological invariant (parity of Fermi-surface crossings in the minority spin band) that is robust
    to continuous perturbations of chemical potential or exchange strength
  conflicts_with:
  - When the number of minority-spin Fermi-surface crossings is even, the system is topologically trivial
    and no protected end states appear
  - When superconductivity is fully suppressed, the induced pairing gap vanishes and the topological phase
    ceases to exist
  - When multiple Majorana channels at the same end couple and split, the zero-energy protection is lifted
    unless protected by an additional symmetry
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Confine a spin-polarized electron system to one dimension on a substrate with strong
    spin-orbit coupling and proximity-induced pairing, so that the exchange-split minority band generically
    has an odd number of Fermi-surface crossings, guaranteeing a nontrivial topological invariant and
    protected zero-energy boundary states without requiring fine-tuned helical spin textures or external
    fields.

    '
  before_state: 'A multi-dimensional or disordered electronic system where candidate zero-energy boundary
    signatures are indistinguishable from confounded sources (magnetic impurity resonances, trivial in-gap
    states, disorder-induced localized modes), and where the theoretical route to protected boundary states
    demands exotic spin textures (e.g., helical order) or carefully tuned external parameters.

    '
  obstacle: 'Zero-energy boundary peaks in candidate topological systems are confounded by extrinsic effects
    (Kondo resonances, trivial Andreev bound states, disorder) that produce identical spectral signatures
    without genuine topological protection, making it impossible to distinguish a topological phase from
    trivial mimics using spectroscopy alone.

    '
  transformation: 'Fabricate a one-dimensional ferromagnetic atomic chain directly on a superconducting
    substrate with strong spin-orbit coupling. The confinement to one dimension combined with the exchange
    splitting and spin-orbit interaction ensures that, for nearly all chemical potential values, the minority-spin
    band crosses the Fermi level an odd number of times—a parity condition that is a topological invariant
    robust to continuous deformations. Then apply spatially resolved, field-dependent spectroscopic measurements
    that simultaneously (a) verify ferromagnetic order via hysteresis, (b) resolve the induced sub-band
    gap, and (c) localize zero-energy states to chain termini and confirm their disappearance when the
    parent superconductivity is suppressed.

    '
  invariant_exploited: 'Parity of the number of Fermi-surface crossings in the exchange-split minority
    spin band is a topological invariant: it cannot change under continuous perturbations of chemical
    potential, exchange strength, or disorder as long as the bulk gap remains open. An odd crossing count
    guarantees an odd number of Majorana zero-energy end states by bulk-boundary correspondence.

    '
  cost_paid: 'Requires atomic-scale fabrication precision (sub-monolayer deposition, controlled annealing)
    to produce clean, ordered chains; requires cryogenic temperatures (below the parent superconductor''s
    critical temperature) to maintain the induced pairing gap; requires spin-polarized spectroscopic STM
    with sufficient energy resolution (~100 μeV) to resolve the small induced sub-band gap and distinguish
    end-localized from bulk states; thermal broadening at finite temperature sets a floor on resolvable
    energy splitting.

    '
  preconditions:
  - A one-dimensional geometry that confines electronic motion transversely, producing discrete subbands
  - A substrate providing strong spin-orbit coupling and proximity-induced superconducting pairing
  - A ferromagnetic exchange field large enough to split spin bands so that the minority band has an odd
    number of Fermi-surface crossings
  - A spectroscopic probe with simultaneous spatial, spectral, and magnetic-field resolution to disentangle
    topological end states from confounded zero-bias features
  failure_modes:
  - If the number of minority-spin Fermi-surface crossings is even, the system is topologically trivial
    and no protected zero-energy end states appear
  - If the parent superconductivity is suppressed (e.g., by excessive magnetic field or temperature above
    T_c), the induced pairing gap vanishes and the topological phase is destroyed
  - Multiple Majorana channels at the same end can couple and split, lifting the zero-energy protection
    unless an additional symmetry prevents hybridization
  - If the atomic chain is disordered or incommensurate with the substrate in a way that breaks the clean
    band structure, the parity argument may not hold and trivial in-gap states can mimic end-localized
    peaks
sources:
- id: ARXIV-1410.0682
  title: Observation of Majorana fermions in ferromagnetic atomic chains on a superconductor
  url: https://doi.org/10.1126/science.1259327
solves:
- P-observation-of-majorana-fermions-in-ferromagnetic-atomic
uses:
- dimensional_confinement
breaks_obstacle:
- confounded-zero-bias-peak-ambiguity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6d2568f28720
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 58.84
  clarity_editor:
    role: eng-08
    exec_on: eng-10
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-22
    box: BoxF
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Prior proposals for Majorana quasi-particles relied on exotic superfluid ³He, fractional quantum Hall states, or correlated superconductors, and later shifted to semiconductor nanowires where Kondo effects and disorder created ambiguous zero-bias peaks that could mimic Majorana signatures without genuine topological superconductivity [s:003][s:014].
- **What Changed:** The authors fabricated ferromagnetic Fe atomic chains directly on a Pb(110) superconductor surface, exploiting Pb's strong spin-orbit coupling and Fe's exchange-split minority bands to create a one-dimensional topological superconductor, then used spin-polarized STM to confirm ferromagnetism and spectroscopic imaging to resolve zero-energy end states localized at chain ends [s:005][s:007][s:009][s:011].
- **What Moved:** Spatially resolved zero-energy end states appeared precisely at chain termini with a measured p-wave gap of around 100 μeV, distinct from bulk Yu-Shiba-Rusinov in-gap states, and vanished when superconductivity was suppressed by a 0.1 T field—ruling out Kondo and disorder explanations [s:011][s:013][s:014].
- **One-Sentence Insight:** Placing a ferromagnetic atomic chain on a spin-orbit-coupled superconductor naturally produces an odd number of minority-spin bands crossing the Fermi level, guaranteeing Majorana end states without requiring helical spin textures or fine-tuned external fields [s:006][s:002].
- **The Trick:** Use STM's atomic-scale spatial and spectral resolution to simultaneously confirm the ferromagnetic chain, measure the induced pairing gap, and localize zero-energy states to chain ends—correlating all three signatures in the same system [s:004][s:012].
- **Counterfactual:** Without the atomic-chain geometry on a strong spin-orbit superconductor, or without spin-polarized STM to verify ferromagnetism in situ, the zero-bias peaks could not be distinguished from Kondo resonances or trivial Andreev bound states [s:014][s:009].

## 1. What Was the Problem?
Majorana fermions—quasi-particles that are their own anti-particles—were predicted to localize at the edges of one-dimensional topological superconductors, states of matter that form when a ferromagnetic system is placed in proximity to a conventional superconductor with strong spin-orbit interaction [s:002][s:003]. These quasi-particles are motivated by potential use as topological qubits for fault-tolerant quantum computation, where spatially separated pairs encode information nonlocally and resist decoherence [s:003]. However, realizing a clean one-dimensional topological superconductor in the laboratory required a platform where the ferromagnet, spin-orbit coupling, and superconductivity coexist in a single atomic-scale structure that can be probed with spatial and spectral resolution [s:004][s:005]. Prior proposals involving superfluid ³He, fractional quantum Hall states, or correlated superconductors did not offer this level of control, and early semiconductor nanowire experiments suffered from Kondo effects and disorder that produced zero-bias peaks indistinguishable from Majorana signatures [s:003][s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The original theoretical proposal for magnetic atom chains required a spatially modulated spin arrangement—specifically a spin helix—to emulate the combined spin-orbit and Zeeman interactions needed for a topological phase [s:005]. Helical spin configurations are much less common in atomic chains than simple ferromagnetic or antiferromagnetic ones and are more susceptible to disorder, making them experimentally fragile [s:005]. Semiconductor nanowire platforms, while more accessible, introduced Kondo resonances from magnetic impurities that produced zero-bias peaks mimicking Majorana signatures, and disorder effects further complicated interpretation [s:014]. Without a way to independently verify ferromagnetism, measure the induced pairing gap, and spatially localize zero-energy states to chain ends in the same system, the Majorana interpretation remained ambiguous [s:009][s:011][s:014].

## 3. What Solution Worked
The authors fabricated ferromagnetic Fe atomic chains on Pb(110), a superconductor with strong spin-orbit coupling, exploiting the fact that for large exchange interaction, topological superconductivity is ubiquitous to the band structure of such chains—occurring for nearly all values of the chemical potential because the number of minority spin bands crossing the Fermi level is almost always odd [s:005][s:006]. Spin-polarized STM measurements confirmed the ferromagnetic nature of the chains through hysteresis loops characteristic of tunneling between two ferromagnets, with field switching at around 0.25 T [s:009]. High-resolution spectroscopic imaging at 1.4 K revealed that the onset of superconductivity, which gaps the electronic density of states in the bulk of the Fe chains, is accompanied by the appearance of zero-energy end states localized to chain termini [s:011][s:012]. Model calculations confirmed that the Fermi level lies in the Fe minority bands with an odd number of band crossings, consistent with topological superconductivity [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Fabrication:** Sub-monolayer Fe evaporation on Pb(110) at room temperature followed by light annealing produced atomically ordered Fe chains up to 500 Å long, centered between Pb atomic rows with an incommensurate structure [s:007][s:008].
2. **Ferromagnetism verification:** Spin-polarized STM showed hysteresis loops on the Fe chains with field switching at around 0.25 T, confirming ferromagnetic order, while the Pb substrate showed symmetric field dependence consistent with non-magnetic behavior [s:009].
3. **Band structure confirmation:** Tunneling conductance measurements revealed a double-peak structure in the density of states, and tight-binding model calculations for the zigzag Fe chain structure showed that the Fermi level lies in the minority bands with an odd number of band crossings at EF [s:010].
4. **Superconducting gap measurement:** Spectroscopic measurements on the Pb substrate resolved a superconducting gap of Δs = 1.36 meV, while measurements on the Fe chains showed features in the Pb gap with asymmetric edges at roughly ±1 meV evolving into a sharp zero-bias peak about 15–20 Å from chain ends [s:011].
5. **Spatial localization:** Spectroscopic maps visualized the localized nature of zero-bias peaks at chain ends and the delocalized nature of higher-energy excitations throughout the chain, with spatially modulated decay consistent with model calculations [s:012].
6. **Gap characterization:** Measurements with superconducting tips yielded a p-wave gap of around 100 μeV in the bulk of the chains, consistent with theoretical estimates [s:013].
7. **Control experiments:** Weak magnetic fields (0.1 T) that suppress superconductivity in Pb caused all gap features and zero-bias peaks to disappear, ruling out Kondo and disorder explanations [s:014].

## 5. Concrete Walkthrough / Core Equation
Consider a one-dimensional tight-binding chain with exchange splitting J and spin-orbit coupling λ. The key topological invariant is the parity of the number of Fermi surface crossings in the minority spin band. For a simple two-band model with hopping t, exchange field J, and chemical potential μ, the minority band energy is E₋(k) = −2t cos(ka) − J. The number of crossings at EF = 0 depends on whether |J| > 2t (one crossing, topological) or |J| < 2t (zero or two crossings, trivial). [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Kitaev chain: H = sum_k (eps_k) c†_k c_k, eps_k = -2t cos(k) - mu
# Topological invariant: parity of Fermi surface crossings of eps(k)
# Odd crossings => topological phase (Majorana end states)

t = 1.0
k_grid = np.linspace(0, np.pi, 10000)

# Case 1: mu = 0.5 (inside band, |mu| < 2t) -> topological
mu_topo = 0.5
eps_topo = -2*t*np.cos(k_grid) - mu_topo
crossings_topo = np.sum((eps_topo[:-1] < 0) & (eps_topo[1:] >= 0)) + \
                 np.sum((eps_topo[:-1] > 0) & (eps_topo[1:] <= 0))

# Case 2: mu = 2.5 (outside band, |mu| > 2t) -> trivial
mu_triv = 2.5
eps_triv = -2*t*np.cos(k_grid) - mu_triv
crossings_triv = np.sum((eps_triv[:-1] < 0) & (eps_triv[1:] >= 0)) + \
                 np.sum((eps_triv[:-1] > 0) & (eps_triv[1:] <= 0))

# Verify: topological phase has odd crossings, trivial has even
assert crossings_topo % 2 == 1, f"Topological phase should have odd crossings, got {crossings_topo}"
assert crossings_triv % 2 == 0, f"Trivial phase should have even crossings, got {crossings_triv}"
```
The odd parity of Fermi crossings in the topological phase guarantees an odd number of Majorana end states, while even parity in the trivial phase yields no protected end states [d:toy_check].

## 6. Verification & Where It Breaks
The authors confirmed robust observation of zero-bias peaks at the end of multiple chains (more than ten), measured with different tips, on different experimental runs with freshly prepared Pb and Fe chains [s:012]. The spatial correlation between zero-bias peak location and chain ends, the suppression of peaks when superconductivity is destroyed by a 0.1 T field, and the consistency of the measured p-wave gap (~100 μeV) with theoretical estimates all support the Majorana interpretation [s:012][s:013][s:014]. However, the small zero-bias peak splitting that may be present even in the longest chains is smaller than the experimental energy resolution of about 100 μeV, limited by thermal broadening at 1.4 K [s:015]. Multiple channels on the chain can give rise to multiple Majorana quasi-particles at the same end, and perturbations can couple and split these states unless protected by symmetry, potentially destroying topological superconductivity [s:015]. The experimental system demonstrates a platform for future experiments to manipulate Majorana quasi-particles and realize braiding, but definitive demonstration of non-Abelian characteristics requires higher-resolution measurements and controlled manipulation [s:016][s:017].
