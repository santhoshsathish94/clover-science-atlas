---
schema_version: '2.1'
id: ARXIV-1311.0275
kind: solved_problem
title: Quantifying Coherence
year: 2014
streams:
- physics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 418517903ceaaca49ee0ee80992d1d29c2fce8beb0ceea604b9489ae72047490
raw_observation:
  what_was_getting_in_the_way: Coherence was studied through phase-space distributions and multi-point
    correlation functions that borrowed intuition from classical wave optics but never delivered a rigorous
    quantitative framework — there was no agreed-upon definition of which states count as "incoherent,"
    which operations are "free," or which functionals actually qualify as proper coherence measures [s:003].
  what_changed: 'The authors imported the resource-theory playbook that had already succeeded for entanglement:
    fix a reference basis, declare diagonal density matrices as the only "incoherent" (free) states, and
    restrict allowed operations to those whose Kraus operators map incoherent states back to incoherent
    states [s:008][s:009].'
  what_moved: Two functionals — the relative entropy of coherence and the l₁-norm of coherence — were
    proven to satisfy all three axioms (vanishing on incoherent states, monotonicity under incoherent
    operations, and convexity), while the squared Hilbert-Schmidt norm C_{l₂} was shown to violate monotonicity
    under selective measurements [s:007][s:026].
one_sentence_insight: By treating coherence as a resource defined by what incoherent operations cannot
  create, one can rigorously axiomatize which coherence quantifiers are valid and which are not.
the_trick: Fix a reference basis and declare all density matrices diagonal in that basis to be "incoherent"
  (free states). Then restrict the allowed operations to those whose Kraus operators map incoherent states
  back to incoherent states — this is the operational anchor that entanglement theory already had via
  LOCC. Finally, demand that any valid coherence measure be zero on incoherent states, monotone under
  these restricted operations, and convex under mixing; these three axioms immediately filter out invalid
  measures like C_{l₂} and validate C_{rel. ent.} and C_{l₁} [s:015][s:016][s:018].
counterfactual: Without the resource-theoretic constraint of monotonicity under incoherent operations,
  one might continue using C_{l₂} (sum of squared off-diagonal elements), which intuitively seems reasonable
  but provably increases under certain selective incoherent operations, making it an invalid coherence
  monotone [s:026].
enabling_conditions:
- Condition 1
- Condition 2
problem_structure:
  objects: Density matrices ρ̂ on a finite-dimensional Hilbert space, a fixed reference basis {|i⟩}, the
    set I of diagonal (incoherent) density matrices, quantum operations described by Kraus decompositions,
    and candidate coherence functionals C(ρ̂).
  unknown: Which functionals C(ρ̂) are valid coherence measures — i.e., which satisfy all three axioms
    (vanishing on incoherent states, monotonicity under incoherent operations, convexity) — and what closed-form
    expressions the valid measures admit.
  constraints: Free states are exactly the density matrices diagonal in the fixed basis. Free operations
    are those whose Kraus operators map diagonal states to diagonal states (K_n I K_n† ⊂ I). The Hilbert
    space is finite-dimensional. Monotonicity must hold under both type (A) non-selective and type (B)
    selective incoherent operations.
  objective: Identify and prove valid coherence monotones by filtering candidate functionals through three
    axioms, and establish closed-form expressions for the surviving measures (relative entropy of coherence
    and l₁-norm of coherence).
  regime: Finite-dimensional Hilbert space (dimension d). The asymptotic regime of infinitely many copies
    is conjectured but not yet proven. Infinite-dimensional extensions (e.g., bosonic modes) remain open.
  invariants: The set of incoherent states I is preserved under incoherent operations by definition. The
    maximally coherent state |Ψ_d⟩ serves as a universal unit from which all states are reachable via
    incoherent operations. The relative entropy of coherence is bounded above by log(d), achieved only
    by maximally coherent states.
failed_attempts:
- approach: Phase-space and multi-point correlation function approach to coherence
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The quantum theory of coherence formulated via phase-space distributions and multi-point
    correlation functions drew useful intuition from classical electromagnetic phenomena but never provided
    a rigorous and unambiguous quantitative framework — there was no operational anchor analogous to LOCC
    in entanglement theory to define which states and operations are "free," leaving all candidate measures
    unfalsifiable [s:003][s:004].
  span: s:003
