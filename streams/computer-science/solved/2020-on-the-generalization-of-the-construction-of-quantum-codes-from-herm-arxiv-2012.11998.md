---
schema_version: '2.1'
id: ARXIV-2012.11998
kind: solved_problem
title: On the generalization of the construction of quantum codes from Hermitian self-orthogonal codes
year: 2020
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 2465041a0568a0d197aadbe4a9e7252fb9c4578f0dd9ebcbf026986ae7a6fc89
raw_observation:
  what_was_getting_in_the_way: The standard construction of stabilizer quantum codes from Hermitian self-orthogonal
    classical codes was restricted to codes over $\mathbb{F}_{q^2}$, leaving the richer structure of codes
    over larger extension fields $\mathbb{F}_{q^{2m}}$ for $m > 1$ completely unexploited [s:005][s:006].
  what_changed: The authors recognized that Theorem 1.1 is actually a special case of a more general result
    (Theorem 1.2) that works for codes over $\mathbb{F}_{q^{2m}}$, yielding $[[mn, mn-2mk, \geq d^{\perp_h}]]_q$
    codes [s:006][s:011]. They combined Theorem 1.2 with Theorem 2.2, which provides a systematic method
    to construct Hermitian self-orthogonal codes over $\mathbb{F}_{Q}$ for $Q = e^2$ [s:007][s:013].
  what_moved: By combining Theorem 1.2 with Theorem 2.2, they produced 91 new binary quantum code records
    and improved parameters for $q$-ary codes over $\mathbb{F}_4, \mathbb{F}_5, \mathbb{F}_7, \mathbb{F}_8,
    \mathbb{F}_9$ [s:008][s:021][s:024].
one_sentence_insight: A forgotten lemma allowing field-extension lifting from $\mathbb{F}_{q^{2m}}$ to
  $\mathbb{F}_q$ was the missing key to 91 new binary quantum code records.
the_trick: Decompose the code length $n$ in base $e = q^m$ as $n = ae + b$, then construct Hermitian self-orthogonal
  codes over $\mathbb{F}_{e^2}$ with controlled dimension $k \leq K_n$ (determined by $a, b, e$), and
  lift to $q$-ary codes via field extension [s:014][s:015]. The field extension multiplies the quantum
  code length by $m$ while preserving the minimum distance, turning the same classical construction into
  strictly longer quantum codes.
counterfactual: Without recognizing that $m > 1$ extensions yield longer quantum codes, researchers would
  have remained confined to $q^2$-ary constructions, missing 91 binary records and substantial improvements
  in non-binary parameters [s:008][s:021]. The entire family of longer codes obtainable from the same
  Hermitian self-orthogonal constructions over larger base fields would remain undiscovered.
enabling_conditions:
- Lemma 76 in reference [28] must exist and be recognized as applicable to the Hermitian self-orthogonal
  code construction pipeline [s:012]
- Theorem 2.2 must provide a constructive method for Hermitian self-orthogonal codes over $\mathbb{F}_{e^2}$
  with controlled dimension bound $K_n$ [s:013][s:014]
- The code length $n$ must satisfy $2 \leq n \leq Q = e^2$ for the decomposition $n = ae + b$ to be valid
  [s:013][s:014]
- Propagation rules (lengthening and subcode-construction) must be available to further expand the code
  family [s:008][s:019]
problem_structure:
  objects: Hermitian self-orthogonal classical codes over finite fields $\mathbb{F}_{q^{2m}}$, stabilizer
    quantum codes $[[n, k, d]]_q$, and field extension maps between $\mathbb{F}_{q^{2m}}$ and $\mathbb{F}_q$.
  unknown: Optimal quantum code parameters $[[n, k, d]]_q$ (length, logical qubit count, minimum distance)
    achievable from Hermitian self-orthogonal codes over extension fields.
  constraints: Code length $n$ must satisfy $2 \leq n \leq Q = e^2$ where $e = q^m$. Dimension bound $K_n$
    depends on the decomposition $n = ae + b$ and the relationship between $a, b, e$. The Hermitian self-orthogonality
    condition must hold over $\mathbb{F}_{e^2}$.
  objective: Maximize the number of logical qubits $k$ and minimum distance $d$ of the resulting quantum
    code $[[mn, mn-2mk, \geq k+1]]_q$ for given $n, q, m$.
  regime: Finite-field quantum coding regime where code lengths range from small ($n \leq e$) to moderate
    ($n \leq e^2$), with field extension parameter $m \geq 1$ controlling the lift from $q^{2m}$-ary to
    $q$-ary codes.
  invariants: The minimum distance $d = k + 1$ of the dual Hermitian hull is preserved under field extension
    lifting. The ratio of quantum dimension to length $k/n$ scales consistently under the $m$-fold extension.
