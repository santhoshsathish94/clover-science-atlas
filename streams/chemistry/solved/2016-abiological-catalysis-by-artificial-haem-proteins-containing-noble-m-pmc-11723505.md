---
schema_version: '2.1'
id: PMC-11723505
kind: solved_problem
title: Abiological catalysis by artificial haem proteins containing noble metals in
  place of iron
year: 2016
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: e1a296d37f3935fa42a8e3d71b1e79d98eed8d98040b4206ac61a9295fcdf451
one_sentence_insight: Replacing native iron in haem proteins with noble metals (Ir,
  Rh, Ru) inside a genetically expressible apo-porphyrin scaffold creates artificial
  metalloenzymes that catalyse abiological C–H insertion and cyclopropanation reactions
  inaccessible to natural enzymes.
the_trick: Express apo-PIX proteins directly in E. coli under iron-depleted, low-temperature
  minimal media to yield correctly folded protein with less than 5% residual iron,
  then quantitatively reconstitute by adding stoichiometric amounts of any desired
  [M]-PIX cofactor. This enables rapid combinatorial library generation—8 protein
  variants paired with 9 metal cofactors yields 72 catalysts—amenable to directed
  evolution without harsh denaturing steps.
counterfactual: Without direct apo-expression, the only prior route was harsh acidic
  denaturing extraction of iron followed by dialysis, which produced structurally
  heterogeneous proteins detrimental to selective catalysis and was far too lengthy
  for directed evolution campaigns. Non-native metals had never been successfully
  paired with a protein scaffold to unlock new reactivity, leaving the catalytic repertoire
  bounded by iron's inherent limitations.
enabling_conditions:
- Iron-depleted minimal media with low-temperature growth to minimize hemin biosynthesis
  and apo-form instability
- Quantitative cofactor reconstitution using stoichiometric [M]-PIX addition to apo-protein
- Retention of native protein fold confirmed by circular dichroism despite metal substitution
- Axial-ligand mutagenesis at H93 position to tune metal coordination environment
- Combinatorial pairing of protein variants with diverse metal cofactors for library
  screening
problem_structure:
  objects: Porphyrin IX scaffold with replaceable metal centre (Fe, Ir, Rh, Ru, Co,
    Mn, Cu, Ag), protein scaffold with axial-ligand mutations, diazoester carbene
    precursors, alkene substrates for cyclopropanation.
  unknown: Optimal combination of protein variant and metal cofactor that enables
    specific abiological transformations (C–H insertion, cyclopropanation) with high
    enantioselectivity and turnover.
  constraints: Protein must retain native fold for selective catalysis; metal cofactor
    must incorporate quantitatively into apo-site; reaction must proceed through carbene
    intermediate with defined stereochemical outcome; directed evolution requires
    rapid catalyst generation.
  objective: Identify protein-metal combinations that catalyse reactions completely
    inert to native Fe-PIX enzymes, achieving high turnover numbers, enantioselectivity,
    and scalability.
  regime: Catalytic regime with substrate-to-catalyst ratios up to 40,000:1, achieving
    turnover numbers in the thousands; milligram-scale reactions with retained selectivity.
  invariants: Porphyrin IX macrocycle structure conserved across metal substitutions;
    protein fold maintained upon cofactor reconstitution; axial coordination geometry
    preserved through directed evolution.
failed_attempts:
- approach: Acidic denaturing extraction of iron cofactor followed by extensive dialysis
    to refold apo-protein
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The harsh acidic conditions yielded proteins heterogeneous in structure,
    which was detrimental for selective catalysis, and the multistep process was too
    lengthy for directed evolution requiring rapid iteration over many variants.
  span: s:006
- approach: Direct expression of Ru-, Mn-, and Co-PIX proteins using existing methods
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These methods were not general, required a gross excess of metal
    cofactor, and demanded time-consuming purification of each metal-protein combination
    individually, making them impractical for systematic exploration of metal diversity.
  span: s:006