- approach: Ad-hoc measures built from off-diagonal density matrix elements (e.g., C_{l₂})
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Various ad-hoc measures existed, typically built from off-diagonal elements of the density
    matrix and justified on physical intuition alone, but there was no criterion to determine whether
    a given functional was a proper coherence measure — without fixing free states and free operations,
    any candidate measure was unfalsifiable and could not be systematically validated or invalidated [s:005].
  span: s:005
- approach: Squared Hilbert-Schmidt norm C_{l₂} as a coherence measure
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: C_{l₂}, the sum of squared absolute values of all off-diagonal elements, intuitively
    seems like a reasonable coherence measure but provably violates monotonicity under selective incoherent
    operations — there exist explicit selective incoherent operations under which C_{l₂} increases, demonstrating
    that intuitive appeal is insufficient without axiomatic validation [s:026].
  span: s:026
operator_interface:
  requires:
  - A fixed reference basis on a finite-dimensional state space
  - A well-defined set of free (incoherent) states closed under the declared free operations
  - A candidate measure functional expressible as a distance or divergence from the free-state set
  produces:
  - Axiomatic pass/fail verdict on any candidate measure (monotonicity + convexity + vanishing on free
    states)
  - A maximally coherent reference state enabling deterministic preparation of any state via free operations
  - Closed-form valid coherence measures (relative entropy, l1-norm) with proven monotonicity guarantees
  conflicts_with:
  - Infinite-dimensional Hilbert spaces without energy constraints or Gaussian-state restrictions
  - Measures that violate monotonicity under selective (type-B) operations, e.g. squared Hilbert-Schmidt
    norm
operator_card:
  operator_class: problem_reduction_or_unified_interface
  formal_reduction_or_ir: true
  target_problem_or_ir: Reduces the ill-posed problem of validating arbitrary coherence-like measures
    to the well-developed resource theory of entanglement by importing its free-state/free-operation/monotonicity
    axiom schema
  abstract_form: 'Fix a reference basis, declare a subset of states as "free," restrict admissible operations
    to those preserving the free set, then impose monotonicity and convexity axioms on candidate measures
    — this simultaneously defines the resource and filters valid from invalid quantifiers.

    '
  before_state: 'A collection of ad-hoc candidate functionals on density-matrix-like objects, justified
    by physical intuition but lacking any criterion to distinguish proper measures from improper ones;
    no agreed definition of which states or operations are "free."

    '
  obstacle: 'Without a fixed operational constraint (free states + free operations), any candidate measure
    is unfalsifiable — one cannot systematically validate or invalidate a proposed quantifier, and intuitively
    plausible measures may provably violate monotonicity under physically allowed operations.

    '
  transformation: '(1) Fix a basis and define the free-state set as all diagonal density matrices in that
    basis. (2) Define free operations as those whose Kraus operators map free states to free states. (3)
    Impose three axioms on any candidate measure C: vanishing on free states (C1), monotonicity under
    free operations (C2), convexity (C3). (4) Validate measures by checking axiom satisfaction — contracting
    distances under CPTP maps guarantee C2; jointly convex distances guarantee C3.

    '
  invariant_exploited: 'The contraction property of quantum relative entropy under CPTP maps and its joint
    convexity; the triangle inequality of the l1 matrix norm — both are structural invariants of the free-operation
    set that survive regardless of dimension.

    '
  cost_paid: 'Requires fixing a specific reference basis (breaking basis-independent generality); finite-dimensional
    Hilbert space assumed; asymptotic interconversion theory (infinitely many copies) remains unproven;
    infinite-dimensional extension requires additional energy constraints.

    '
  preconditions:
  - A finite-dimensional Hilbert space with a chosen reference basis {|i⟩}
  - A well-defined notion of diagonal (free) density matrices in that basis
  - Kraus-operator formalism available to characterize free operations
  failure_modes:
  - Candidate measures that violate monotonicity under selective (type-B) operations are provably invalid
    (e.g., C_{l2})
  - Extension to infinite-dimensional systems (bosonic modes) breaks without additional energy constraints
    or Gaussian-state restrictions
  - Interconversion theory for finite copies of coherent states under free operations remains incomplete
    — no proven total order or catalysis characterization
