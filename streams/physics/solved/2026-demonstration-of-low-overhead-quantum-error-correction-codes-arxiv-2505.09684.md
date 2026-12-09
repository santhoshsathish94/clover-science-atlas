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
one_sentence_insight: Bivariate bicycle codes pack four distance-4 logical qubits
  into just 18 physical qubits on a custom 32-qubit processor, slashing the overhead
  that has made surface-code fault tolerance impractical.
the_trick: A flip-chip superconducting processor called Kunlun integrates 84 tunable
  couplers spanning 1–6.5 mm, enabling the nonlocal, degree-6 Tanner graph connectivity
  that bivariate bicycle codes require on a planar chip. A single syndrome extraction
  circuit with seven layers of non-overlapping CZ gates measures all weight-6 stabilizers
  in parallel, keeping circuit depth low and error accumulation manageable.
counterfactual: Without the long-range coupler architecture, the degree-6 Tanner graph
  of the BB code cannot be embedded on a planar superconducting processor, and encoding
  four logical qubits would demand roughly 124 physical qubits using four separate
  distance-4 surface codes—nearly four times the qubit count.
enabling_conditions:
- Flip-chip superconducting processor with 84 tunable couplers of variable length
  (1–6.5 mm) realizing torus connectivity on a planar chip
- Air-bridges (up to 15) integrated into the chip to route long-range coupler signals
  without crosstalk
- High-fidelity gates (99.95% single-qubit, 99.22% two-qubit) sufficient to keep weight-6
  stabilizer measurement error near 8%
- BP-OSD decoder extended to handle circuit-based depolarizing noise model for syndrome
  decoding
problem_structure:
  objects: Quantum error-correcting codes defined by CSS parity-check matrices over
    binary polynomial rings; physical qubits (transmons), check qubits, and logical
    qubits encoded via bivariate bicycle code constructions with cyclic-shift matrix
    structure.
  unknown: The logical error rate per logical qubit per cycle as a function of code
    distance and physical error rate, and whether increasing distance suppresses logical
    errors (i.e., whether the code operates below threshold).
  constraints: The CSS commutation condition H_X H_Z^T = 0 mod 2 must hold; each stabilizer
    must have weight ≤ 6; the hardware must embed a degree-6 Tanner graph on a planar
    chip with nearest-neighbor fabrication constraints; physical gate fidelities are
    bounded by current superconducting processor capabilities.
  objective: Minimize the physical qubit overhead per logical qubit while achieving
    a logical error rate low enough that increasing code distance further reduces
    errors (threshold behavior).
  regime: Near-term noisy intermediate-scale quantum (NISQ) regime with physical error
    rates around 1%; the threshold for logical error suppression sits at approximately
    s ≈ 0.5, requiring roughly a factor-of-two reduction in physical error rates.
  invariants: The stabilizer group must remain Abelian (commutation condition); the
    code parameters [[n, k, d]] fix the number of encoded logical qubits k and minimum
    distance d; syndrome extraction preserves the logical subspace by construction
    of the CSS structure.
failed_attempts:
- approach: Surface code with distance-d square lattice encoding one logical qubit
    per code patch
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The surface code's encoding rate scales as 1/d², meaning each additional
    logical qubit requires quadratically more physical qubits, making large-scale
    fault-tolerant architectures prohibitively expensive in qubit count.
  span: s:005
- approach: Standard nearest-neighbor planar superconducting processors attempting
    to run qLDPC syndrome extraction circuits
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: No existing superconducting processor had programmable long-range
    interconnects needed to realize the degree-6 Tanner graph of bivariate bicycle
    codes, so the nonlocal weight-6 stabilizer measurements could not be executed
    on planar hardware.
  span: s:006