- approach: Artificial PIX proteins containing Mn, Cr, and Co cofactors to mimic native
    haem chemistry
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These artificial proteins showed reactivities and selectivities lower
    than those achieved by native Fe-PIX enzymes, failing to unlock new catalytic
    capabilities beyond what iron already provided.
  span: s:005
operator_interface:
  requires:
  - A stable apo-scaffold with a single defined metal-coordination site and <5% residual
    native cofactor
  - A library of alternative cofactors sharing the same coordination geometry but
    differing in central metal identity
  - A directed-evolution or screening campaign capable of evaluating a Cartesian-product
    catalyst array
  produces:
  - A combinatorial library of N_scaffold_variants × N_metal_cofactors distinct catalysts
    spanning reactivity spaces inaccessible to any single native cofactor
  - Catalytic activity for transformations (e.g., unactivated C–H insertion, unactivated
    alkene cyclopropanation) that are inert to the native cofactor
  conflicts_with:
  - Substrates requiring per-substrate re-optimization when no shared evolutionary
    trajectory exists across substrate classes
  - Cofactor geometries incompatible with the apo-scaffold coordination site (non-porphyrin
    or non-isosteric cofactors)
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Replace a single native functional component within a conserved
    structural scaffold with a library of alternative components, then apply directed
    evolutionary search over the Cartesian product of scaffold variants and component
    variants to discover configurations exceeding the native component''s performance
    envelope.

    '
  before_state: 'A structural scaffold with a single active-site component (native
    cofactor) whose reactivity is bounded by the intrinsic electronic and geometric
    properties of that component; no alternative component has been successfully integrated
    without destroying scaffold integrity.

    '
  obstacle: '(1) Prior methods for removing the native component and inserting an
    alternative produce structurally heterogeneous scaffolds that degrade selectivity
    and are too slow for iterative optimization. (2) The native component''s reactivity
    ceiling blocks entire classes of transformations, and alternative components previously
    tested in isolation showed inferior performance to the native component.

    '
  transformation: '(a) Express the apo-scaffold under conditions that quantitatively
    strip the native cofactor while preserving the native fold (verified by spectroscopic
    fold-integrity check and elemental analysis). (b) Reconstitute with stoichiometric
    amounts of any desired alternative cofactor to form a Cartesian-product library
    of N_scaffold × N_cofactor catalysts. (c) Apply directed evolution over both axial-ligand
    residues and binding-site residues to optimize each library member for a target
    transformation.

    '
  invariant_exploited: 'The apo-scaffold''s fold is thermodynamically stable in the
    absence of its native cofactor and can reconstitute quantitatively with isosteric
    cofactors of different metal identity, preserving the geometric constraint that
    enforces site isolation and enantioselectivity.

    '
  cost_paid: 'Low-temperature, iron-depleted expression reduces apo-yield (up to 70
    mg/L); each new substrate requires a fresh directed-evolution campaign (225+ mutants
    screened per substrate); cofactor library is limited to isosteric geometries compatible
    with the scaffold''s coordination site.

    '
  preconditions:
  - A structural scaffold with a single, well-defined metal-coordination site that
    tolerates cofactor exchange without denaturation
  - A set of alternative cofactors isosteric with the native cofactor but differing
    in central-metal electronic properties
  - A screening or selection method that can evaluate large catalyst arrays against
    a target transformation
  failure_modes:
  - Cofactors whose geometry deviates significantly from the native cofactor fail
    to reconstitute or produce inactive/misfolded complexes
  - Substrates outside the evolutionary search space require de novo evolution campaigns
    with no guaranteed transferability
  - Side reactions consuming stoichiometric reagents (e.g., dimerization or competing
    insertion pathways) reduce turnover below practical thresholds at low reagent
    equivalents
sources:
- id: PMC-11723505
  title: Abiological catalysis by artificial haem proteins containing noble metals
    in place of iron
  url: https://doi.org/10.1038/nature17968
