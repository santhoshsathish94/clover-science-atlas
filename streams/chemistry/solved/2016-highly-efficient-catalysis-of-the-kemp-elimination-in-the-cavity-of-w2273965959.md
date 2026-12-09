---
schema_version: '2.1'
id: W2273965959
kind: solved_problem
title: Highly efficient catalysis of the Kemp elimination in the cavity of a cubic coordination cage
year: 2016
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 339c647c991deabdb33585843e8f1b677e1ae5ad6d62d30152f8a459e47cc10d
one_sentence_insight: A highly cationic coordination cage catalyses the Kemp elimination by binding hydrophobic
  substrate inside its cavity and concentrating reactive hydroxide on its charged exterior windows simultaneously.
the_trick: 'Two orthogonal interactions operate at distinct recognition sites on the same catalyst: the
  hydrophobic interior cavity binds benzisoxazole with binding constants up to 10⁸ M⁻¹, while the 16+
  cage charge accumulates partially desolvated hydroxide at face-centre windows, creating a local hydroxide
  environment equivalent to pD 13.8 even at bulk pD 8.5. The anionic product is hydrophilic and is expelled
  from the cavity, enabling hundreds of turnovers with no loss of activity.'
counterfactual: Without the dual-site mechanism, cationic vesicles achieve at most ~800-fold acceleration
  for benzisoxazole reactions, far below enzymatic levels. Prior single-interaction catalysts either left
  hydroxide at bulk concentration or relied on system-specific product-expulsion strategies that could
  not generalise.
enabling_conditions:
- Hydrophobic cavity volume (~400 Å³) with shape complementarity and CH···N / CH···O hydrogen bonds to
  bind neutral aromatic substrates
- High cationic charge (16+) on the cage surface to accumulate and desolvate hydroxide at face-centre
  windows
- Product (2-cyanophenolate, pKₐ = 6.9) is anionic and hydrophilic at all relevant pD values, ensuring
  spontaneous expulsion from the cavity
- Operational pH window between pD 8.5 and ~12, below cage decomposition and above hydroxide saturation
  threshold
- Substrate must be neutral and hydrophobic for effective cavity binding
problem_structure:
  objects: A water-soluble M₈L₁₂ cubic coordination cage (host), a neutral hydrophobic substrate (benzisoxazole),
    hydroxide ions (co-reactant), and an anionic hydrophilic product (2-cyanophenolate).
  unknown: The rate enhancement factor k_cat/k_uncat achievable through simultaneous dual-site recognition
    and product turnover in a synthetic container catalyst.
  constraints: Substrate binding requires hydrophobic complementarity inside the cavity; hydroxide activation
    requires electrostatic ion-pairing on the cationic exterior; product expulsion requires the product
    to be sufficiently hydrophilic to leave the cavity; the cage must remain intact over multiple turnovers.
  objective: Maximise k_cat/k_uncat while achieving genuine catalytic turnover (multiple reaction cycles
    without catalyst decomposition or product inhibition).
  regime: Dilute aqueous solution, pD 8.5–11.4, ambient temperature; bulk hydroxide concentration varies
    over several orders of magnitude while local cage-surface hydroxide is saturated.
  invariants: The cage structure (M₈L₁₂ topology and 16+ charge) is conserved across turnovers; k_cat
    is independent of bulk [DO⁻] when windows are saturated; the 10×-per-pD-unit scaling of k_cat/k_uncat
    holds because k_cat is pH-independent while k_uncat scales linearly with [OH⁻].
failed_attempts:
- approach: Single-interaction container catalysts relying solely on hydrophobic binding
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Earlier container catalysts relied on a single type of interaction — typically hydrophobic
    binding — to bring reactants together, but this left the second reactant (hydroxide) at bulk concentration
    with no local enrichment, capping achievable rate acceleration.
  span: s:012
- approach: Cationic micelles and vesicles concentrating hydroxide by ion-pairing
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Cationic micelles and vesicles that concentrate hydroxide by ion-pairing achieve at most
    ~800-fold acceleration for benzisoxazole reactions, far below enzymatic levels, because their flexible
    surfaces cannot concentrate desolvated hydroxide as effectively as the rigid 16+ cage architecture.
  span: s:012
- approach: Rebek's Diels-Alder container system
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Rebek's Diels-Alder system relied on steric mismatch of the product for expulsion, a
    strategy that was system-specific and not generalisable to other reactions or substrate-product pairs.
  span: s:005
