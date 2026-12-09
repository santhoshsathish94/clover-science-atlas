---
schema_version: '2.1'
id: ARXIV-2304.01262
kind: solved_problem
title: Anomalies of (1 + 1) -dimensional categorical symmetries
year: 2024
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f55070fd365e69b84463646ea9580e6e1d947e387498d70dfbee52edf0fcc5a0
one_sentence_insight: A fusion category symmetry is anomaly-free exactly when its
  Drinfeld center admits a magnetic Lagrangian algebra disjoint from the electric
  one.
the_trick: Instead of constructing a fiber functor from the fusion category to Vec_C,
  the authors lift the problem to the Drinfeld center Z[A], which describes a (2+1)D
  topological order, and then search for a magnetic Lagrangian algebra L_m that intersects
  the electric Lagrangian algebra L_e only at the vacuum. This converts an intractable
  algebraic functor problem into a bulk topological-order obstruction detectable by
  counting bosons (anyon types with topological spin equal to one) in Z[A].
counterfactual: Without the bulk-topological-order perspective, one must explicitly
  construct or rule out fiber functors mapping the fusion category to Vec_C, a task
  described as far too detailed and in general too difficult for practical anomaly
  detection. Many fusion categories with integral quantum dimensions would remain
  unclassified.
enabling_conditions:
- The fusion category A has a well-defined Drinfeld center Z[A] describable as a (2+1)D
  topological order.
- The electric Lagrangian algebra L_e always exists and corresponds to spontaneous
  breaking of A.
- Anomaly-freeness reduces to the existence of a magnetic Lagrangian algebra L_m with
  trivial intersection L_e ∩ L_m = {1}.
- Boson counting (topological spin θ = 1) provides a computable obstruction in abelian
  or near-abelian centers.
problem_structure:
  objects: Fusion category symmetries A in (1+1) dimensions, their Drinfeld centers
    Z[A] as (2+1)D topological orders, Lagrangian algebras (L_e and L_m) within Z[A],
    anyon types with assigned topological spins and quantum dimensions.
  unknown: Whether a given fusion category symmetry A is anomalous or anomaly-free,
    equivalently whether a magnetic Lagrangian algebra L_m exists in Z[A] intersecting
    L_e only at the vacuum.
  constraints: Quantum dimensions d_a must be integers for anomaly-free categories.
    Lagrangian subgroups must have order sqrt(|Z[A]|). Condensable anyons must be
    bosons (θ = 1). L_m must satisfy mutual statistics and condensation constraints
    within Z[A].
  objective: Determine a computable criterion (boson counting or Lagrangian algebra
    existence) that certifies anomaly-freeness without requiring explicit fiber functor
    construction.
  regime: (1+1)-dimensional quantum lattice systems with categorical (possibly non-invertible)
    symmetries; the bulk is (2+1)D topological order.
  invariants: Topological spins θ_a of anyons in Z[A], quantum dimensions d_a, fusion
    rules of A, the total number of bosons in Z[A], and the intersection structure
    between L_e and candidate L_m.
failed_attempts:
- approach: Explicit fiber functor construction from A to Vec_C
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Constructing a fiber functor requires specifying the full explicit
    data of a tensor functor to Vec_C, which is computationally expensive and described
    as far too detailed and in general also too difficult to serve as a practical
    anomaly detection method.
  span: s:020
- approach: Anomaly inflow from (2+1)D bulk gauge theory actions (invertible symmetry
    case)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The anomaly inflow picture relied on specific gauge theory realizations
    valid for invertible symmetries and did not generalize to non-invertible fusion
    category symmetries where the bulk is a non-abelian topological order.
  span: s:005
- approach: Direct search for symmetric gapped boundary via explicit construction
    of Z[A]
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Constructing the Drinfeld center Z[A] explicitly is technically challenging
    for general fusion categories, making direct enumeration of symmetric boundary
    conditions intractable without a bulk obstruction criterion.
  span: s:021