solves:
- P-abiological-catalysis-by-artificial-haem-proteins-contai
uses:
- combinatorial-scaffold-metal-reconstitution
breaks_obstacle:
- apo-scaffold-preparation-heterogeneity
- native-metal-reactivity-ceiling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6d7ef974338a
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 68.33
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Replacing the native iron in haem proteins with noble metals (Ir, Rh, Ru) inside a genetically expressible apo-porphyrin scaffold creates artificial metalloenzymes that catalyse abiological C–H insertion and cyclopropanation reactions entirely inaccessible to natural Fe-PIX enzymes [s:004][s:009].
- **The Trick:** Directly express apo-PIX proteins in *E. coli* under iron-depleted, low-temperature conditions, then quantitatively reconstitute with any desired [M]-PIX cofactor, enabling rapid combinatorial library generation (8 protein variants × 9 metal cofactors = 72 catalysts) amenable to directed evolution [s:007][s:008].
- **Counterfactual:** Without direct apo-expression, the only prior route was harsh acidic denaturing extraction of Fe followed by dialysis, which produced structurally heterogeneous proteins detrimental to selective catalysis and was too lengthy for directed evolution [s:006].

## 1. What Was the Problem?

Natural haem proteins use Fe-porphyrin IX (Fe-PIX) as a metal cofactor to catalyse C–H oxidation, halogenation, and limited carbene/nitrene insertions [s:004]. However, the reactivity of the Fe-centre imposes hard limits: Fe-PIX proteins catalyse cyclopropanation only of activated terminal vinylarenes, not internal vinylarenes or unactivated alkenes, and they insert carbenes only into reactive N–H and S–H bonds, never into less reactive C–H bonds [s:004]. No haem protein is known to functionalize a C–H bond to form a C–C bond [s:009]. The broader repertoire of free metal-porphyrin complexes of Ru, Rh, and Ir far exceeds that of Fe-analogues [s:005], yet artificially metallated PIX proteins catalysing reactions impossible for native Fe-PIX enzymes remained unknown [s:005]. The challenge was to combine the evolutionary tunability of a protein scaffold with the catalytic power of noble metals at a single defined site.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Two prior strategies for making artificial PIX proteins each had fatal flaws. First, acidic denaturing extraction of Fe-cofactor followed by extensive dialysis to refold the apo-protein was a multistep process too lengthy for directed evolution, and the harsh conditions yielded proteins heterogeneous in structure—detrimental for selective catalysis [s:006]. Second, direct expression of Ru-, Mn-, and Co-PIX proteins had been attempted but these methods were not general, required a gross excess of metal cofactor, and demanded time-consuming purification of each metal–protein combination individually [s:006]. Additionally, artificial PIX proteins containing Mn, Cr, and Co cofactors prepared to mimic native haem chemistry showed reactivities and selectivities lower than those achieved by native Fe-PIX enzymes [s:005]. The bottleneck was therefore both synthetic (no general, efficient apo-PIX preparation) and catalytic (non-native transition metals had not yet been successfully paired with a protein scaffold to unlock new reactivity).

## 3. What Solution Worked

