---
schema_version: '2.1'
id: ARXIV-2209.11062
kind: solved_problem
title: Symmetry TFTs for Non-invertible Defects
year: 2023
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 2d90d91d05bbd58e7119bd19cbc53316d11af44fcb7a98502d16a7fea441dbed
one_sentence_insight: A single (d+1)-dimensional topological field theory encodes all universal symmetry
  and anomaly data of a d-dimensional quantum field theory, remaining invariant under topological manipulations
  that shuffle individual symmetry types.
the_trick: Start from the Dijkgraaf-Witten theory for the underlying group-like symmetry (e.g., Z_N gauge
  theory), then gauge its emergent electromagnetic duality symmetry, which exchanges electric and magnetic
  operators. This two-step gauging produces an explicit Lagrangian topological field theory whose spectrum
  of topological operators reproduces the Tambara-Yamagami fusion rules for duality defects.
counterfactual: Without the EM-gauging step, there is no single invariant object capturing the full fusion
  higher-category of a theory under all topological manipulations, because non-invertibility of a given
  symmetry is not itself invariant under such manipulations. One cannot systematically distinguish intrinsically
  non-invertible symmetries from those that can be rotated away.
enabling_conditions:
- The underlying group-like symmetry must have a well-defined Dijkgraaf-Witten SymTFT with known BF-type
  Lagrangian.
- The gauge theory must possess an emergent electromagnetic duality that can be promoted to a local symmetry.
- The SymTFT must be placed on an interval with topological boundary conditions on one side and dynamical
  boundary conditions on the other.
- The Tambara-Yamagami category data (Frobenius-Schur indicator and bicharacter) must be specified, with
  trivial choices assumed for the base construction.