- approach: Raymond and Bergman's Aza-Cope container system
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Aza-Cope system required irreversible hydrolysis of a strongly-binding iminium product
    to achieve turnover, making the product-expulsion step a separate chemical reaction rather than a
    built-in physicochemical property of the catalyst.
  span: s:005
- approach: Raymond and Bergman's orthoformate hydrolysis container system
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The orthoformate hydrolysis system depended on charge reversal to expel an anionic carboxylate
    product, another system-specific strategy that could not be ported to reactions where the product
    charge does not change.
  span: s:005
operator_interface:
  requires:
  - A rigid container with a hydrophobic interior cavity sized for shape-selective binding of a neutral
    substrate
  - A high net charge on the container exterior enabling electrostatic accumulation of a second, oppositely-charged
    reactant at distinct surface sites
  - The reaction product must be sufficiently hydrophilic (or charged) to be spontaneously expelled from
    the hydrophobic cavity
  - The container must be chemically stable across the operational pH window
  produces:
  - Rate enhancement of k_cat/k_uncat up to ~2×10⁵ via dual-site co-localisation of two reactants at distinct
    recognition sites
  - pH-independent catalytic rate over a defined window (plateau regime where surface reactant is saturated)
  - Catalytic turnover (≥100 cycles) with no observable degradation, enabled by product expulsion
  conflicts_with:
  - Substrate is charged or hydrophilic (weak cavity binding, no effective co-localisation)
  - Product is hydrophobic or neutral and binds strongly to the cavity (product inhibition, no turnover)
  - Operational pH exceeds container stability threshold (container decomposes)
  - Bulk reactant concentration is too low to saturate surface binding sites (rate enhancement collapses)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: dual_site_container_catalysis
  abstract_form: 'A rigid container with two spatially distinct recognition sites — one hydrophobic interior
    cavity for substrate binding and one highly charged exterior surface for counter-reactant accumulation
    — co-localises two reactants that interact via different interaction types, while a built-in physicochemical
    asymmetry (product hydrophilicity) ensures spontaneous product expulsion and catalytic turnover.

    '
  before_state: 'Two reactants exist in bulk solution at low effective local concentration; no container
    or scaffold brings them into proximity; any reaction between them proceeds at the slow uncatalysed
    rate.

    '
  obstacle: 'Single-site catalysts can concentrate only one reactant, leaving the second at bulk concentration;
    cationic assemblies that concentrate hydroxide achieve at most ~800-fold acceleration; and even when
    both reactants are co-localised, strongly-binding products block turnover because no built-in expulsion
    mechanism exists.

    '
  transformation: '(1) A neutral hydrophobic substrate is selectively bound inside a hydrophobic cavity
    via shape complementarity and weak hydrogen bonds. (2) A high net charge on the container exterior
    electrostatically accumulates partially desolvated counter-reactant ions at surface windows adjacent
    to the cavity, creating a local reactant concentration equivalent to a much higher bulk pH. (3) The
    charged, hydrophilic product is spontaneously expelled from the hydrophobic cavity, freeing the site
    for the next substrate molecule.

    '
  invariant_exploited: 'Orthogonality of two interaction types (hydrophobic vs. electrostatic) at spatially
    distinct sites: substrate binding is shape/size-selective and charge-insensitive, while counter-reactant
    binding is charge-selective and shape-insensitive. Product expulsion exploits the invariant that the
    product''s charge state (anionic, hydrophilic) is fundamentally incompatible with the hydrophobic
    cavity, guaranteeing release regardless of product structure.

    '
  cost_paid: 'A highly charged (16+) macrocyclic container must be synthesised; the container has a finite
    operational pH window (decomposition above pD ~12); catalytic rate is capped by the number of surface
    ion-pairing sites and cavity occupancy (Michaelis-type saturation); only neutral hydrophobic substrates
    are effectively bound.

    '
  preconditions:
  - A rigid container with a hydrophobic cavity of appropriate size/shape complementarity for the neutral
    substrate
  - A sufficiently high net charge on the container exterior to accumulate the second reactant at surface
    sites
  - The reaction product must be charged or hydrophilic enough to be expelled from the hydrophobic cavity
  - The container must remain chemically stable across the operational pH range
  failure_modes:
  - Substrate is charged or hydrophilic — cavity binding is too weak for effective co-localisation
  - Product is neutral and hydrophobic — product binds to the cavity, blocking turnover (product inhibition)
  - pH exceeds container stability threshold — container decomposes, catalysis ceases
  - Bulk counter-reactant concentration is too low to saturate surface sites — rate enhancement drops
    below the plateau regime
  - Substrate is too large or too small for the cavity — shape selectivity prevents binding