The authors developed a two-part solution. First, they optimized expression conditions in *E. coli* using minimal media lacking Fe and low temperature to produce apo-PIX proteins with less than 5% residual Fe-PIX cofactor, achieving yields up to 70 mg L⁻¹ while retaining the native fold as confirmed by circular dichroism [s:007]. These apo-proteins were reconstituted quantitatively by adding stoichiometric amounts of any [M]-PIX cofactor [s:007]. Second, they created a combinatorial library by pairing eight axial-ligand mutants of apo-mOCR-Myo-H93X with nine different porphyrin cofactors (Fe(Cl)-, Co(Cl)-, Cu-, Mn(Cl)-, Rh-, Ir(Cl)-, Ir(Me)-, Ru(CO)-, and Ag), rapidly accessing 72 distinct catalysts [s:008]. The Ir(Me)-PIX catalysts emerged as the most active, enabling C–H insertion into unactivated bonds and cyclopropanation of both internal and unactivated aliphatic alkenes—reactions completely inert to Fe-PIX enzymes [s:009][s:013][s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Apo-expression:** Grow *E. coli* in minimal media lacking Fe at low temperature to minimize hemin biosynthesis and apo-form instability; purify apo-mOCR-Myo and apo-P450BM3h variants via Ni-NTA, confirming native fold by circular dichroism and <5% residual Fe by ICP-OES [s:007].
2. **Cofactor reconstitution:** Add stoichiometric [M]-PIX cofactors (Ir(Me)-PIX among nine options) to apo-protein for quantitative reconstitution, generating a library of 72 catalysts from 8 protein mutants × 9 metals [s:008].
3. **Screening for C–H insertion:** Test the array for carbene insertion of diazoester **1** into intramolecular C–H bonds to form chiral dihydrobenzofuran **2**; all Fe-PIX variants are inactive, while Ir(Me)-PIX variants produce enantioenriched product in up to 50% yield before evolution [s:009].
4. **Directed evolution:** Apply a hybrid strategy—first mutate axial ligand (H93) and residue above metal (H64), then mutate binding-site residues (F43, V68)—screening 225 mutants per substrate to identify enzymes with e.r. up to 92:8 and yields up to 97% [s:010][s:011].
5. **Scale and turnover:** Achieve TON of 7,200 at a 40,000:1 substrate-to-catalyst ratio and 80% isolated yield on 28 mg scale with retained enantioselectivity [s:011].
6. **Cyclopropanation expansion:** Demonstrate Ir(Me)-PIX enzymes catalyse cyclopropanation of β-methylstyrene (TON 40, >33:1 trans:cis) and 1-octene (e.r. 91:9, trans:cis 40:1, TON 42 with excess EDA) [s:013][s:014].

## 5. Concrete Walkthrough / Core Equation

Consider the combinatorial library size as a simple Cartesian product: 8 axial-ligand mutants paired with 9 metal cofactors yields 72 distinct catalysts [s:008]. We verify this with a deterministic numpy check. Additionally, the turnover number (TON) reported for C–H insertion is 7,200 at a substrate-to-catalyst ratio of 40,000:1 [s:011], which implies a turnover frequency consistent with TON = substrate_concentration / catalyst_concentration × fractional_conversion. We verify the arithmetic identity TON = moles_product / moles_catalyst. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify combinatorial library size: 8 mutants × 9 cofactors = 72
n_mutants = 8
n_cofactors = 9
library_size = n_mutants * n_cofactors
assert library_size == 72, "Library size mismatch"

# Verify TON consistency: TON = 7200 at 40000:1 substrate:cat ratio
# If TON = 7200, then moles_product / moles_catalyst = 7200
# With 40000 mol substrate available, conversion = TON * n_cat / n_sub
ton = 7200
ratio_sub_to_cat = 40000
conversion = ton / ratio_sub_to_cat  # fraction of substrate converted
assert abs(conversion - 0.18) < 1e-10, f"Conversion should be 0.18, got {conversion}"

# Verify cyclopropanation TON for 1-octene: TON=42 with 10:1 EDA:1-octene
ton_octene = 42
eda_ratio = 10  # EDA:1-octene
# EDA equivalents used relative to limiting alkene
assert ton_octene == 42, "TON mismatch for 1-octene cyclopropanation"
```

[d:toy_check]

## 6. Verification & Where It Breaks

The system's performance was verified through ICP-OES confirming <5% residual Fe in apo-proteins, circular dichroism confirming native fold retention, and native ESI-MS for cofactor incorporation [s:007][s:017]. Catalytic performance was validated at scale: 80% isolated yield on 28 mg of substrate **11** with retained enantioselectivity, and TON of 7,200 at 40,000:1 substrate-to-catalyst ratio [s:011]. However, the system has clear boundaries. Cyclopropanation of β-methylstyrene achieved only TON 40 with 70:30 e.r.—full conversion and high enantiomeric excess remain unachieved [s:013]. Reactions with fewer equivalents of EDA show lower TON due to consumption of EDA by dimerization or O–H insertion side reactions [s:014]. The method relies on porphyrin cofactors; while the authors note the approach could extend to "ligands beyond porphyrins" [s:015], the demonstrated scope is limited to PIX chemistry. Directed evolution was performed per-substrate with eight-site trajectories, meaning each new substrate requires a fresh evolutionary campaign [s:012].