sources:
- id: ARXIV-1311.0275
  title: Quantifying Coherence
  url: https://doi.org/10.1103/physrevlett.113.140401
solves:
- P-quantifying-coherence
uses:
- resource-theory-free-state-free-operation-axiomatization
- monotonicity-filtered-measure-validation
breaks_obstacle:
- no-rigorous-quantitative-framework-for-coherence
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a58d3466bc56
  domain_engineer:
    role: eng-04
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 60.66
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Coherence was studied via phase-space distributions and multi-point correlation functions, which related to classical wave mechanics but never provided a rigorous, unambiguous quantitative framework — no agreed-upon definition of which states are "incoherent," which operations are "incoherent," or which functionals actually qualify as proper measures [s:003].
- **What Changed:** The authors adopted the resource-theory viewpoint (already successful for entanglement) and fixed a reference basis, then defined incoherent states as density matrices diagonal in that basis and incoherent operations as those whose Kraus operators map incoherent states to incoherent states [s:008][s:009].
- **What Moved:** Two functionals — the relative entropy of coherence and the $l_1$-norm of coherence — were proven to satisfy all three defining conditions (vanishing on incoherent states, monotonicity under incoherent operations, and convexity), while the squared Hilbert-Schmidt norm $C_{l_2}$ was shown to violate monotonicity under selective measurements [s:007][s:026].
- **One-Sentence Insight:** By treating coherence as a resource analogous to entanglement — defined by what incoherent operations *cannot* create — one can rigorously axiomatize which coherence quantifiers are valid and which are not [s:004][s:005].
- **The Trick:** Fix a basis, declare diagonal states "incoherent," restrict operations to those preserving that set, then demand any measure be monotone under those operations and convex; this immediately filters out invalid measures like $C_{l_2}$ and validates $C_{\text{rel. ent.}}$ and $C_{l_1}$ [s:015][s:016][s:018].
- **Counterfactual:** Without the resource-theoretic constraint of monotonicity under incoherent operations, one might continue using $C_{l_2}$ (sum of squared off-diagonal elements), which intuitively seems reasonable but provably increases under certain selective incoherent operations, making it an invalid coherence monotone [s:026].

## 1. What Was the Problem?
Coherence sits at the heart of interference phenomena and underlies multi-particle interference, entanglement, and quantum information applications [s:002]. Yet despite its central role, there was no rigorous quantitative framework for measuring coherence — no agreed definition of what coherence *is* in a mathematically precise sense, and no principled way to decide which candidate measures are valid [s:003]. Various measures were in use, often simply functions of a density matrix's off-diagonal entries, justified principally on physical intuition rather than axiomatic grounds [s:005]. The urgency of fixing this was heightened by discussions about coherence in biological systems, which needed a more rigorous approach [s:003]. The problem was not merely academic: without a proper measure, one could not reliably compare states, track coherence under operations, or build a resource theory analogous to the well-developed theory of entanglement [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The quantum theory of coherence, formulated in terms of phase-space distributions and multi-point correlation functions, drew useful intuition from classical electromagnetic phenomena but never provided a rigorous and unambiguous quantitative framework [s:003]. The deeper bottleneck was structural: entanglement theory had succeeded because it identified a clear operational constraint — local operations and classical communication (LOCC) — that defined which states were "free" (separable) and which operations were "free" (LOCC), making entanglement a well-defined resource [s:004]. Coherence lacked an analogous operational anchor. Various ad-hoc measures existed, typically built from off-diagonal elements of the density matrix, but there was no criterion to determine whether a given functional was a *proper* coherence measure — one that, for instance, could never increase under physically allowed incoherent operations [s:005]. Without fixing the free states and free operations, any candidate measure was unfalsifiable and could not be systematically validated or invalidated.

