---
schema_version: '2.1'
id: ARXIV-2505.09684
kind: solved_problem
title: Demonstration of low-overhead quantum error correction codes
year: 2026
streams:
- physics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e6afea0e084d474c19498278f9e6e8c902d528c901afb68c5f61b758f8de3cbf
one_sentence_insight: Bivariate bicycle codes pack four logical qubits into eighteen physical qubits at
  distance four, cutting encoding overhead by three to four times versus surface codes.
the_trick: A custom superconducting processor called Kunlun embeds 84 multi-length tunable couplers (1–6.5
  mm) on a planar chip, realizing the nonlocal torus connectivity that bivariate bicycle codes demand
  but nearest-neighbor-only architectures cannot support. All fourteen weight-six stabilizers are then
  measured in parallel through seven layers of non-overlapping CZ gates, completing a full syndrome cycle
  without sacrificing coherence.
counterfactual: Without overlapping long-range couplers the nonlocal Tanner graph of the BB code cannot
  be embedded on a planar superconducting chip, forcing a fallback to nearest-neighbor-only codes like
  the surface code whose encoding rate scales as 1/d² and vanishes in the large-d limit.
enabling_conditions:
- Custom-fabricated Kunlun processor with 84 multi-length tunable couplers spanning 1–6.5 mm on a planar
  chip
- Air-bridges (up to 15 layers) enabling torus connectivity topology on a two-dimensional substrate
- Average single-qubit gate fidelity of 99.95% and two-qubit gate fidelity of 99.22%
- BP-OSD decoder extended to circuit-based depolarizing noise model with OSD-CS search depth 7
problem_structure:
  objects: Quantum stabilizer codes defined by bivariate polynomials A(x,y) and B(x,y) over cyclic shift
    matrices, yielding CSS parity-check matrices H_X = [A|B] and H_Z = [B^T|A^^T] acting on data qubits
    arranged in a torus Tanner graph.
  unknown: The minimum number of physical data qubits required to encode k logical qubits at a given code
    distance d while remaining embeddable on planar superconducting hardware with bounded qubit degree.
  constraints: CSS commutativity condition H_X H_Z^T = 0 (mod 2) must hold; each stabilizer check has
    weight six (four local, two long-range); planar chip limits qubit connectivity to maximum degree six;
    physical error rates must stay below threshold for logical error suppression.
  objective: Minimize physical qubit overhead per logical qubit (maximize encoding rate k/n) while maintaining
    code distance d and hardware embeddability on nearest-neighbor-constrained superconducting processors.
  regime: Near-term noisy intermediate-scale quantum (NISQ) regime with tens of physical qubits, physical
    gate fidelities around 99%, and code distances d ≤ 4 where break-even has not yet been reached.
  invariants: The stabilizer group must remain Abelian (CSS commutativity); code distance d is fixed by
    the minimum weight of nontrivial logical operators; syndrome extraction must complete within one coherence
    cycle to prevent uncorrected error accumulation.
failed_attempts:
- approach: Surface code encoding of multiple logical qubits at distance four
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The surface code encodes a single logical qubit into a d×d square of physical qubits,
    so encoding four distance-4 logical qubits requires 124 physical qubits—nearly four times the 18 used
    by the BB code—because its encoding rate scales as 1/d² and vanishes in the large-d limit.
  span: s:019
- approach: Direct embedding of qLDPC codes on standard planar superconducting processors with nearest-neighbor
    couplers only
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Tanner graphs of bivariate bicycle codes are geometrically nonlocal—each check operator
    acts on six data qubits including two long-range ones—making it impossible to embed them on planar
    architectures that traditionally support only nearest-neighbor couplings.
  span: s:006
operator_interface:
  requires:
  - Physical qubit connectivity graph must support programmable multi-length couplers achieving maximum
    qubit degree ≥ 6
  - Two-qubit gate fidelity must exceed a threshold (~99%) to enable weight-6 stabilizer measurement with
    acceptable logical error accumulation
  - Code must satisfy CSS commutativity H_X H_Z^T = 0 (mod 2) for valid stabilizer construction
  produces:
  - Logical qubit subspace with encoding rate k/n approaching a nonzero constant as code length grows
    (vs. 1/d² for surface codes)
  - Syndrome measurement record per cycle suitable for BP-OSD or similar iterative decoding
  - Logical error rate per qubit per cycle characterizing code performance under depolarizing noise
  conflicts_with:
  - Hardware restricted to nearest-neighbor-only couplings cannot embed the nonlocal Tanner graph of qLDPC
    codes
  - Physical error rates above the projected threshold (s ≈ 0.5) cause logical error to increase rather
    than suppress with code distance
