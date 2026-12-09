---
schema_version: '2.1'
id: ARXIV-1610.01145
kind: solved_problem
title: Error bounds for approximations with deep ReLU networks
year: 2017
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 0121bb199b33707f3c208aaf0306efeb579df288bed141afb784eb5e3f26e51e
one_sentence_insight: Deep ReLU networks with logarithmic depth approximate smooth multivariate functions
  with complexity O(ε^{-d/n} ln(1/ε)), exponentially more efficient in depth than any fixed-depth network.
the_trick: A sawtooth function g(x) whose s-th iterate g_s has 2^{s-1} uniformly spaced teeth enables
  recursive piecewise-linear refinement of x² at each depth doubling, achieving O(ln(1/ε)) complexity
  for squaring. Multiplication is recovered via the identity xy = ½[(x+y)² − x² − y²], and smooth multivariate
  functions are then approximated by partition-of-unity Taylor expansions on a grid, where each Taylor
  term is a product of piecewise-linear factors implemented via chained approximate multiplications.
counterfactual: Without the sawtooth recursion, fixed-depth networks cannot exploit iterative refinement
  and are forced into polynomial complexity ~ε^{-d/n} even for smooth functions, losing the exponential
  depth advantage entirely. Prior shallow-network bounds would remain the best available, unable to capture
  any efficiency gain from depth.
enabling_conditions:
- ReLU activation function σ(x) = max(0, x) as the building block for piecewise-linear construction
- Smoothness of target function in Sobolev space W^{n,∞}([0,1]^d) enabling Taylor expansion with O(N^{-n})
  truncation error
- Unbounded depth allowed (logarithmic in 1/ε), not constrained to fixed layers
- Partition-of-unity decomposition of multivariate domain into grid cells for local polynomial approximation
problem_structure:
  objects: Smooth multivariate functions f in Sobolev space W^{n,∞}([0,1]^d), deep ReLU neural networks
    parameterized by weights and depth, sawtooth tooth functions g_s with exponentially growing teeth
    count, piecewise-linear interpolants of x², and multivariate Taylor polynomials on a grid partition.
  unknown: The tightest achievable complexity (number of weights and computation units) and depth required
    for a ReLU network to approximate any f ∈ W^{n,∞}([0,1]^d) to accuracy ε, as functions of ε, dimension
    d, and smoothness n.
  constraints: Domain is the unit hypercube [0,1]^d; function smoothness is bounded by Sobolev norm in
    W^{n,∞}; complexity is measured by total number of nonzero weights and computation units; depth L
    is either free or fixed; network uses only ReLU activations (piecewise-linear).
  objective: Prove tight upper and lower bounds on network complexity and depth for ε-approximation, demonstrating
    that logarithmic depth achieves O(ε^{-d/n} ln(1/ε)) complexity while fixed depth L requires ~ε^{-1/(2(L-2))}
    units.
  regime: Asymptotic regime ε → 0 for fixed dimension d and smoothness n; complexity scales polynomially
    in ε^{-1} with exponent d/n, while depth scales logarithmically in 1/ε.
  invariants: The number of teeth in g_s doubles with each composition (2^{s-1} teeth after s steps);
    the piecewise-linear interpolation error of x² with 2^m+1 breakpoints is exactly 2^{-2m-2}; the Taylor
    truncation error on each grid cell is O(N^{-n}) determined solely by smoothness order n.
failed_attempts:
- approach: VC-dimension and nonlinear-width bounds for shallow networks
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: VC-dimension and nonlinear-width methods assume continuous parameter dependence on the
    approximated function, yielding lower bounds ~ε^{-d/n} for shallow networks but fundamentally unable
    to capture the exponential efficiency gains available through recursive depth composition.
  span: s:004
- approach: Mhaskar et al. 2016 deep-network approximation bounds
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing deep-network results relied on complex functional spaces with hierarchical dependencies,
    making the resulting bounds difficult to interpret and unable to provide a constructive mechanism
    showing how depth enables exponential efficiency gains for smooth functions.
  span: s:006