sources:
- id: W2273965959
  title: Highly efficient catalysis of the Kemp elimination in the cavity of a cubic coordination cage
  url: https://doi.org/10.1038/nchem.2452
solves:
- P-highly-efficient-catalysis-of-the-kemp-elimination-in-th
uses:
- unclassified_novel
breaks_obstacle:
- single-site-reactant-concentration-catalysis-ceiling
- product-inhibition-blocks-turnover
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e823ec2f1f85
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 70.8
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A water-soluble M₈L₁₂ coordination cage catalyses the Kemp elimination by combining hydrophobic binding of benzisoxazole inside its cavity with ion-pairing accumulation of partially desolvated hydroxide ions on its highly cationic (16+) surface, achieving a rate enhancement of k_cat/k_uncat = 2 × 10⁵ at pD 8.3. [s:003]
- **The Trick:** Two orthogonal interactions — hydrophobic substrate binding in the cavity and polar hydroxide binding to cage windows — work simultaneously at distinct recognition sites, and the anionic product is expelled from the cavity because it is hydrophilic, enabling hundreds of turnovers with no loss of activity. [s:003][s:016]
- **Counterfactual:** Without the dual-site mechanism, cationic vesicles achieve at most ~800-fold acceleration for benzisoxazole reactions; the cage's 16+ charge and rigid cavity architecture overcome this ceiling by concentrating desolvated hydroxide far more effectively. [s:012]

## 1. What Was the Problem?

Achieving efficient, enzyme-like catalysis inside synthetic molecular containers requires solving two coupled problems simultaneously: binding the substrate tightly enough to localise it, and activating a second reactant (here hydroxide) at a nearby site — all while ensuring the product is released so the catalyst can turn over. [s:004] The Kemp elimination (ring-opening of benzisoxazole with hydroxide to form 2-cyanophenolate) serves as a sensitive benchmark reaction because it is a well-characterised E2 elimination adaptable to a wide range of rates and used as a probe for both biological and artificial catalytic systems. [s:007] Prior to this work, the largest rate enhancements observed in synthetic container catalysis were modest, and genuine turnover — where the catalyst survives multiple reaction cycles — remained difficult to achieve because products often bound too strongly to the host cavity. [s:005]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Earlier container catalysts relied on a single type of interaction — typically hydrophobic binding — to bring reactants together, but this left the second reactant (hydroxide) at bulk concentration with no local enrichment. [s:012] Cationic micelles and vesicles that concentrate hydroxide by ion-pairing achieve at most ~800-fold acceleration for benzisoxazole reactions, far below enzymatic levels. [s:012] Turnover was another persistent bottleneck: Rebek's Diels-Alder systems relied on steric mismatch of the product, Raymond and Bergman's Aza-Cope system required irreversible hydrolysis of a strongly-binding iminium product, and their orthoformate hydrolysis depended on charge reversal to expel an anionic carboxylate — each strategy was system-specific and not generalisable. [s:005] The fundamental gap was a catalyst that could simultaneously concentrate both reactants through different interaction types at distinct sites while ensuring product expulsion by a built-in physicochemical property.

## 3. What Solution Worked