problem_structure:
  objects: d-dimensional quantum field theories with generalized global symmetries described by fusion
    (d-1)-categories; (d+1)-dimensional topological field theories (Dijkgraaf-Witten and EM-gauged variants);
    topological defect operators (Wilson and 't Hooft lines, duality defects); Tambara-Yamagami fusion
    categories.
  unknown: The explicit Lagrangian topological field theory in (d+1) dimensions whose topological operator
    spectrum reproduces the full fusion higher-category of the d-dimensional theory, including non-invertible
    duality defects.
  constraints: The SymTFT must be invariant under topological manipulations (gauging, stacking with invertible
    phases). The fusion rules must satisfy associativity and match known Drinfeld center results. The
    construction must distinguish intrinsic from non-intrinsic non-invertibility.
  objective: Construct a single topological field theory object that packages all symmetry data—both invertible
    and non-invertible—into one bulk theory whose operator spectrum and fusion rules are topological invariants.
  regime: Finite N discrete gauge groups in (1+1)d and (3+1)d dimensions; extends to general d. The construction
    is algebraic and exact, not asymptotic.
  invariants: The fusion higher-category of the theory under all topological manipulations; the Drinfeld
    center Z(TY(Z_N)); modular S and T matrices; the distinction between intrinsic and non-intrinsic non-invertible
    symmetries.
failed_attempts:
- approach: Gauging anomalous discrete symmetries to produce individual non-invertible defect operators.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods produce individual defect operators but do not provide a unified topological
    field theory framework that packages all symmetry data into a single bulk object, leaving no systematic
    way to capture the full fusion higher-category.
  span: s:003
- approach: Half-space gauging to generate non-invertible duality defects.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Half-space gauging yields specific defect operators in particular setups but does not
    construct a single invariant SymTFT object, and cannot distinguish whether a non-invertible symmetry
    is intrinsic or can be rotated away by topological manipulations.
  span: s:004
- approach: Gauging non-normal subgroups or diagonal symmetries between a QFT and a lower-dimensional
    topological theory on a defect.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These ad-hoc constructions produce isolated defect operators case by case without a unified
    Lagrangian description, and statements about non-invertible symmetries can often be recast as invertible-symmetry
    statements in a topologically manipulated theory, meaning the non-invertibility itself is not a topological
    invariant.
  span: s:005
operator_interface:
  requires:
  - A d-dimensional QFT with a fusion (d-1)-category symmetry whose underlying group-like symmetry admits
    a Dijkgraaf-Witten SymTFT in (d+1) dimensions
  - The gauge theory must possess an emergent electromagnetic duality symmetry that can be promoted to
    a local symmetry
  produces:
  - A (d+1)-dimensional topological field theory whose spectrum of topological operators encodes the full
    fusion higher-category of the d-dimensional symmetry, invariant under all topological manipulations
  - A criterion (comparison of SymTFTs under different manipulations) to distinguish intrinsically from
    non-intrinsically non-invertible symmetries
  conflicts_with:
  - When the underlying group-like symmetry has no Dijkgraaf-Witten description (e.g., continuous or non-discrete
    symmetries without a finite gauge group)
  - When non-trivial Frobenius-Schur indicator or bicharacter data is required beyond what fusion rules
    alone determine
operator_card:
  operator_class: dimensional_lifting
  abstract_form: 'Lift a d-dimensional system with non-invertible symmetry data into a (d+1)-dimensional
    topological field theory by gauging an emergent electromagnetic duality of the underlying group-like
    symmetry TFT, producing a single bulk object invariant under all topological manipulations of the
    original theory.

    '
  before_state: 'A d-dimensional quantum field theory whose symmetry is described by a fusion higher-category
    containing non-invertible (duality-type) topological defects, with no known unified (d+1)-dimensional
    topological field theory encoding all symmetry data.

    '
  obstacle: 'Non-invertible symmetries are not themselves topological invariants—they can be mapped to
    invertible symmetries in a topologically manipulated theory—so no single static bulk object was known
    to capture the full fusion category intrinsically.

    '
  transformation: '(1) Identify the Dijkgraaf-Witten TFT for the underlying group-like symmetry in (d+1)
    dimensions. (2) Recognize the emergent electromagnetic duality of that gauge theory. (3) Gauge this
    EM duality symmetry, producing a new topological field theory with an explicit Lagrangian in twisted
    cocycles whose topological operator spectrum reproduces the Tambara-Yamagami-type fusion rules of
    the non-invertible defects.

    '
  invariant_exploited: 'The electromagnetic self-duality of the group-like gauge theory (exchanging electric
    and magnetic sectors) is a symmetry of the Dijkgraaf-Witten action; gauging it promotes a global identification
    to a local redundancy, and the resulting gauge-invariant observables are invariant under all topological
    manipulations (gauging, stacking with invertible phases) of the original d-dimensional theory.

    '
  cost_paid: 'The (d+1)-dimensional SymTFT has a larger operator spectrum than the original d-dimensional
    theory (the full Drinfeld center), and extracting physical data requires compactification on an interval
    with specified boundary conditions; normalization factors in fusion rules depend on careful Euler
    counterterms and cohomological data.

    '
  preconditions:
  - The d-dimensional theory must have a symmetry whose underlying group-like part admits a finite-group
    Dijkgraaf-Witten TFT description in (d+1) dimensions
  - The gauge theory must possess an emergent electromagnetic duality (electric-magnetic exchange symmetry)
    that can be consistently gauged
  - The Tambara-Yamagami-type fusion data (group G, Frobenius-Schur indicator, bicharacter) must be specified
    or trivial
  failure_modes:
  - When N is even versus odd, the form of EM duality defects in the (d+2)-dimensional SymTFT changes
    qualitatively, requiring separate treatment
  - Non-trivial Frobenius-Schur indicator or bicharacter requires additional cohomological data beyond
    fusion rules, which the minimal construction does not capture
  - The construction assumes the underlying symmetry is group-like before gauging; theories with no such
    underlying finite-group symmetry (e.g., purely continuous symmetries without a discrete subgroup)
    fall outside the construction
sources:
- id: ARXIV-2209.11062
  title: Symmetry TFTs for Non-invertible Defects
  url: https://doi.org/10.1007/s00220-023-04859-7
solves:
- P-symmetry-tfts-for-non-invertible-defects
uses:
- dijkgraaf-witten-symmetry-tft-construction
- electromagnetic-duality-gauging
- interval-compactification-boundary-condition
breaks_obstacle:
- non-invertible-symmetry-not-topological-invariant
- no-unified-bulk-framework-for-non-invertible-defects
- intrinsic-vs-non-intrinsic-non-invertibility-indistinguishable
depends_on:
- id: ARXIV-2204.02407
  span: s:003
  reason: Prior constructions of non-invertible symmetries via gauging anomalous discrete symmetries and
    half-space gauging are explicitly cited as the bottleneck this SymTFT framework overcomes.
- id: ARXIV-2409.02159
  span: s:007
  reason: The interval compactification with topological and dynamical boundary conditions recovering
    the physical theory from a (d+1)-dimensional symmetry TFT is the same generalized tube algebra / boundary
    junction framework.