- approach: Adaptive architecture bounds via nonlinear widths
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: For adaptive architectures the bound O(1/(ε ln(1/ε))) from Theorem 2 falls below the
    nonlinear-widths lower bound, revealing that architecture selection matters and that non-adaptive
    width-based analyses cannot capture the full power of depth-adaptive constructions.
  span: s:010
operator_interface:
  requires:
  - Target function belongs to a Sobolev/Besov class with known smoothness order n on a compact domain
  - Domain admits a uniform grid partition (hypercube or similar product structure)
  - Smoothness order n >= 1 (at least differentiable)
  produces:
  - Constructive deep ReLU network achieving O(eps^{-d/n} ln(1/eps)) complexity with O(ln(1/eps)) depth
  - Proof that depth provides exponential efficiency over fixed-depth architectures for smooth functions
  conflicts_with:
  - Target function is only C^0 (non-smooth), collapsing complexity to O(eps^{-d})
  - Architecture is fixed-depth, where the recursive refinement mechanism cannot be exploited
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'Grid partition of [0,1]^d into (N+1)^d cells at scale N^{-1}, combined
    with recursive

    sawtooth composition doubling resolution at each depth level (2^{s-1} teeth after s compositions),

    creating a logarithmic-depth hierarchy of refinement scales.

    '
  abstract_form: 'A smooth multivariate function is approximated to accuracy ε by partitioning its domain
    into a

    grid of cells, expanding locally via Taylor polynomials, and implementing each polynomial term

    through recursive composition of a self-similar piecewise-linear basis function whose resolution

    doubles at each composition depth, yielding O(ε^{-d/n} ln(1/ε)) total complexity at O(ln(1/ε)) depth.

    '
  before_state: 'A target function f in a smoothness class W^{n,∞} on a d-dimensional compact domain,
    with no

    constructive deep-network representation achieving sub-polynomial depth complexity.

    '
  obstacle: 'Fixed-depth networks require polynomially many units (~ε^{-1/(2(L-2))}) to approximate smooth

    functions, because they cannot exploit recursive refinement; shallow-network complexity bounds

    of ~ε^{-d/n} are tight for fixed depth but fail to capture any advantage of depth.

    '
  transformation: '(1) Partition domain into (N+1)^d grid cells. (2) Expand f via degree-(n-1) Taylor
    polynomials

    centered at grid points, achieving O(N^{-n}) truncation error. (3) Implement each polynomial

    product term via chained approximate multiplications, where multiplication reduces to squaring

    via xy = ½[(x+y)² − x² − y²]. (4) Implement approximate squaring by composing a sawtooth

    function g whose s-th iterate g_s has 2^{s-1} uniformly spaced teeth, enabling piecewise-linear

    interpolation of x² at O(m) depth with error 2^{-2m-2}. (5) Set N = ⌈ε^{-1/n}⌉ to balance

    truncation and interpolation errors.

    '
  invariant_exploited: 'The algebraic identity xy = ½[(x+y)² − x² − y²] reduces multiplication to squaring;
    the

    sawtooth composition identity g_s has exactly 2^{s-1} teeth, giving exponential resolution

    doubling per depth level — a self-similar refinement invariant enabling logarithmic-depth

    piecewise-linear interpolation.

    '
  cost_paid: 'Logarithmic overhead factor ln(1/ε) beyond the shallow-network complexity ε^{-d/n};

    network width grows as O(ε^{-d/n}) due to the (N+1)^d grid cells and d+n−1 multiplicative

    factors per Taylor term; requires smoothness order n to be known a priori.

    '
  preconditions:
  - Target function has known smoothness order n >= 1 in a Sobolev/Besov sense on a compact domain
  - Domain has product structure admitting uniform grid partition
  - ReLU activation (or any piecewise-linear activation supporting the sawtooth construction)
  failure_modes:
  - Non-smooth (C^0) target functions collapse complexity to O(ε^{-d}), negating the smoothness advantage
  - Smoothness order n is unknown or unbounded, preventing grid-size calibration
  - Fixed-depth architecture constraint prevents exploiting the recursive refinement, reverting to polynomial
    complexity
  - Adaptive architectures may achieve O(1/(ε ln(1/ε))) below the nonlinear-widths lower bound, indicating
    architecture selection matters beyond this construction