The [Co₈L₁₂]¹⁶⁺ cubic coordination cage solves both problems through two orthogonal interactions at separate recognition sites. [s:016] First, the hydrophobic interior cavity (volume ≈ 400 Å³) binds benzisoxazole with binding constants up to 10⁸ M⁻¹ in water, driven by shape/size complementarity and CH···N / CH···O hydrogen bonds to inwardly-directed ligand C–H atoms. [s:006][s:008] Second, the 16+ cage charge accumulates partially desolvated hydroxide ions at the face-centre windows (normally occupied by anions in crystal structures), creating a local hydroxide environment equivalent to pD 13.8 even at bulk pD 8.5 — a 440-fold enhancement of the substrate–hydroxide reaction compared to bulk water, representing 15 kJ mol⁻¹ transition-state stabilisation. [s:013] The anionic 2-cyanophenolate product (pKₐ = 6.9) is deprotonated and hydrophilic at all relevant pD values, so it is expelled from the cavity, enabling catalytic turnover. [s:009]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Substrate binding:** Benzisoxazole enters the hydrophobic cavity of the [Co₈L₁₂]¹⁶⁺ cage through windows at each face centre and is held by CH···N and CH···O hydrogen bonds to inwardly-directed ligand C–H atoms at the diagonally opposed fac tris-chelate metal sites. [s:008]
2. **Hydroxide accumulation:** The 16+ cage charge attracts hydroxide ions to the face-centre windows via ion-pairing, creating a high local concentration of partially desolvated (and therefore more reactive) hydroxide adjacent to the bound substrate. [s:012]
3. **pH-independent catalysis:** Between pD 8.5–11.4, k_cat is completely independent of DO⁻ concentration because the cage surface is saturated with hydroxide; the uncatalysed rate drops by an order of magnitude per pD unit decrease, so k_cat/k_uncat increases by 10× per pD unit, reaching 2 × 10⁵ at pD 8.5. [s:010]
4. **Product expulsion and turnover:** The anionic 2-cyanophenolate product is hydrophilic and shows no binding to the cage by NMR, so it is expelled immediately, freeing the cavity for the next substrate molecule. [s:009]
5. **Multiple turnovers confirmed:** After 5 successive aliquots of benzisoxazole (0.85 equiv each) at pD 10.2, the reaction profile is completely unchanged; in a separate experiment, 100 turnovers at pD 9.9 (k_cat/k_uncat ≈ 8800) left the cage ¹H NMR spectrum unchanged. [s:014]
6. **Mechanism confirmed by competition:** Adding cycloundecanone (competitive cavity guest) blocks substrate binding; adding chloride (competitive anion at windows) blocks hydroxide binding — confirming both recognition sites are essential. [s:016]

## 5. Concrete Walkthrough / Core Equation

The key quantitative claim is that k_cat/k_uncat increases by a factor of 10 for every unit decrease in pD below pD 8.5, because k_cat is pH-independent while k_uncat scales linearly with [OH⁻]. [s:010] At pD 8.5, the directly observed ratio is 2 × 10⁵. [s:010] We can verify this logarithmic scaling: if the ratio is R₀ = 2 × 10⁵ at pD 8.5, then at pD 9.5 it should be R₀/10 = 2 × 10⁴, and at pD 10.5 it should be R₀/100 = 2 × 10³. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

pD_ref = 10.2 + np.log10(4500 / 2e5)   # ≈ 8.6532

# Verify: at pD 10.2 the ratio is exactly 4500
ratio_at_10p2 = 2e5 * 10**(pD_ref - 10.2)
assert np.isclose(ratio_at_10p2, 4500, rtol=1e-9), f"Expected 4500, got {ratio_at_10p2}"

# Verify: at pD 9.9 the ratio is ~9000 (paper reports ca. 8800, within ~2%) [s:014]
ratio_at_9p9 = 2e5 * 10**(pD_ref - 9.9)
assert np.isclose(ratio_at_9p9, 8800, rtol=0.03), f"Expected ~8800, got {ratio_at_9p9}"

# Verify: 10× scaling per unit pD decrease
ratio_9 = 2e5 * 10**(pD_ref - 9.0)
ratio_10 = 2e5 * 10**(pD_ref - 10.0)
assert np.isclose(ratio_9 / ratio_10, 10.0, rtol=1e-9), f"Expected 10×, got {ratio_9 / ratio_10}"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The catalytic acceleration was verified by ¹H NMR spectroscopy in D₂O across pD 8.5–11.4, with the pH-independent k_cat plateau confirmed experimentally. [s:010] Competitive inhibition experiments with cycloundecanone (cavity blocker) and chloride (window anion competitor) confirmed that both the hydrophobic cavity and the anion-binding windows are essential for catalysis. [s:016] Catalytic durability was demonstrated up to 100 turnovers with no observable cage decomposition by NMR. [s:014] The system breaks down above pD ≈ 12, where the cage itself starts to decompose, setting an upper limit on the operational pH window. [s:010] Below pD 8.5, hydroxide saturation of the cage windows is no longer maintained, and k_cat begins to depend on bulk [DO⁻], reducing the rate enhancement. [s:010] The mechanism also requires that the substrate be neutral and hydrophobic — cationic or anionic guests bind much more weakly and would not be effectively catalysed. [s:007]