operator_interface:
  requires:
  - A physical substrate supporting programmable nonlocal (long-range) couplings between
    qubits at arbitrary lattice distances, enabling embedding of a degree-d Tanner
    graph on a planar chip
  - Physical gate error rates low enough that the code's logical error rate is below
    the physical error rate (i.e., below the code's pseudo-threshold)
  - A CSS-compatible algebraic code construction whose parity-check matrices satisfy
    the commutation condition H_X H_Z^T = 0 (mod 2)
  produces:
  - A logical encoding with k logical qubits packed into n physical data qubits where
    k/n is constant (not vanishing with distance), enabling sublinear resource scaling
  - Measured error syndromes from weight-w stabilizer measurements, decodable by belief-propagation
    with ordered-statistics post-processing
  conflicts_with:
  - Hardware restricted to nearest-neighbor-only connectivity on a planar lattice,
    which cannot embed the nonlocal check operators of high-degree qLDPC codes
  - Physical error rates above the code's pseudo-threshold, where increasing code
    distance amplifies rather than suppresses logical error
operator_card:
  operator_class: error_correction_or_channel_polarization
  abstract_form: 'Encode k logical information carriers into n physical carriers via
    an algebraically constructed CSS code whose parity-check matrices are derived
    from bivariate polynomial commutation identities, then repeatedly measure weight-w
    stabilizers via entangling gate layers and decode syndromes to suppress logical
    error below physical error.

    '
  before_state: 'A set of n noisy physical carriers, each subject to local stochastic
    noise at rate p, with no redundancy or correlation protecting the encoded information.

    '
  obstacle: 'The Tanner graph of a high-rate qLDPC code has degree w > 4, requiring
    nonlocal connectivity that cannot be embedded on a planar nearest-neighbor architecture;
    additionally, geometric-local codes (e.g., surface codes) achieve only O(1/d^2)
    encoding rate, making large-scale logical encoding prohibitively expensive in
    physical qubit count.

    '
  transformation: '(1) Construct CSS parity-check matrices H_X = [A|B], H_Z = [B^T|A^T]
    from bivariate polynomials over cyclic-shift matrices, guaranteeing H_X H_Z^T
    = 0 (mod 2) by algebraic identity. (2) Embed the resulting degree-w Tanner graph
    onto a planar chip using multi-length-range couplers that realize torus connectivity.
    (3) Measure each weight-w stabilizer by sequentially applying w entangling gates
    between one ancilla and w data qubits across multiple non-overlapping gate layers.
    (4) Decode temporal syndrome differences with belief-propagation plus ordered-statistics
    to infer the most likely error chain and correct logical errors.

    '
  invariant_exploited: 'The commutativity of the stabilizer group (H_X H_Z^T = 0 mod
    2) is guaranteed by the algebraic structure of bivariate polynomials evaluated
    at commuting cyclic-shift operators, ensuring a valid Abelian subgroup of the
    Pauli group without case-by-case verification.

    '
  cost_paid: 'Hardware cost: custom multi-length couplers (up to 6.5 mm) and air-bridges
    on a planar chip, adding fabrication complexity. Circuit depth cost: each weight-6
    stabilizer measurement requires 7 layers of non-overlapping CZ gates plus 8 layers
    of single-qubit gates, increasing circuit duration and exposure to decoherence.
    Decoding cost: BP-OSD with up to 10,000 iterations and OSD-CS search depth 7.
    Current physical error rates remain above the pseudo-threshold (s ≈ 0.5 needed),
    so increasing code distance does not yet suppress logical error.

    '
  preconditions:
  - Physical substrate must support programmable long-range couplings enabling planar
    embedding of a degree-w Tanner graph
  - Code construction must satisfy the CSS commutation condition H_X H_Z^T = 0 (mod
    2)
  - Physical gate fidelities must be sufficiently high that syndrome extraction does
    not dominate the logical error budget
  - A decoder (e.g., BP-OSD) must be available that operates on the circuit-level
    noise model of the specific stabilizer measurement circuit
  failure_modes:
  - If physical error rates exceed the pseudo-threshold, logical error rate increases
    with code distance rather than decreasing, negating the encoding advantage
  - Crosstalk and unmodeled hardware imperfections create a gap between simulated
    and experimental logical error rates
  - Universal fault-tolerant logical gate sets remain undemonstrated, limiting the
    codes to passive memory without active computation
  - If hardware connectivity is restricted to nearest-neighbor only, the high-degree
    Tanner graph cannot be embedded without SWAP overhead that destroys the encoding-rate
    advantage
sources:
- id: ARXIV-2505.09684
  title: Demonstration of low-overhead quantum error correction codes
  url: https://doi.org/10.1038/s41567-025-03157-4
solves:
- P-demonstration-of-low-overhead-quantum-error-correction-c
uses:
- algebraic-css-parity-check-construction
- syndrome-extraction-via-entangling-gate-layers
- bp-osd-iterative-decoding
breaks_obstacle:
- planar-embedding-constraint-on-high-degree-tanner-graphs
- quadratic-physical-qubit-overhead-of-geometric-local-codes
depends_on: []
combines_with:
- PMC-11864966
provenance:
  memory_snapshot_sha: 8873b72aa409
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 56.67
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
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