sources:
- id: ARXIV-1610.01145
  title: Error bounds for approximations with deep ReLU networks
  url: https://doi.org/10.1016/j.neunet.2017.07.002
solves:
- P-error-bounds-for-approximations-with-deep-relu-networks
uses:
- recursive-piecewise-linear-refinement
- algebraic-reduction-to-squaring
- partition-of-unity-local-polynomial-expansion
breaks_obstacle:
- shallow-network-polynomial-complexity-barrier
depends_on: []
combines_with:
- ARXIV-1512.03385
provenance:
  memory_snapshot_sha: 822ab3afe417
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 56.5
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-11
    box: BoxC
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Deep ReLU networks with logarithmic depth can approximate smooth multivariate functions with complexity $O(\epsilon^{-d/n}\ln(1/\epsilon))$, which is exponentially more efficient in depth than any fixed-depth network requiring $\sim\epsilon^{-1/(2(L-2))}$ units [s:013].
- **The Trick:** The sawtooth function $g(x)$, whose $s$-th iterate $g_s$ has $2^{s-1}$ uniformly distributed teeth, enables piecewise-linear interpolation refinement of $f(x)=x^2$ at each depth doubling, achieving $O(\ln(1/\epsilon))$ complexity via recursive composition [s:026][s:027].
- **Counterfactual:** Without depth, fixed-depth networks cannot exploit this recursive refinement, forcing polynomial complexity $\sim\epsilon^{-d/n}$ even for smooth functions, making deep approximation exponentially more efficient [s:013].

## 1. What Was the Problem?

The problem was establishing rigorous complexity bounds for approximating smooth functions using deep ReLU networks, specifically quantifying how depth enables more efficient approximation than shallow architectures [s:001]. Prior work on shallow networks showed that approximating $C^n$-functions on $d$-dimensional domains requires $\sim\epsilon^{-d/n}$ complexity, but deep networks' advantages remained poorly characterized [s:006]. The authors sought to prove that deep ReLU networks are more efficient for smooth functions in Sobolev spaces $\mathcal{W}^{n,\infty}([0,1]^d)$, measuring complexity by weights and computation units [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior approaches focused on VC-dimension bounds and nonlinear widths, which assume continuous parameter dependence on the approximated function [s:004][s:005]. These methods yielded lower bounds $\sim\epsilon^{-d/n}$ for shallow networks but couldn't capture deep networks' advantages because they don't account for adaptive architectures or recursive composition [s:011]. Existing results on deep networks (Mhaskar et al. 2016) used complex functional spaces with hierarchical dependencies, making bounds difficult to interpret [s:006]. The bottleneck was lacking a constructive mechanism showing how depth enables exponential efficiency gains for smooth functions.

## 3. What Solution Worked