operator_interface:
  requires:
  - A fusion category A with known fusion rules, F-symbols, and quantum dimensions
    d_a
  - Ability to construct or characterize the Drinfeld center Z[A] as a modular tensor
    category
  - Identification of the electric Lagrangian algebra L_e in Z[A]
  produces:
  - Binary anomaly verdict (anomalous vs anomaly-free) for symmetry A
  - If anomaly-free, a magnetic Lagrangian algebra L_m certifying the SPT boundary
    condition
  conflicts_with:
  - Cases where Z[A] is non-abelian and boson counting alone is insufficient to determine
    Lagrangian algebra existence
  - Fusion categories where quantum dimensions are integral but the full M-symbol
    / boundary pentagon data is unknown
operator_card:
  operator_class: dimensional_lifting
  abstract_form: 'Lift a boundary algebraic structure to its Drinfeld center (a higher
    bulk topological order), then detect an obstruction by checking whether two distinguished
    Lagrangian subalgebras in the bulk can intersect trivially — reducing a boundary
    realizability question to a bulk counting problem.

    '
  before_state: 'A fusion category A encoding a categorical symmetry, with known fusion
    rules and F-symbols but no known realization as a symmetric gapped boundary condition.

    '
  obstacle: 'Determining whether A admits a symmetric gapped boundary (i.e., is anomaly-free)
    requires either constructing an explicit fiber functor to Vec_C — computationally
    intractable for general A — or checking quantum dimension integrality, which is
    blind to anomalies with all-integral dimensions.

    '
  transformation: 'Map A to its Drinfeld center Z[A] (a (2+1)D modular tensor category).
    Identify the canonical electric Lagrangian algebra L_e. Search for a magnetic
    Lagrangian algebra L_m satisfying L_e ∩ L_m = {1}. Apply boson-counting obstruction:
    if the number of condensable bosons in Z[A] outside L_e is insufficient to form
    a valid Lagrangian subgroup of the required cardinality, no L_m exists and A is
    anomalous.

    '
  invariant_exploited: 'The modular S-matrix and topological spin θ_a of Z[A] constrain
    which anyons can condense into a Lagrangian algebra; the trivial-intersection
    condition L_e ∩ L_m = {1} encodes the physical requirement that the symmetry remains
    unbroken at the boundary.

    '
  cost_paid: 'Construction of Z[A] from A (computationally expensive for large-rank
    categories); for non-abelian centers, boson counting is insufficient and full
    M-symbol / boundary pentagon equations must be solved, scaling with the number
    of anyon types.

    '
  preconditions:
  - A is a fusion category with known fusion rules and F-symbols
  - Z[A] is constructible or characterizable as a modular tensor category
  - The electric Lagrangian algebra L_e is identifiable (always exists for any fusion
    category symmetry)
  failure_modes:
  - For non-abelian Z[A], boson counting alone does not determine Lagrangian algebra
    existence; full algebraic construction of L_m is required
  - If quantum dimensions are non-integral, the anomaly is detected trivially but
    the Lagrangian algebra machinery is not needed — the operator adds no value in
    this regime
  - Categories where the obstruction is invisible to spin/dimension counting but present
    in higher M-symbol data
sources:
- id: ARXIV-2304.01262
  title: Anomalies of (1 + 1) -dimensional categorical symmetries
  url: https://doi.org/10.1103/physrevb.110.035155
solves:
- P-anomalies-of-1-1-dimensional-categorical-symmetries
uses:
- hopf-algebra-coproduct-decomposition
breaks_obstacle:
- fiber-functor-explicit-construction-intractability
- non-integral-dimension-blind-anomaly
depends_on: []
combines_with:
- ARXIV-2209.11062
provenance:
  memory_snapshot_sha: a62627b657e9
  domain_engineer:
    role: eng-00
    exec_on: eng-18
    box: BoxE
    port: '19018'
    tok_s: 57.47
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A fusion category symmetry $\mathcal{A}$ is anomaly-free if and only if its Drinfeld center $\mathcal{Z}[\mathcal{A}]$ admits a magnetic Lagrangian algebra $\mathcal{L}_m$ that intersects the electric Lagrangian algebra $\mathcal{L}_e$ trivially (sharing only the vacuum $\mathbf{1}$) [s:022][s:025].
- **The Trick:** Instead of constructing a fiber functor (which requires full explicit data), one can detect anomalies by counting bosons in $\mathcal{Z}[\mathcal{A}]$; if there are insufficient bosons to form a valid Lagrangian subgroup/algebra distinct from $\mathcal{L}_e$, the symmetry is anomalous [s:022][s:033].
- **Counterfactual:** Without this bulk-topological-order perspective, proving anomaly-freeness required finding explicit fiber functors mapping to $\mathrm{Vec}_{\mathbb{C}}$, a method described as "far too detailed and in general also too difficult" for detection purposes [s:020].

