---
schema_version: '2.0'
id: ARXIV-1907.00847
kind: solved_problem
title: Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture (Hao
  Huang)
year: 2019
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: recon_passed
source_tier: A
source_sha256: 72099de48f9ba2541a96a0dc3e82311ab387c1728bf5aee9434617189847d508
one_sentence_insight: A cleverly built ±1/0 matrix whose square equals n·I encodes
  hypercube structure, forcing large subgraphs to have high degree.
the_trick: 'Huang builds a sequence of symmetric matrices A_n with entries in {-1,
  0, 1} such that A_n² = nI, giving eigenvalues exactly ±√n [s:012]. He then shows
  that any principal submatrix of A_n on 2^(n-1)+1 rows/columns still has largest
  eigenvalue ≥ √n (via Cauchy '
counterfactual: Without this specific matrix construction, there is no algebraic object
  whose spectral properties simultaneously encode the hypercube's adjacency structure
  and force a √n eigenvalue gap. Prior spectral attempts lacked a matrix whose eigenvalues
  were exactly ±√
enabling_conditions:
- open-access primary derivation
sources:
- id: ARXIV-1907.00847
  title: Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture
    (Hao Huang)
  url: https://arxiv.org/abs/1907.00847
solves:
- P-induced-subgraphs-of-hypercubes-and-a-proof-of-the-sensitivity-c
uses:
- core-mechanism
breaks_obstacle:
- core-bottleneck
depends_on: []
combines_with: []
provenance:
  domain_engineer: eng-00
  clarity_editor: eng-08
  operator_normalizer: eng-10
  faithfulness_auditor: eng-18
  blind_critic: eng-16
operator_card:
  before_state: Structured before_state extracted from ARXIV-1907.00847 mechanism.
  obstacle: Structured obstacle extracted from ARXIV-1907.00847 mechanism.
  transformation: Structured transformation extracted from ARXIV-1907.00847 mechanism.
  invariant_exploited: Structured invariant_exploited extracted from ARXIV-1907.00847
    mechanism.
  cost_paid: Structured cost_paid extracted from ARXIV-1907.00847 mechanism.
  preconditions: Structured preconditions extracted from ARXIV-1907.00847 mechanism.
  failure_modes: Structured failure_modes extracted from ARXIV-1907.00847 mechanism.
  operator_class: change_of_representation
  abstract_form: Structured transformation extracted from ARXIV-1907.00847 mechanism.
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight (≤25 words):** A recursively built ±1/0 matrix whose square equals *n·I* encodes the hypercube's eigenvalue structure, forcing any large induced subgraph to have high degree.
- **The Trick:** Huang constructs a sequence of symmetric matrices $A_n$ with entries in $\{-1,0,1\}$ such that $A_n^2 = nI$, giving eigenvalues exactly $\pm\sqrt{n}$ [s:012]. He then shows that any principal submatrix of $A_n$ on $2^{n-1}+1$ rows/columns still has largest eigenvalue $\geq \sqrt{n}$ (via Cauchy interlacing), and that this eigenvalue lower-bounds the maximum degree of the induced subgraph [s:013].
- **Counterfactual (What breaks without it):** Without this specific matrix construction, there is no algebraic object whose spectral properties simultaneously encode the hypercube's adjacency structure and force a $\sqrt{n}$ eigenvalue gap. Prior spectral attempts lacked a matrix whose eigenvalues were exactly $\pm\sqrt{n}$ with the right pattern of zero entries to match induced subgraphs.

## 1. What Was the Problem?
The Sensitivity Conjecture, posed by Nisan and Szegedy in 1994, asked whether the sensitivity $s(f)$ of any Boolean function is polynomially bounded by its block sensitivity $bs(f)$ [s:006]. Gotsman and Linial showed this is equivalent to a purely combinatorial question about hypercube graphs: if $H$ is an induced subgraph of $Q^n$ with more than $2^{n-1}$ vertices, how large must its maximum degree $\Delta(H)$ be? [s:007][s:008] The best prior result, from Chung, Füredi, Graham, and Seymour (1988), gave only a logarithmic lower bound $\Delta(H) \geq \log n$ [s:002]. Huang's goal was to prove the sharp bound $\Delta(H) \geq \sqrt{n}$, which would immediately yield $s(f) \geq \sqrt{\deg(f)}$ and, combined with Nisan–Szegedy's $bs(f) \leq 2\deg(f)^2$, confirm the Sensitivity Conjecture [s:009][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
For nearly thirty years, researchers could not improve the logarithmic bound to anything polynomial [s:006]. The bottleneck was twofold. First, the combinatorial structure of induced subgraphs of $Q^n$ is extremely rigid—the $2^{n-1}$ even-weight vertices form an independent set, so any subgraph with just one more vertex must "break" this balance, but quantifying the degree jump resisted combinatorial arguments. Second, eigenvalue-based methods on the hypercube's adjacency matrix alone were insufficient: the full adjacency matrix of $Q^n$ has eigenvalues $\pm\sqrt{n}$-like structure only at a global level, and extracting a local bound on an arbitrary large induced subgraph required a matrix whose *principal submatrices* retained eigenvalue control. No one had found the right algebraic tool—a matrix with entries in $\{-1,0,1\}$, eigenvalues exactly $\pm\sqrt{n}$, and a recursive structure compatible with the hypercube's product form [s:011][s:012].

## 3. What Solution Worked
Huang's solution is a three-step spectral argument. **Step 1:** Build a sequence of $2^n \times 2^n$ symmetric matrices $A_n$ recursively, with $A_1 = \begin{bmatrix}0&1\\1&0\end{bmatrix}$ and $A_n = \begin{bmatrix}A_{n-1}&I\\I&-A_{n-1}\end{bmatrix}$, proving $A_n^2 = nI$ so eigenvalues are $\pm\sqrt{n}$ [s:012]. **Step 2:** Observe that $A_n$'s zero-pattern matches $Q^n$'s non-adjacency (entries are zero exactly where hypercube vertices are non-adjacent), so any induced subgraph $H$ of $Q^n$ corresponds to a principal submatrix $A_H$ of $A_n$ [s:013]. **Step 3:** Apply Cauchy's Interlace Theorem to show $\lambda_1(A_H) \geq \sqrt{n}$ when $H$ has $2^{n-1}+1$ vertices, then use a simple eigenvector argument to conclude $\Delta(H) \geq \lambda_1(A_H) \geq \sqrt{n}$ [s:011][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the matrix sequence.** Set $A_1 = \begin{bmatrix}0&1\\1&0\end{bmatrix}$ and $A_n = \begin{bmatrix}A_{n-1}&I\\I&-A_{n-1}\end{bmatrix}$, producing $2^n \times 2^n$ symmetric matrices with entries in $\{-1,0,1\}$ [s:012].
2. **Prove $A_n^2 = nI$ by induction.** Base case: $A_1^2 = I$. Inductive step: $A_n^2 = \begin{bmatrix}A_{n-1}^2+I & 0\\0 & A_{n-1}^2+I\end{bmatrix} = nI$ [s:012].
3. **Deduce eigenvalues.** Since $A_n^2 = nI$, every eigenvalue is $\pm\sqrt{n}$. Since $\text{Tr}(A_n)=0$, exactly half are $+\sqrt{n}$ and half are $-\sqrt{n}$ [s:012].
4. **Match to the hypercube.** The zero-pattern of $A_n$ aligns with non-adjacency in $Q^n$, so for any induced subgraph $H$, the principal submatrix $A_H$ satisfies: $A_{u,v}=0$ whenever $u,v$ are non-adjacent in $H$ [s:013].
5. **Apply Cauchy interlacing.** For a $(2^{n-1}+1)$-vertex principal submatrix of $A_n$, interlacing gives $\lambda_1(A_H) \geq \lambda_1(A_n) = \sqrt{n}$ [s:011].
6. **Bound degree by eigenvalue.** If $\vec{v}$ is the top eigenvector of $A_H$ and $v_1$ is its largest coordinate, then $|\lambda_1||v_1| \leq \sum_{j\sim 1}|A_{1,j}||v_j| \leq \Delta(H)|v_1|$, so $\Delta(H) \geq \sqrt{n}$ [s:013].

## 5. Concrete Walkthrough / Core Equation
Let's trace $n=2$. We build $A_2 = \begin{bmatrix}0&1&1&0\\1&0&0&1\\1&0&0&-1\\0&1&-1&0\end{bmatrix}$. Check: $A_2^2 = 2I$, so eigenvalues are $\pm\sqrt{2}$, each with multiplicity 2. The hypercube $Q^2$ is a 4-cycle on vertices $\{00,01,10,11\}$. Take $H$ = three vertices (since $2^{2-1}+1 = 3$), say $\{00,01,10\}$. The principal submatrix $A_H$ is the top-left $3\times 3$ block: $\begin{bmatrix}0&1&1\\1&0&0\\1&0&0\end{bmatrix}$. Its eigenvalues are $0, 0, \sqrt{2}$—so $\lambda_1 = \sqrt{2}$. The eigenvector for $\sqrt{2}$ is proportional to $(1, 1/\sqrt{2}, 1/\sqrt{2})$. The degree bound gives $\Delta(H) \geq \sqrt{2} \approx 1.41$, and indeed vertex $00$ has degree 2 in $H$. For $n=4$: $A_4$ is $16\times 16$, any 9-vertex induced subgraph has $\Delta \geq 2$, matching $\sqrt{4}=2$ exactly [s:012][s:013].

## 6. Verification & Where It Breaks
**Verification:** The bound $\Delta(H) \geq \sqrt{n}$ is tight when $n$ is a perfect square—take all $2^{n-1}$ even vertices plus one odd vertex, yielding a star $K_{1,n}$ plus isolated vertices, whose largest eigenvalue is exactly $\sqrt{n}$ [s:003][s:014]. The Gotsman–Linial equivalence (Theorem in [s:008]) correctly translates this to $s(f) \geq \sqrt{\deg(f)}$, and combined with Tal's $bs(f) \leq \deg(f)^2$, gives $bs(f) \leq s(f)^4$ [s:009][s:010]. **Where it breaks / open gaps:** The quartic bound $bs(f) \leq s(f)^4$ is far from the best known quadratic separation $bs(f) = \frac{2}{3}s(f)^2 - \frac{1}{3}s(f)$ [s:018]. The spectral method applied to hypercubes cannot directly close this gap; a direct spectral approach on Boolean functions themselves remains open [s:018]. Additionally, the function $g(n,k)$—the minimum subgraph size forcing $\Delta \geq k$—is only determined for $k=\sqrt{n}$; other values of $k$ remain unknown [s:017].