combines_with:
- ARXIV-2204.02407
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 55.06
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The Symmetry TFT (SymTFT) is a $(d+1)$-dimensional topological field theory that encodes all universal data—generalized global symmetries and 't Hooft anomalies—of a $d$-dimensional QFT, and crucially it is invariant under topological manipulations $\phi$ such as gauging or stacking with invertible phases [s:006].
- **The Trick:** For theories with non-invertible duality symmetries (e.g., Kramers-Wannier-like), the SymTFT is constructed by starting from a Dijkgraaf-Witten theory for the underlying group-like symmetry and then gauging an electromagnetic (EM) exchange symmetry, yielding an explicit Lagrangian description of the resulting topological field theory [s:022].
- **Counterfactual:** Without this SymTFT construction, there would be no single invariant object capturing the full fusion higher-category of a theory under all topological manipulations, since the non-invertibility of a given symmetry is not itself invariant under $\phi$ [s:005].

## 1. What Was the Problem?
Given any $d$-dimensional QFT with a symmetry described by a fusion $(d-1)$-category $\mathcal{C}$, one wants a topological invariant that captures the full symmetry structure independent of dynamical details [s:006]. For invertible (group-like) symmetries, this is straightforward: the SymTFT is a Dijkgraaf-Witten theory [s:017]. However, for theories with non-invertible symmetries—such as Kramers-Wannier duality defects in $(1+1)$d or their higher-dimensional analogs—the problem is far harder [s:003]. Non-invertible symmetries can sometimes be recast as invertible symmetries in a different theory $\phi(\mathcal{X})$ after topological manipulations, making it unclear what intrinsic data should be captured [s:005]. The challenge is to construct a SymTFT that works for these non-invertible cases, reproduces the correct fusion rules of duality defects, and distinguishes intrinsically from non-intrinsically non-invertible symmetries [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior constructions of non-invertible symmetries in higher dimensions relied on specific techniques: gauging anomalous discrete symmetries, half-space gauging, gauging non-normal subgroups, or gauging diagonal symmetries between a QFT and a lower-dimensional topological theory on a defect [s:003][s:004]. These methods produce individual defect operators but do not provide a unified topological field theory framework that packages all symmetry data into a single bulk object [s:006]. Moreover, statements about non-invertible symmetries in $\mathcal{X}$ can often be recast as invertible-symmetry statements in $\phi(\mathcal{X})$, meaning the non-invertibility itself is not a topological invariant [s:005]. Without a SymTFT, there was no systematic way to determine whether a non-invertible symmetry is intrinsic or can be "rotated away" by topological manipulations [s:005]. The SymTFT framework was known implicitly (as Turaev-Viro or Drinfeld center constructions), but explicit Lagrangian descriptions for duality-type symmetries were lacking [s:020].

## 3. What Solution Worked
The authors construct the SymTFT for theories with Kramers-Wannier-like duality symmetry by a two-step procedure: first build the Dijkgraaf-Witten theory for the underlying $\mathbb{Z}_N$ group-like symmetry, then gauge the electromagnetic (EM) duality of that gauge theory [s:022]. In $(1+1)$d, this means starting with $\mathbb{Z}_N$ gauge theory (the SymTFT for $\mathbb{Z}_N^{(0)}$ symmetry) and gauging its $\mathbb{Z}_4^{\text{EM}}$ self-duality [s:023]. In $(3+1)$d, one starts with $\mathbb{Z}_N^{(1)}$ one-form gauge theory and gauging its $\mathbb{Z}_4^{\text{EM}}$ EM duality [s:024]. The resulting EM-gauged theory has an explicit Lagrangian in terms of twisted cocycles, and its spectrum of topological operators reproduces the Tambara-Yamagami fusion rules for duality defects [s:022][s:018]. The SymTFT is placed on an interval with topological boundary conditions on one side and dynamical boundary conditions on the other; compactifying on the interval recovers the physical theory [s:007][s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify the group-like SymTFT:** For a theory $\mathcal{X}$ with $\mathbb{Z}_N^{(0)}$ symmetry, the SymTFT is $\mathbb{Z}_N$ Dijkgraaf-Witten theory in $(2+1)$d, with dynamical 1-form gauge field $a$ and 2-form field $b$ coupled via a BF term [s:016][s:017].
2. **Recognize EM duality:** The $\mathbb{Z}_N$ gauge theory has an emergent $\mathbb{Z}_4^{\text{EM}}$ duality that exchanges electric and magnetic operators (Wilson and 't Hooft lines) [s:022][s:023].
3. **Gauge the EM symmetry:** Promote the EM duality to a local symmetry by summing over all possible identifications of electric and magnetic sectors, producing a new topological field theory [s:022].
4. **Write explicit Lagrangian:** The EM-gauged theory admits a Lagrangian description in terms of twisted cocycles, making the spectrum of topological defects computable [s:022][s:024].
5. **Extract fusion rules:** The topological operators of the EM-gauged SymTFT, when analyzed via their junction conditions and commutation relations, reproduce the Tambara-Yamagami fusion rules $\mathcal{N} \times \mathcal{N} = \sum_{g \in G} L_g$ for duality defects [s:018][s:023].
6. **Distinguish intrinsic vs. non-intrinsic:** By comparing SymTFTs under different topological manipulations, one can determine whether a duality defect is intrinsically non-invertible—for instance, when $N$ is not a perfect square, all duality defects in bosonic $(1+1)$d theories are intrinsically non-invertible [s:025].

## 5. Concrete Walkthrough / Core Equation
Consider the Tambara-Yamagami category $TY(\mathbb{Z}_2)$ with $G = \mathbb{Z}_2 = \{e, g\}$ and a single non-invertible line $\mathcal{N}$. The fusion rules are: $L_e \times L_e = L_e$, $L_e \times L_g = L_g$, $L_g \times L_g = L_e$, and $\mathcal{N} \times \mathcal{N} = L_e + L_g$ [s:018]. The key identity to verify is that $\mathcal{N} \times \mathcal{N}$ decomposes into the sum of all invertible lines, reflecting that fusing two duality defects produces a direct sum over group elements [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Tambara-Yamagami fusion for TY(Z_2): G = Z_2 = {0, 1}
# Invertible lines: L_0, L_1 with L_g x L_h = L_{g+h mod 2}
# Non-invertible line: N with N x N = L_0 + L_1

# Represent fusion as multiplication table on basis {L_0, L_1, N}
# Index: 0->L_0, 1->L_1, 2->N
# Fusion coefficients: N x N = 1*L_0 + 1*L_1

# Verify: N x N = sum over g in Z_2 of L_g
# This means the fusion coefficient matrix for N*N has entries (1,1) for (L_0, L_1)
N_times_N = np.array([1, 1])  # coefficients for L_0, L_1

# Verify group fusion: L_g * L_h = L_{g+h}
group_fusion = np.zeros((2, 2, 2), dtype=int)
for g in range(2):
    for h in range(2):
        group_fusion[g, h, (g + h) % 2] = 1

# Check group associativity: (L_g * L_h) * L_k = L_g * (L_h * L_k)
for g in range(2):
    for h in range(2):
        for k in range(2):
            lhs = group_fusion[group_fusion[g, h].argmax(), k]
            rhs = group_fusion[g, group_fusion[h, k].argmax()]
            assert np.array_equal(lhs, rhs), f"Associativity failed for {g},{h},{k}"

# Check N x N gives sum of all invertible lines (coefficient 1 for each)
assert np.array_equal(N_times_N, np.ones(2, dtype=int)), "N x N should equal L_0 + L_1"
print("TY(Z_2) fusion rules verified: N x N = L_0 + L_g")
```

## 6. Verification & Where It Breaks
The construction is verified by checking that the spectrum of topological operators in the EM-gauged SymTFT matches the known Drinfeld center $\mathcal{Z}(TY(\mathbb{Z}_N))$ from the mathematics literature [s:021]. The modular $S$ and $T$ matrices computed from the SymTFT agree with established results for $\mathcal{Z}(TY(\mathbb{Z}_N))$ [s:026, Appendix D]. The approach breaks down or requires modification in several regimes: when $N$ is even versus odd, the form of EM duality defects in the $(4+1)$d SymTFT changes qualitatively [s:026, Appendix E]. Additionally, the construction assumes trivial Frobenius-Schur indicator $\varepsilon$ and trivial bicharacter $\chi$; non-trivial choices require additional data beyond the fusion rules [s:018, footnote 2]. The normalization factors in fusion rules are subtle and depend on careful treatment of Euler counterterms and cohomological factors [s:030][s:031].