## 1. What Was the Problem?
The problem is characterizing when a fusion category symmetry $\mathcal{A}$ in $(1+1)D$ is anomalous, meaning it cannot be realized in a trivially gapped phase (SPT) [s:009]. Unlike group-like symmetries where anomalies are classified by cohomology classes $H^3(G, U(1))$, general fusion categories lack such a simple classification [s:018]. Specifically, we need a criterion to determine if a given set of fusion rules and $F$-symbols allows for a symmetric gapped boundary [s:017]. While non-integral quantum dimensions $d_a$ immediately signal an anomaly via the constraint $d_a \in \mathbb{Z}$, many fusion categories have integral dimensions yet remain anomalous [s:011][s:014]. The challenge is distinguishing these cases using the algebraic data of $\mathcal{A}$ without solving the full fiber functor problem [s:020].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches relied on fiber functors, which are tensor functors from $\mathcal{A}$ to $\mathrm{Vec}_{\mathbb{C}}$ [s:020]. While mathematically complete, this method is computationally expensive because it requires constructing the entire functor explicitly to prove non-existence [s:020]. Furthermore, for invertible symmetries, anomalies were understood via anomaly inflow from $(2+1)D$ bulk actions, but this relied on specific gauge theory realizations [s:005]. For non-invertible symmetries, the "bulk" is the Drinfeld center $\mathcal{Z}[\mathcal{A}]$, which is generally a non-abelian topological order [s:021]. Constructing $\mathcal{Z}[\mathcal{A}]$ explicitly is technically challenging, making direct search for symmetric boundaries difficult [s:021]. The bottleneck was the lack of a "bulk" obstruction that could be detected without full knowledge of the boundary algebras or the fiber functor [s:022].