failed_attempts:
- approach: Restricting all constructions to codes over $\mathbb{F}_{q^2}$ (the $m = 1$ case of Theorem
    1.1)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work focused exclusively on $m = 1$, producing quantum codes of length $n$ from
    $\mathbb{F}_{q^2}$ codes, and never applied the field extension lifting in Lemma 76 of reference [28]
    which would have yielded longer codes over $\mathbb{F}_q$ [s:005][s:011][s:012].
  span: s:006
- approach: Independently proving a special case for $m = 2^{\ell-1}$ without recognizing the full generality
    of Lemma 76
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The authors' first version proved only a special case for $m = 2^{\ell-1}$ and missed
    the full generalization because they were unaware of Lemma 76 in reference [28], which a reviewer
    later pointed out [s:012].
  span: s:012
operator_interface:
  requires:
  - A classical linear code over an extension field F_{q^{2m}} with m >= 1 that is Hermitian self-orthogonal
  - Code length n satisfying n <= Q = e^2 where e = q^m, enabling base-e decomposition
  - A constructive method (e.g., Theorem 2.2 / [27, Thm 2.5]) to produce Hermitian self-orthogonal codes
    with controlled dimension k <= K_n
  produces:
  - A stabilizer quantum code [[mn, mn-2mk, >= k+1]]_q over the base field F_q, with length scaled by
    m
  - A family of quantum codes parameterized by the choice of extension degree m and dimension k within
    the bound K_n
  conflicts_with:
  - When m is large relative to n, the constraint n <= e^2 = q^{2m} becomes vacuous or the base-e decomposition
    n = ae + b degenerates (a=0), yielding weaker dimension bounds K_n
  - When the Hermitian self-orthogonality condition cannot be satisfied for the chosen (n, k) pair over
    F_{e^2}, no code exists to lift
operator_card:
  operator_class: dimensional_lifting
  abstract_form: 'A structure defined over an extension field F_{q^{2m}} is lifted to a structure over
    the base field F_q by exploiting the field tower F_q ⊂ F_{q^m} ⊂ F_{q^{2m}}, scaling the length by
    m and preserving the orthogonality-derived distance guarantee.

    '
  before_state: 'A classical linear code of length n over F_{q^{2m}} that is self-orthogonal under a conjugate-symmetric
    (Hermitian) inner product, with known dimension k and dual distance d^{⊥_h}. The construction pipeline
    is restricted to m = 1 (codes over F_{q^2}), leaving all m > 1 extensions unexploited.

    '
  obstacle: 'The lifting from extension-field codes to base-field quantum codes was known only for m =
    1; the general m > 1 case existed in the literature (Lemma 76 of [28]) but was completely unnoticed,
    so researchers systematically missed longer codes obtainable from the same orthogonality constructions
    over larger fields.

    '
  transformation: '(1) Decompose target length n in base e = q^m as n = ae + b. (2) Compute dimension
    bound K_n from (a, b, e). (3) Construct a Hermitian self-orthogonal [n, k]_{e^2} code for each k <=
    K_n. (4) Apply field-extension lifting: view the e^2-ary code as an (mn)-length q-ary code, yielding
    [[mn, mn-2mk, >= k+1]]_q. (5) Apply propagation rules (lengthening, subcode construction) to expand
    the family.

    '
  invariant_exploited: 'Hermitian self-orthogonality is preserved under field restriction: if C ⊆ C^{⊥_h}
    over F_{q^{2m}}, then viewing C as a code over F_q via the field tower preserves the symplectic (stabilizer)
    orthogonality needed for quantum code construction. The key algebraic identity is that the conjugate-symmetric
    inner product over F_{q^{2m}}/F_{q^m} induces a valid symplectic form over F_{q^m}/F_q, enabling the
    length-multiplying lift.

    '
  cost_paid: 'The quantum code length scales as mn rather than n, so the rate (k_logical/n_physical) may
    degrade for large m. The dimension bound K_n depends non-trivially on the decomposition (a, b, e),
    and for certain (a, b) regimes the bound is smaller than the naive floor(n/2). Optimization over the
    extension degree m is non-trivial and problem-dependent.

    '
  preconditions:
  - A constructive method exists to produce Hermitian self-orthogonal codes over F_{e^2} with controlled
    dimension k for given length n
  - The code length n satisfies 2 <= n <= e^2 where e = q^m
  - The base-e decomposition n = ae + b is well-defined with 0 <= b < e
  failure_modes:
  - When m is large and n is small, the constraint n <= e^2 is easily satisfied but the base-e decomposition
    yields a = 0, collapsing K_n to floor(n/2) and losing the advantage of the larger field
  - When no Hermitian self-orthogonal code of the desired dimension k exists over F_{e^2} for the given
    length n, the pipeline has no input to lift
  - The optimization over m (choosing which extension field to use) is non-trivial; different m values
    can yield incomparable parameter trade-offs, and no single m dominates universally [s:026]