operator_card:
  operator_class: error_correction_or_channel_polarization
  abstract_form: 'A sparse bipartite parity-check code constructed from bivariate polynomials over cyclic
    shift matrices achieves sublinear encoding overhead while its nonlocal Tanner graph is embedded onto
    a planar hardware topology via multi-length couplers, enabling parallel syndrome extraction and iterative
    decoding that suppresses logical error below a physical error threshold.

    '
  before_state: 'A noisy physical subsystem of n qudits subject to local depolarizing noise, with a planar
    nearest-neighbor-only connectivity graph, and a target logical subspace of dimension k requiring protection
    from correlated errors.

    '
  obstacle: 'The high-efficiency code''s Tanner graph is geometrically nonlocal—each check operator acts
    on six data qubits spanning both local and long-range connections—making it impossible to embed on
    a planar architecture restricted to nearest-neighbor couplings, while the nearest-neighbor-compatible
    alternative (surface code) has encoding overhead that scales quadratically with inverse distance.

    '
  transformation: 'Construct a CSS code from bivariate polynomials A(x,y), B(x,y) over cyclic shift matrices
    satisfying AB + BA = 0 (mod 2), yielding a sparse Tanner graph with weight-6 checks; embed this graph
    onto a planar chip by fabricating multi-length tunable couplers (up to 5 lattice spacings) that realize
    the required nonlocal connectivity; measure all stabilizers in parallel via layered non-overlapping
    two-qubit gate sequences; decode accumulated syndromes via BP-OSD under a circuit-level noise model.

    '
  invariant_exploited: 'The CSS commutativity condition H_X H_Z^T = 0 (mod 2), guaranteed algebraically
    by the bivariate polynomial identity AB + BA = 0 over the cyclic shift group, ensures the stabilizer
    group is Abelian and defines a valid code subspace with well-defined logical operators.

    '
  cost_paid: 'Custom hardware fabrication with multi-length couplers (84 couplers spanning 1–6.5 mm on
    a 32-qubit chip); weight-6 stabilizer circuits require 6 sequential CZ gates per check qubit, increasing
    circuit depth and exposure to decoherence; BP-OSD decoding with up to 10,000 iterations and OSD-CS
    search depth 7 imposes real-time classical compute overhead; current physical error rates remain above
    the break-even threshold, so logical error per cycle (8.91%) still exceeds physical error rates.

    '
  preconditions:
  - Physical qubit connectivity must support programmable couplers achieving maximum degree ≥ 6 with tunable
    interaction ranges
  - Two-qubit gate fidelity must be sufficiently high (≥ ~99%) to keep logical error accumulation manageable
    across weight-6 stabilizer circuits
  - The bivariate polynomial pair (A, B) must satisfy the CSS commutativity identity AB + BA = 0 (mod
    2)
  - A classical decoder (e.g., BP-OSD) must be available with sufficient iteration budget for the code's
    Tanner graph girth and check weight
  failure_modes:
  - Physical error rate exceeding the projected threshold (s ≈ 0.5) causes logical error rate to increase
    with code distance rather than suppress exponentially
  - Unaccounted crosstalk and leakage effects inflate logical error above simulation predictions (experimental
    8.91% vs. simulated 5.82%)
  - Planar embedding fails if required coupler range exceeds maximum achievable on-chip connectivity,
    forcing fallback to lower-efficiency codes
  - Universal fault-tolerant logical gate set remains undemonstrated, limiting computational utility even
    when memory error is suppressed
sources:
- id: ARXIV-2505.09684
  title: Demonstration of low-overhead quantum error correction codes
  url: https://doi.org/10.1038/s41567-025-03157-4