- **One-Sentence Insight:** Bivariate bicycle (BB) codes encode four distance-4 logical qubits into only 18 physical data qubits on a 32-qubit superconducting processor, achieving a logical error rate per logical qubit per cycle of (8.91 ± 0.17)%, demonstrating that qLDPC codes can drastically reduce the resource overhead that has plagued surface-code-based fault tolerance [s:002][s:019].
- **The Trick:** A custom-fabricated Kunlun processor with 84 tunable couplers spanning up to 6.5 mm realizes the torus connectivity topology required by BB codes on a planar chip, enabling simultaneous measurement of all nonlocal weight-6 stabilizers via a single efficient syndrome extraction circuit with seven layers of non-overlapping CZ gates [s:006][s:012].
- **Counterfactual:** Without the long-range coupler architecture, the degree-6 Tanner graph of the BB code cannot be embedded on a planar superconducting processor, and the four logical qubits would instead require 124 physical qubits using four separate distance-4 surface codes—nearly four times the qubit count [s:019][s:021].

## 1. What Was the Problem?

Quantum computers must correct errors to execute large, deep circuits with desired accuracy, because quantum information is fragile and quantum operations are error-prone [s:003]. The leading approach for two decades—the surface code—encodes a single logical qubit into a $d \times d$ square of physical qubits, yielding an encoding rate that scales as $1/d^2$ and vanishes in the large-$d$ limit [s:005]. This means that scaling to hundreds or more logical qubits demands prohibitively many physical qubits, compromising the practicality of fault-tolerant quantum computing [s:005]. The core problem is therefore a resource-overhead bottleneck: existing quantum error correction codes, including the surface code, suffer from low encoding efficiency, making their scalability to large-scale fault-tolerant architectures impractical [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The surface code's quadratic overhead—$d^2$ physical qubits per logical qubit—means that even modest code distances consume enormous qubit budgets [s:005]. Small-scale surface codes with a single logical qubit have been demonstrated by several groups on superconducting processors, trapped ions, nitrogen-vacancy centers, and neutral atoms, but none of these demonstrations addressed the scaling problem [s:003][s:005]. Quantum low-density parity-check (qLDPC) codes, particularly bivariate bicycle codes, offer a way out by achieving much higher encoding efficiency [s:005]. However, implementing these codes experimentally requires hardware with nonlocal connectivity: each check operator in a BB code acts non-trivially on six data qubits, four local and two long-range, demanding a degree-6 Tanner graph that cannot be realized on standard nearest-neighbor planar architectures [s:008]. The real bottleneck was thus a hardware gap—no superconducting processor existed with the programmable long-range interconnects needed to execute the syndrome extraction circuits of qLDPC codes on a planar chip [s:006].

## 3. What Solution Worked

The team designed and fabricated the Kunlun processor, a flip-chip superconducting quantum processor with 32 frequency-tunable transmon qubits arranged in a square lattice, featuring 84 tunable couplers with lengths ranging from 1 mm to 6.5 mm that provide flexible interconnects between qubits at lattice distances up to five [s:010]. This architecture realizes the torus connectivity topology required by BB codes on a planar chip by integrating multi-length couplers and air-bridges with numbers up to 15 [s:010]. Two codes were demonstrated: a distance-4 BB code with parameters $[[18,4,4]]$ encoding four logical qubits into 18 data qubits with 14 check qubits, and a distance-3 qLDPC code with parameters $[[18,6,3]]$ using 18 data qubits and 12 check qubits [s:006][s:010]. The average fidelities for parallel single-qubit and two-qubit gates were 99.95% and 99.22%, respectively [s:006][s:011]. The syndrome measurement circuit was compiled using Hadamard and CZ gates with additional Pauli $X$ and $Y$ gates to reduce dephasing errors, and error syndromes were decoded using a BP-OSD decoder extended to the circuit-based depolarizing noise model [s:011][s:018][s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Code construction:** The $[[18,4,4]]$ BB code is built from two bivariate polynomials $A(x,y)$ and $B(x,y)$ over binary matrices $x = S_l \otimes I_m$ and $y = I_l \otimes S_m$, where $S_l$ is a cyclic shift matrix [s:023][s:040]. The CSS parity-check matrices are $H_X = [A|B]$ and $H_Z = [B^\top|A^\top]$, and the commutation condition $H_X H_Z^\top = AB + BA = 0 \pmod{2}$ is satisfied by construction [s:041]. Each row of $H_X$ or $H_Z$ has exactly six non-zero entries, so each check operator acts on six data qubits [s:041]. Of the 18 total check operators, only 14 are independent; four redundant ones are removed [s:009].

2. **Hardware embedding:** The 18 data qubits are partitioned into $L$-type and $R$-type based on the left and right parts of the check matrices, and each check qubit couples to six data qubits via both local and long-range couplers on the Kunlun processor [s:009][s:010]. The torus connectivity is achieved on the planar chip using couplers up to 6.5 mm and air-bridges [s:010].

3. **Syndrome extraction:** A weight-6 stabilizer is measured by sequentially applying CZ gates between the check qubit and each of its six coupled data qubits, with Hadamard gates applied on data qubits only for $X$-type stabilizers [s:007]. The full syndrome cycle includes initialization, seven layers of non-overlapping CZ gates, eight layers of single-qubit gates, and readout [s:012]. The average measured stabilizer values are 0.868 for even parity and −0.808 for odd parity, yielding an average experimental error in measuring weight-6 stabilizers of $(8.1 \pm 2.8)\%$ [s:012].

4. **Logical state preservation and decoding:** Logical $Z$ basis states are encoded by initializing data qubits randomly and executing one syndrome cycle to determine logical parities [s:013]. Multiple consecutive syndrome cycles are executed, and error syndromes are constructed by comparing stabilizer values across consecutive cycles [s:013][s:015]. The BP-OSD decoder, configured with a maximum of 10,000 iterations and OSD-CS search depth of 7, infers the most likely error configuration [s:029].

5. **Logical error rate extraction:** The logical error probability $P_L(t)$ is fit using $1 - P_L \propto (1 - p_L)^t$, and the logical error per logical qubit per cycle is computed as $\varepsilon_k = 1 - (1 - p_L)^{1/k}$ [s:019]. For the distance-4 BB code, this yields $(8.91 \pm 0.17)\%$ on average across $Z$ and $X$ bases [s:019].

## 5. Concrete Walkthrough / Core Equation

We verify the CSS commutation condition $H_X H_Z^\top = 0 \pmod{2}$ for a minimal BB code construction using the polynomial structure described in the paper [d:toy_check]. We construct the cyclic shift matrices and bivariate polynomial matrices $A$ and $B$, form $H_X = [A|B]$ and $H_Z = [B^\top|A^\top]$, and assert that $H_X H_Z^\top = 0 \pmod{2}$, which is the algebraic identity guaranteeing the stabilizer group is Abelian [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Minimal BB code: l=2, m=2 => n_data = l*m = 4, total qubits = 2*n_data = 8
l, m = 2, 2
I2 = np.eye(2, dtype=int)
S2 = np.array([[0, 1], [1, 0]], dtype=int)  # cyclic shift for l=2

x = np.kron(S2, I2)  # 4x4 matrix
y = np.kron(I2, S2)  # 4x4 matrix

# Polynomials: A = x^1 + y^1 + y^0, B = y^1 + x^1 + x^0 (mod 2)
A = (np.linalg.matrix_power(x, 1) + np.linalg.matrix_power(y, 1) + np.eye(4, dtype=int)) % 2
B = (np.linalg.matrix_power(y, 1) + np.linalg.matrix_power(x, 1) + np.eye(4, dtype=int)) % 2

# CSS check matrices
HX = np.hstack([A, B])       # shape (4, 8)
HZ = np.hstack([B.T, A.T])   # shape (4, 8)

# CSS commutation: HX @ HZ.T must be zero mod 2
assert np.all((HX @ HZ.T) % 2 == 0), "CSS condition violated"
```

## 6. Verification & Where It Breaks

The experimental logical error rate per logical qubit per cycle for the distance-4 BB code is $(8.91 \pm 0.17)\%$, while the circuit-based noise simulation predicts $(5.82 \pm 0.04)\%$ for $Z$ bases and $(6.45 \pm 0.06)\%$ for $X$ bases [s:019][s:027]. The gap between experiment and simulation is attributed to unmodeled imperfections such as crosstalk effects [s:016]. Critically, at the current physical error rates ($s = 1$), the logical error rate increases with code distance, meaning larger-distance BB codes do not yet benefit from logical error suppression [s:020]. The transition to a regime where increasing distance reduces logical error occurs at approximately $s = 0.5$, i.e., when physical error rates are reduced by roughly a factor of two [s:020]. The average detection probability for $Z$-type stabilizers is 0.319 and for $X$-type stabilizers is 0.318, which is higher than what surface codes typically achieve, attributed to the weight-6 stabilizers in the BB code [s:015][s:017]. The approach breaks down if physical error rates are not driven below the critical threshold, and universal fault-tolerant logical gate sets remain undemonstrated for both surface codes and the qLDPC codes considered here [s:022].