sources:
- id: ARXIV-2012.11998
  title: On the generalization of the construction of quantum codes from Hermitian self-orthogonal codes
  url: https://arxiv.org/abs/2012.11998
solves:
- P-on-the-generalization-of-the-construction-of-quantum-cod
uses:
- hermitian-self-orthogonality-to-stabilizer-correspondence
- field-extension-lifting-for-stabilizer-codes
- constructive-hermitian-self-orthogonal-code-design
breaks_obstacle:
- field-restriction-barrier-in-hermitian-self-orthogonal-code-construction
depends_on: []
combines_with:
- W2162938940
provenance:
  memory_snapshot_sha: f7f77bc1dede
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 66.43
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The standard construction of stabilizer quantum codes from Hermitian self-orthogonal classical codes was restricted to codes over $\mathbb{F}_{q^2}$, leaving the richer structure of codes over larger extension fields $\mathbb{F}_{q^{2m}}$ for $m > 1$ completely unexploited [s:005][s:006].
- **What Changed:** The authors recognized that Theorem 1.1 (constructing $[[n, n-2k, \geq d^{\perp_h}]]_q$ codes from Hermitian self-orthogonal $[n,k]_{q^2}$ codes) is actually a special case of a more general result (Theorem 1.2) that works for codes over $\mathbb{F}_{q^{2m}}$, yielding $[[mn, mn-2mk, \geq d^{\perp_h}]]_q$ codes [s:006][s:011].
- **What Moved:** By combining Theorem 1.2 with Theorem 2.2 (which provides a systematic method to construct Hermitian self-orthogonal codes over $\mathbb{F}_{Q}$ for $Q = e^2$), they produced 91 new binary quantum code records and improved parameters for $q$-ary codes over $\mathbb{F}_4, \mathbb{F}_5, \mathbb{F}_7, \mathbb{F}_8, \mathbb{F}_9$ [s:008][s:021][s:024].
- **One-Sentence Insight:** The bottleneck was not the existence of the generalization but its complete absence from the literature—researchers had overlooked Lemma 76 in [28] which allows field extension lifting [s:012].
- **The Trick:** Decompose the code length $n$ in base $e = q^m$ as $n = ae + b$, then construct Hermitian self-orthogonal codes over $\mathbb{F}_{e^2}$ with controlled dimension $k \leq K_n$ (determined by $a, b, e$), and lift to $q$-ary codes via field extension [s:014][s:015].
- **Counterfactual:** Without recognizing that $m > 1$ extensions yield longer quantum codes, researchers would have remained confined to $q^2$-ary constructions, missing 91 binary records and substantial improvements in non-binary parameters [s:008][s:021].