solves:
- P-demonstration-of-low-overhead-quantum-error-correction-c
uses:
- bivariate-polynomial-css-construction
- multi-length-coupler-planar-embedding
- parallel-nonoverlapping-syndrome-extraction
- bp-osd-belief-propagation-decoding
breaks_obstacle:
- planar-nearest-neighbor-connectivity-constraint
- quadratic-encoding-overhead-scaling
depends_on:
- id: PMC-11864966
  span: s:005
  reason: Span s:005 explicitly cites surface-code logical qubit demonstrations below threshold as the
    leading approach whose quadratic overhead (1/d² encoding rate) motivates the search for higher-efficiency
    codes demonstrated in this work.
combines_with:
- PMC-10266970
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 51.78
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Bivariate bicycle (BB) codes encode four logical qubits into only 18 physical data qubits with distance 4, achieving a 3–4× reduction in encoding overhead compared to surface codes, and are experimentally demonstrated on a 32-qubit superconducting processor with long-range couplers [s:002][s:021].
- **The Trick:** A custom-fabricated processor ("Kunlun") with 84 tunable couplers spanning up to 6.5 mm realizes the torus connectivity topology required by BB codes on a planar chip, enabling simultaneous measurement of all nonlocal weight-6 stabilizers via an efficient syndrome extraction circuit [s:006][s:004].
- **Counterfactual:** Without the overlapping long-range couplers, the nonlocal Tanner graph of the BB code cannot be embedded on a planar superconducting architecture, forcing a fallback to nearest-neighbor-only codes like the surface code whose encoding rate scales as $1/d^2$ and vanishes in the large-$d$ limit [s:005].