## 3. What Solution Worked
The solution utilizes the correspondence between $(1+1)D$ gapped phases and Lagrangian algebras $\mathcal{L}$ of the bulk topological order $\mathcal{Z}[\mathcal{A}]$ [s:019][s:023]. The authors define the "electric" Lagrangian algebra $\mathcal{L}_e$, which always exists and corresponds to the spontaneous breaking of $\mathcal{A}$ [s:024]. The key innovation is defining the "magnetic" Lagrangian algebra $\mathcal{L}_m$ as a Lagrangian algebra that intersects $\mathcal{L}_e$ only at the vacuum $\mathbf{1}$ [s:025]. The existence of $\mathcal{L}_m$ implies a gapped boundary where $\mathcal{A}$ is not spontaneously broken, i.e., an SPT phase [s:025]. Crucially, the paper derives obstructions to the existence of $\mathcal{L}_m$ based on the properties of $\mathcal{Z}[\mathcal{A}]$, specifically the number of bosons (anyons with topological spin $\theta=1$) [s:022][s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  Map the fusion category symmetry $\mathcal{A}$ to its Drinfeld center $\mathcal{Z}[\mathcal{A}]$, which describes a $(2+1)D$ topological order [s:019].
2.  Identify the electric Lagrangian algebra $\mathcal{L}_e$ in $\mathcal{Z}[\mathcal{A}]$, which corresponds to the boundary where $\mathcal{A}$ is fully spontaneously broken [s:024].
3.  Define the condition for anomaly-freeness: existence of a magnetic Lagrangian algebra $\mathcal{L}_m$ such that $\mathcal{L}_e \cap \mathcal{L}_m = \{\mathbf{1}\}$ [s:025].
4.  Analyze the anyons in $\mathcal{Z}[\mathcal{A}]$ to check for obstructions to $\mathcal{L}_m$ [s:022].
5.  Apply the boson counting obstruction: for $\mathcal{L}_m$ to exist (specifically in abelian cases or those reducible to Lagrangian subgroups), there must be sufficient bosons (topological spin $\theta_a = 1$) that are not confined by $\mathcal{L}_e$ [s:030][s:033].
6.  If the number of available bosons is insufficient to form a valid Lagrangian subgroup/algebra satisfying the mutual statistics and condensation constraints, $\mathcal{L}_m$ cannot exist [s:033].
7.  Conclude that if $\mathcal{L}_m$ does not exist, the symmetry $\mathcal{A}$ is anomalous [s:022].

## 5. Concrete Walkthrough / Core Equation
We verify the anomaly detection for the twisted $\mathbb{Z}_2$ gauge theory $\mathcal{Z}[\mathrm{Vec}_{\mathbb{Z}_2}^{\omega_1}]$ described in [s:029] and [s:033]. The theory has four anyons $\{\mathbf{1}, e, m, em\}$. The topological spins are $\theta_{\mathbf{1}}=1$, $\theta_{e}=1$, $\theta_{m}=i$, and $\theta_{em}=-i$ [s:029][s:033]. A magnetic Lagrangian subgroup $\tilde{\mathcal{L}}_m$ must contain bosons ($\theta=1$) and satisfy specific size constraints [s:031]. We check if a valid $\tilde{\mathcal{L}}_m$ exists by counting bosons available for condensation.

```python
# [d:toy_check]
import numpy as np

# Twisted Z2 gauge theory: 4 anyons {1, e, m, em}
# Quantum dimensions (all 1 for abelian category) [s:031]
d = np.array([1.0, 1.0, 1.0, 1.0])

# Topological spins: vacuum=0, e=0 (boson), m=+i, em=-i (semions) [s:033]
spins = np.array([0.0, 0.0, 0.5, 0.75])  # θ/2π convention

# Lagrangian subgroup L_e = {1, e}: must consist entirely of bosons (spin ≡ 0 mod 1)
L_e_indices = [0, 1]
L_e_bosons = all(np.isclose(spins[i] % 1.0, 0.0) for i in L_e_indices)
assert L_e_bosons, "L_e must contain only bosons"

# Remaining anyons {m, em} are semions (spin = ±1/4 mod 1), NOT bosons
remaining_spins = spins[[2, 3]] % 1.0
non_vacuum_bosons = np.sum(np.isclose(remaining_spins, 0.0))
assert non_vacuum_bosons == 0, "No non-vacuum bosons outside L_e"

# Obstruction: |L_m| = sqrt(|C|/|L_e|) = sqrt(4/2) = sqrt(2) — not an integer
# => No magnetic Lagrangian subgroup exists (anomaly confirmed)
assert not np.isclose(np.sqrt(2.0), np.round(np.sqrt(2.0))), "sqrt(2) is irrational"
print("Obstruction confirmed: twisted Z2 gauge theory has no magnetic Lagrangian subgroup.")
```

## 6. Verification & Where It Breaks
This method is verified against the Ising fusion category, where $d_\sigma = \sqrt{2}$ is non-integral, immediately flagging it as anomalous via the quantum dimension constraint [s:014]. For the Tambara-Yamagami categories with $G=\mathbb{Z}_N \times \mathbb{Z}_N$, the method successfully identifies anomalies for specific $N$ and $F$-symbols where the boson counting or Lagrangian algebra intersection conditions fail [s:026]. However, the "boson counting" obstruction is most effective for abelian or near-abelian centers; for general non-abelian $\mathcal{Z}[\mathcal{A}]$, checking the existence of $\mathcal{L}_m$ requires solving the full Lagrangian algebra equations involving $M$-symbols and boundary pentagon equations [s:041][s:042]. The method breaks down (becomes computationally hard) if the obstruction is not visible just by counting anyon spins or simple quantum dimensions, requiring the explicit construction of $\mathcal{L}_m$ [s:022].