## 1. What Was the Problem?

Quantum error-correcting codes (QECCs) protect quantum information from noise and decoherence, which is critical because quantum information cannot be cloned but can still be corrected [s:002]. Stabilizer quantum codes are the most widely used class, characterized by parameters $[[n, k, d]]_q$ where $n$ is length, $k$ is the number of logical qubits, and $d$ is the minimum distance [s:003]. The challenge is constructing QECCs with good parameters—high dimension $k$ and large minimum distance $d$ for given length $n$ [s:002].

The standard approach constructs stabilizer codes from Hermitian self-orthogonal classical codes over $\mathbb{F}_{q^2}$: if $C$ is a $[n, k]_{q^2}$ code self-orthogonal under the Hermitian inner product, then an $[[n, n-2k, \geq d^{\perp_h}]]_q$ quantum code exists [s:005][s:009]. This result (Theorem 1.1) has been extensively used, but it restricts the field to $\mathbb{F}_{q^2}$, leaving open whether codes over larger extensions $\mathbb{F}_{q^{2m}}$ could yield better quantum codes [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not theoretical but practical: the generalization to $\mathbb{F}_{q^{2m}}$ codes (Theorem 1.2) had been stated in Lemma 76 of reference [28] but went completely unnoticed by researchers [s:006][s:012]. The authors learned of this lemma only after a reviewer pointed it out following their first version, where they had independently proved a special case for $m = 2^{\ell-1}$ [s:012].

Prior work focused exclusively on $m = 1$ (codes over $\mathbb{F}_{q^2}$), producing quantum codes of length $n$ [s:005]. The field extension lifting in Lemma 76—which states that an $((n, K, d))_{q^m}$ stabilizer code implies an $((mn, K, \geq d))_q$ stabilizer code—was simply not applied [s:011]. This meant researchers were systematically missing longer quantum codes obtainable from the same Hermitian self-orthogonal constructions, just over larger base fields [s:012].

## 3. What Solution Worked

The authors combined two theorems: Theorem 1.2 (field extension lifting from $\mathbb{F}_{q^{2m}}$ to $\mathbb{F}_q$) and Theorem 2.2 (a constructive method for Hermitian self-orthogonal codes over $\mathbb{F}_{Q}$ where $Q = e^2$) [s:007][s:013]. Theorem 2.2, derived from [27, Theorem 2.5], provides a systematic way to build Hermitian self-orthogonal codes with controlled parameters [s:013][s:014].

The procedure: given $e = q^m$ and code length $n$ with $2 \leq n \leq Q = e^2$, decompose $n = ae + b$ where $0 \leq a, b < e$, then compute a bound $K_n$ on the code dimension [s:014]. For each $1 \leq k \leq K_n$, Theorem 2.2 guarantees a $[n, k]_Q$ Hermitian self-orthogonal code with $d(\mathcal{C}^{\perp_h}) = k + 1$ [s:015]. Applying Theorem 1.2 lifts this to an $[[mn, mn - 2mk, \geq k+1]]_q$ quantum code [s:011][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Decompose length in base $e$:** Write $n = ae + b$ where $e = q^m$ and $0 \leq b < e$ [s:014]. This decomposition determines how to partition $n$ into blocks for constructing the Hermitian self-orthogonal code.

2. **Compute dimension bound $K_n$:** Set $K_n = \lfloor e/2 \rfloor$ if $b = 0$, $K_n = \lfloor n/2 \rfloor$ if $a = 0$, $K_n = \lfloor (e-1)/2 \rfloor$ if $a \neq 0, b \neq 0, a+b \geq e$, otherwise use a more complex formula [s:014]. This bound controls the maximum dimension of the self-orthogonal code.

3. **Construct Hermitian self-orthogonal code:** For each $1 \leq k \leq K_n$, Theorem 2.2 provides a $[n, k]_Q$ code $\mathcal{C}$ over $\mathbb{F}_Q = \mathbb{F}_{e^2}$ that is Hermitian self-orthogonal with $d(\mathcal{C}^{\perp_h}) = k + 1$ [s:015]. The construction partitions $n$ into parts $n_1, \ldots, n_t$ with $2 \leq n_i \leq e$ and applies [27, Theorem 2.5] [s:013].

4. **Lift to $q$-ary quantum code:** Apply Theorem 1.2: the $[n, k]_{q^{2m}}$ Hermitian self-orthogonal code yields an $[[mn, mn - 2mk, \geq k+1]]_q$ stabilizer quantum code [s:011][s:018]. The length multiplies by $m$ because we're viewing the $q^{2m}$-ary code as a $q$-ary code of length $mn$ [s:011].

5. **Apply propagation rules:** Use lengthening ($[[n, k, d]]_q \to [[n+1, k, \geq d]]_q$) and subcode-construction ($[[n, k, d]]_q \to [[n, k-1, d]]_q$) to generate additional codes [s:008][s:019]. These rules preserve or improve parameters while expanding the code family.

## 5. Concrete Walkthrough / Core Equation

Let's trace the binary code construction from [s:018]: set $e = 16$, so $Q = 256 = 16^2$. Pick $n = 63$, which satisfies $2 \leq 63 \leq 256$. Decompose $63 = 3 \cdot 16 + 15$, so $a = 3, b = 15$ [s:018]. Since $a + b = 18 \geq 16 = e$, we have $K_{63} = \lfloor 15/2 \rfloor = 7$ [s:018]. Choose $k = 6$ (within the bound), giving a $[63, 6]_{256}$ Hermitian self-orthogonal code with $d(\mathcal{C}^{\perp_h}) = 7$ [s:018].

Now set $q = 2, m = 4$, so $Q = q^{2m} = 2^8 = 256$ [s:018]. Applying Theorem 1.2, the quantum code has parameters $[[mn, mn - 2mk, \geq k+1]]_q = [[252, 204, \geq 7]]_2$ [s:018]. This is a record binary quantum code [s:018].

```python
# [d:toy_check]
import numpy as np

# Verify the parameter calculation for [[252, 204, >=7]]_2
e = 16
Q = e**2  # 256
n = 63
a, b = 3, 15  # n = a*e + b
assert n == a * e + b, "Decomposition check"

# Compute K_n
assert a + b >= e, "Condition for K_n formula"
K_n = (e - 1) // 2  # floor((e-1)/2) = 7
assert K_n == 7, "K_n calculation"

# Choose k = 6
k = 6
assert k <= K_n, "k within bound"

# Quantum code parameters
q, m = 2, 4
assert Q == q**(2*m), "Field size consistency"

n_quantum = m * n
k_quantum = n_quantum - 2 * m * k
d_quantum = k + 1

assert n_quantum == 252, "Length calculation"
assert k_quantum == 204, "Dimension calculation"
assert d_quantum == 7, "Minimum distance"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The authors verified their constructions by comparing against existing literature: 91 new binary quantum code records according to reference [23], improvements to $q$-ary codes in [39, 12, 34] [s:008][s:021][s:022][s:024]. For example, they constructed $[[765, 657, \geq 19]]_4$ codes improving upon $[[765, 643, \geq 19]]_4$ from [39, Table 2] [s:021]. Similarly, $[[392, 368, \geq 7]]_7$ improved $[[392, 364, \geq 7]]_7$ from [12, Table 3] [s:023].

The method breaks when the field extension parameter $m$ is too large relative to the code length $n$, because the decomposition $n = ae + b$ with $e = q^m$ requires $n \leq Q = e^2$ [s:013][s:014]. For small $n$ and large $m$, this constraint becomes restrictive. Additionally, the dimension bound $K_n$ depends critically on the relationship between $a, b,$ and $e$; when $a + b < e$, the formula for $K_n$ becomes more complex and may yield smaller bounds [s:014][s:016]. The authors note that in some cases, using different extension fields $\mathbb{F}_{q^{2m'}}$ with $m' \neq m$ can yield better parameters, suggesting the optimization over $m$ is non-trivial [s:026].