## 1. What Was the Problem?
Quantum computers need error correction to execute large, deep circuits with desired accuracy, but most demonstrated quantum error correction codes suffer from low encoding efficiency, making their scalability hindered by prohibitively high resource overheads [s:002]. The surface code, which was the leading approach for 20 years, encodes a single logical qubit into a $d \times d$ square of physical qubits, so its encoding rate scales as $1/d^2$ and vanishes in the large-$d$ limit [s:005]. This compromises scalability to hundreds or more logical qubits, despite small-scale surface codes with a single logical qubit having been demonstrated by several groups [s:005]. The challenge is to find codes with much higher encoding efficiency that can still be implemented on existing hardware [s:005][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The surface code's fundamental bottleneck is its quadratic overhead: encoding four distance-4 logical qubits would require 124 physical qubits, nearly four times the number used in the BB code implementation demonstrated here [s:019]. While qLDPC codes like bivariate bicycle codes offer high encoding efficiency in theory, their Tanner graphs are geometrically nonlocal—each check operator acts non-trivially on six data qubits, four local and two long-range [s:008]. Superconducting processors with planar architectures traditionally support only nearest-neighbor couplings, making it impossible to directly embed these nonlocal connectivity patterns [s:006]. The device must support programmable interconnects among qubits with a maximum degree of six, meeting the connectivity requirement for implementing these codes, which demands custom fabrication with multi-length tunable couplers [s:006].

## 3. What Solution Worked
The team demonstrated two low-overhead qLDPC codes—a distance-4 BB code $[[18,4,4]]$ and a distance-3 qLDPC code $[[18,6,3]]$—on the Kunlun processor featuring 32 long-range-coupled transmon qubits [s:002][s:006]. The processor has 84 tunable couplers with lengths from 1 mm to 6.5 mm, offering flexible interconnects between check and data qubits with lattice distances up to five [s:010]. Air-bridges with numbers up to 15 are introduced to realize the torus connectivity topology on a planar architecture [s:010]. The average fidelities for parallel single-qubit and two-qubit gates are 99.95% and 99.22%, respectively [s:006]. They achieve a logical error rate per logical qubit per cycle of $(8.91 \pm 0.17)\%$ for the distance-4 BB code [s:019], representing a three to four-times reduction of encoding overhead compared to surface codes encoding the same number of logical qubits at the same code distance [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Code construction:** The $[[18,4,4]]$ BB code is built from bivariate polynomials $A(x,y)$ and $B(x,y)$ using cyclic shift matrices, yielding parity-check matrices $H_X = [A|B]$ and $H_Z = [B^\top|A^\top]$ where each check operator acts on exactly six data qubits [s:023][s:041].
2. **Hardware embedding:** The Kunlun processor's 32-qubit square lattice with 84 multi-length couplers maps the torus Tanner graph onto a planar chip, with 18 data qubits (L-type and R-type) and 14 check qubits (X-type and Z-type) [s:004][s:010].
3. **Syndrome extraction circuit design:** Each weight-6 stabilizer is measured by sequentially applying CZ gates between one check qubit and its six coupled data qubits, with Hadamard gates on data qubits for X-type stabilizers and additional Pauli X/Y gates to mitigate dephasing [s:007][s:011].
4. **Parallel execution:** All 14 stabilizers are measured simultaneously via seven layers of non-overlapping CZ gates, eight layers of single-qubit gates, and qubit readout, completing a full syndrome cycle [s:012].
5. **Logical state encoding and preservation:** Data qubits are initialized, one cycle of stabilizer measurements projects the state into a logical subspace, then multiple consecutive syndrome cycles are executed to accumulate error syndromes [s:013].
6. **Decoding:** Error syndromes are decoded using a BP-OSD decoder extended to the circuit-based depolarizing noise model, with a maximum of 10,000 iterations and OSD-CS search depth of 7 [s:029].
7. **Logical error extraction:** Logical error probabilities $P_L(t)$ are fit via $1 - P_L \propto (1-p_L)^t$ over cycles $t=1$ to $6$, yielding $(8.91 \pm 0.17)\%$ average logical error per qubit per cycle [s:019][s:025].

## 5. Concrete Walkthrough / Core Equation
The core algebraic identity of BB codes is the CSS commutativity condition $H_X H_Z^\top = 0 \pmod{2}$, which guarantees the stabilizer group is Abelian [s:041]. We construct a minimal toy example using the polynomial structure: with $l = m = 2$, we build $x = S_2 \otimes I_2$ and $y = I_2 \otimes S_2$, then define $A(x,y) = x^0 + y^0 + y^1$ and $B(x,y) = y^0 + x^0 + x^1$, and verify $AB + BA = 0 \pmod{2}$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Cyclic shift matrices for l=2, m=2
S2 = np.array([[0,1],[1,0]], dtype=int)
I2 = np.eye(2, dtype=int)

# Binary matrices x and y
x = np.kron(S2, I2)  # S_l ⊗ I_m
y = np.kron(I2, S2)  # I_l ⊗ S_m

# Polynomials mod 2: A = x^0 + y^0 + y^1, B = y^0 + x^0 + x^1
A = (np.eye(4,dtype=int) + np.eye(4,dtype=int) + y) % 2  # I + I + y = y (mod 2)
B = (np.eye(4,dtype=int) + np.eye(4,dtype=int) + x) % 2  # I + I + x = x (mod 2)

# Verify CSS condition: A@B + B@A = 0 mod 2
assert np.all((A @ B + B @ A) % 2 == 0), "CSS commutativity fails"
```

This confirms that the BB code construction satisfies the fundamental requirement $H_X H_Z^\top = 0 \pmod{2}$, ensuring a valid stabilizer code [s:041][d:toy_check].

## 6. Verification & Where It Breaks
The experimental logical error rate per logical qubit per cycle of $(8.91 \pm 0.17)\%$ for the distance-4 BB code exceeds the physical error rates, meaning the break-even point has not yet been achieved [s:019][s:022]. Simulations project that the transition from increasing to suppressed logical error rates with increasing code distance occurs at approximately $s = 0.5$, meaning physical error rates must be reduced by roughly half before larger-distance BB codes provide logical error suppression [s:020]. The simulation under a circuit-based depolarizing noise model yields a logical error per qubit per cycle of $(5.82 \pm 0.04)\%$ for logical Z bases, which is lower than the experimental value, suggesting unaccounted imperfections such as crosstalk effects [s:016][s:027]. Further technical improvements demanded include two-qubit gates with even higher fidelities on qubit pairs separated by larger distances, faster and more accurate readout of check qubits, and more efficient leakage removal methods [s:022]. Additionally, implementing a universal logical gate set in a fault-tolerant fashion remains exceedingly challenging and has so far evaded experimental demonstration for both surface codes and qLDPC codes [s:022].