## 3. What Solution Worked
The authors built a resource theory for coherence by three concrete moves [s:006]. First, they fixed a basis $\{|i\rangle\}$ and declared all density matrices diagonal in that basis to be **incoherent states**, forming the set $\mathcal{I}$ [s:008]. Second, they defined **incoherent operations** as quantum operations whose Kraus operators $\hat{K}_n$ satisfy $\hat{K}_n \mathcal{I} \hat{K}_n^\dagger \subset \mathcal{I}$, distinguishing type (A) operations (no sub-selection, all Kraus operators same dimension) from type (B) operations (selective, outcomes retained) [s:009][s:010][s:011]. Third, they identified the **maximally coherent state** $|\Psi_d\rangle = \frac{1}{\sqrt{d}}\sum_{i=1}^d |i\rangle$ as a unit of coherence, proving that every $d$-dimensional state can be prepared from it using only incoherent operations [s:013][s:034]. They then imposed three conditions on any coherence measure $C$: (C1) $C(\hat{\delta})=0$ for all incoherent states, (C2) monotonicity under incoherent operations (both types), and (C3) convexity under mixing [s:015][s:016][s:018]. Applying these filters, they proved the relative entropy of coherence $C_{\text{rel. ent.}}(\hat{\varrho}) = S(\hat{\varrho}_{\text{diag}}) - S(\hat{\varrho})$ and the $l_1$-norm of coherence $C_{l_1}(\hat{\varrho}) = \sum_{i \neq j}|\varrho_{i,j}|$ are valid measures, while $C_{l_2}$ (squared Hilbert-Schmidt norm of off-diagonals) fails monotonicity under selective operations [s:007][s:022][s:025][s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Fix the free states.** Choose a reference basis $\{|i\rangle\}_{i=1,\ldots,d}$; declare all diagonal density matrices incoherent, forming set $\mathcal{I}$ [s:008].
2. **Fix the free operations.** Require Kraus operators $\hat{K}_n$ to satisfy $\hat{K}_n \mathcal{I} \hat{K}_n^\dagger \subset \mathcal{I}$, ensuring no observer can conclude coherence was generated from nothing [s:009]. Split into type (A) (non-selective, same-dimension Kraus operators) and type (B) (selective, outcome-dependent) [s:010][s:011].
3. **Identify the unit.** Construct the maximally coherent state $|\Psi_d\rangle = \frac{1}{\sqrt{d}}\sum_i |i\rangle$ and prove via explicit Kraus operators that any $d$-dimensional state $\hat{\varrho}$ can be deterministically prepared from it using incoherent operations alone [s:013][s:034][s:035][s:036].
4. **Impose axioms on measures.** Require $C(\hat{\delta})=0$ for $\hat{\delta}\in\mathcal{I}$ (C1), monotonicity $C(\hat{\varrho})\geq C(\Phi_{\text{ICPTP}}(\hat{\varrho}))$ (C2a) and $C(\hat{\varrho})\geq\sum_n p_n C(\hat{\varrho}_n)$ (C2b), and convexity (C3) [s:015][s:016][s:018].
5. **Filter candidates via distance measures.** For any distance $\mathcal{D}$, define $C_\mathcal{D}(\hat{\varrho}) = \min_{\hat{\delta}\in\mathcal{I}} \mathcal{D}(\hat{\varrho},\hat{\delta})$; contracting $\mathcal{D}$ under CPTP maps guarantees (C2a), and jointly convex $\mathcal{D}$ guarantees (C3) [s:019][s:020][s:021].
6. **Validate relative entropy of coherence.** The quantum relative entropy is contracting under CPTP maps and jointly convex, so $C_{\text{rel. ent.}}$ satisfies (C2a) and (C3); monotonicity under selective measurements (C2b) is proven via the approach of entanglement theory [s:022]. It admits a closed form: $C_{\text{rel. ent.}}(\hat{\varrho}) = S(\hat{\varrho}_{\text{diag}}) - S(\hat{\varrho})$, bounded above by $\log(d)$ [s:007][s:023].
7. **Validate $l_1$-norm of coherence.** The $l_1$ matrix norm is a valid metric (giving C1' and C3 via triangle inequality), and (C2b) is shown directly, implying (C2a) [s:025].
8. **Invalidate $C_{l_2}$.** The squared Hilbert-Schmidt norm of off-diagonal elements fails (C2b): there exist selective incoherent operations under which $C_{l_2}$ increases, proving it is not a valid coherence monotone [s:026].

## 5. Concrete Walkthrough / Core Equation
Let us verify the closed-form expression for the relative entropy of coherence on a concrete qubit state. Consider the state $|\psi\rangle = \cos\theta|0\rangle + \sin\theta|1\rangle$, which has density matrix $\hat{\varrho} = |\psi\rangle\langle\psi|$. The diagonal part is $\hat{\varrho}_{\text{diag}} = \cos^2\theta|0\rangle\langle 0| + \sin^2\theta|1\rangle\langle 1|$. The relative entropy of coherence is $C_{\text{rel. ent.}} = S(\hat{\varrho}_{\text{diag}}) - S(\hat{\varrho})$. For a pure state, $S(\hat{\varrho}) = 0$, so $C_{\text{rel. ent.}} = S(\hat{\varrho}_{\text{diag}}) = -\cos^2\theta\log(\cos^2\theta) - \sin^2\theta\log(\sin^2\theta)$, which equals $-\frac{1}{2}[(1+\cos 2\theta)\log\frac{1+\cos 2\theta}{2} + (1-\cos 2\theta)\log\frac{1-\cos 2\theta}{2}]$. At $\theta = \pi/4$, this should equal $\log 2$ (the maximally coherent state bound) [s:023][d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Qubit pure state |psi> = cos(theta)|0> + sin(theta)|1>
theta = np.pi / 4
c, s = np.cos(theta), np.sin(theta)
rho = np.array([[c**2, c*s], [c*s, s**2]], dtype=float)

# Diagonal part
rho_diag = np.diag(np.diag(rho))

# Von Neumann entropy: S(rho) = -tr(rho log rho)
def vN_entropy(r):
    eigenvalues = np.linalg.eigvalsh(r)
    eigenvalues = eigenvalues[eigenvalues > 1e-12]  # discard zeros
    return -np.sum(eigenvalues * np.log2(eigenvalues))

S_rho = vN_entropy(rho)
S_rho_diag = vN_entropy(rho_diag)

# Relative entropy of coherence
C_rel = S_rho_diag - S_rho

# Verify: for maximally coherent state, C_rel = log2(d) = 1 for d=2
assert abs(S_rho) < 1e-10, f"Pure state entropy should be 0, got {S_rho}"
assert abs(C_rel - 1.0) < 1e-10, f"Max coherence should be log2(2)=1, got {C_rel}"
print(f"S(rho)={S_rho:.6f}, S(rho_diag)={S_rho_diag:.6f}, C_rel={C_rel:.6f}")
```

## 6. Verification & Where It Breaks
The framework's validity rests on three pillars, each verified within the paper. The relative entropy of coherence satisfies all three conditions (C1, C2a, C2b, C3) because the quantum relative entropy is contracting under CPTP maps and jointly convex, with (C2b) proven via the entanglement-theory approach [s:022]. The $l_1$-norm satisfies (C1'), (C3) via the triangle inequality, and (C2b) is shown directly in Appendix F [s:025]. The critical negative result is that $C_{l_2}$ — the sum of squared absolute values of all off-diagonal elements — violates (C2b): there exist selective incoherent operations under which $C_{l_2}$ increases, demonstrating that intuitive appeal is insufficient without axiomatic validation [s:026]. The framework assumes a finite-dimensional Hilbert space; extending to infinite-dimensional systems (e.g., quantum optics with bosonic modes) remains an open challenge requiring energy constraints or restrictions to special state classes like Gaussian states [s:032]. The interconversion theory for finite copies of coherent states under incoherent operations is also incomplete — whether a total order exists or whether catalysis phenomena occur remains open [s:028]. The asymptotic regime (infinitely many copies) is expected to yield a unique measure (the relative entropy of coherence) by analogy with entanglement theory, but this has not yet been proven [s:029].