The solution combined three key techniques: (1) the sawtooth function construction for fast squaring approximation, (2) approximate multiplication via chained squaring operations, and (3) partition-of-unity Taylor expansions for multivariate functions [s:025][s:028][s:033]. The sawtooth function $g(x)=2\sigma(x)-4\sigma(x-\frac{1}{2})+2\sigma(x-1)$ doubles its teeth count with each composition, enabling $O(\ln(1/\epsilon))$-depth approximation of $f(x)=x^2$ [s:027]. This extends to multiplication via the identity $xy = \frac{1}{2}[(x+y)^2 - x^2 - y^2]$, then to smooth functions via local Taylor polynomials on a grid [s:029][s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Sawtooth construction:** The tooth function $g:[0,1]\to[0,1]$ has $g_s$ with $2^{s-1}$ uniformly distributed teeth after $s$ compositions, enabling piecewise-linear interpolation refinement at each depth level [s:026].
2. **Squaring approximation:** The function $f_m$ (piecewise-linear interpolation of $x^2$ with $2^m+1$ breakpoints) approximates $f(x)=x^2$ with error $\epsilon_m=2^{-2m-2}$, implementable by depth $O(m)$ networks [s:026][s:027].
3. **Multiplication via squaring:** Using $xy = \frac{1}{2}[(x+y)^2 - x^2 - y^2]$, three instances of approximate squaring yield multiplication with $O(\ln(1/\epsilon)+\ln M)$ complexity [s:028][s:029].
4. **Taylor expansion on grid:** Partition $[0,1]^d$ into $(N+1)^d$ cells, approximate $f$ by degree-$(n-1)$ Taylor polynomials at grid points, achieving error $O(N^{-n})$ [s:033][s:034].
5. **Network implementation:** Each Taylor term $\phi_{\mathbf{m}}(\mathbf{x})(\mathbf{x}-\frac{\mathbf{m}}{N})^{\mathbf{n}}$ is a product of $d+n-1$ piecewise-linear factors, implementable via chained approximate multiplications [s:036].
6. **Final complexity:** With $N=\lceil\epsilon^{-1/n}\rceil$ and $\delta=\frac{\epsilon}{2^{d+n+1}d^n(N+1)^d}$, the full network achieves depth $O(\ln(1/\epsilon))$ and complexity $O(\epsilon^{-d/n}\ln(1/\epsilon))$ [s:032][s:039].

## 5. Concrete Walkthrough / Core Equation

Let's verify the sawtooth function identity: $g(x)=2\sigma(x)-4\sigma(x-\frac{1}{2})+2\sigma(x-1)$ produces a triangular tooth on $[0,1]$ with peak at $x=\frac{1}{2}$ [s:027].

```python
# [d:toy_check]
import numpy as np

def relu(x):
    return np.maximum(0, x)

def g(x):
    """Sawtooth tooth function: g(x) = 2σ(x) - 4σ(x-0.5) + 2σ(x-1)"""
    return 2*relu(x) - 4*relu(x - 0.5) + 2*relu(x - 1)

# Test on key points
x_test = np.array([0.0, 0.25, 0.5, 0.75, 1.0])
g_values = g(x_test)

# Verify: g(0)=0, g(0.25)=0.5, g(0.5)=1.0, g(0.75)=0.5, g(1)=0 (triangular tooth)
assert np.allclose(g_values, [0.0, 0.5, 1.0, 0.5, 0.0]), f"Expected [0, 0.5, 1.0, 0.5, 0], got {g_values}"

# Verify g is piecewise linear with slope ±2
assert np.allclose(g(0.1), 0.2) and np.allclose(g(0.9), 0.2), "Slopes should be ±2"
```

The function $g$ creates a triangular tooth with slope $+2$ on $[0,0.5]$ and slope $-2$ on $[0.5,1]$, peaking at $g(0.5)=0.5$ [d:toy_check].

## 6. Verification & Where It Breaks

The bounds are verified through constructive proofs: Theorem 1 achieves $O(\epsilon^{-d/n}\ln(1/\epsilon))$ complexity for $F_{d,n}$, while Theorem 5 proves a lower bound $\Omega(\epsilon^{-d/(9n)})$ for certain functions, showing the upper bound is nearly tight [s:013][s:032]. Theorem 6 establishes that fixed-depth networks require $\sim\epsilon^{-1/(2(L-2))}$ units, confirming depth's exponential advantage [s:013]. The method breaks for non-smooth functions (only $C^0$) where $\epsilon^{-d/n}$ becomes $\epsilon^{-d}$, and for adaptive architectures the bound $O(\frac{1}{\epsilon\ln(1/\epsilon)})$ in Theorem 2 falls below the nonlinear-widths lower bound, showing architecture selection matters [s:010][s:011].
