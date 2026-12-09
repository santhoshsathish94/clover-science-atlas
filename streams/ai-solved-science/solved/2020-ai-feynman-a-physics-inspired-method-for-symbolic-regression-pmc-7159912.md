---
schema_version: '2.1'
id: PMC-7159912
kind: solved_problem
title: 'AI Feynman: A physics-inspired method for symbolic regression'
year: 2020
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: c34e8a3eb32a822c171b2fa26b5c55f77e2c505664352e79c1a75cd4b84a1f71
raw_observation:
  what_was_getting_in_the_way: The number of candidate symbolic expressions grows exponentially with string
    length, so brute-force search over all symbol strings "may take longer than the age of our universe"
    for any non-trivial physics equation [s:004].
  what_changed: The authors trained a neural network as a smooth interpolator of the mystery function,
    then used that network to detect hidden symmetries, separability, and other simplifying structure
    — recursively breaking a hard multi-variable problem into simpler sub-problems with fewer variables
    [s:006].
  what_moved: On 100 equations from the Feynman Lectures on Physics, AI Feynman discovered all 100, while
    the previous best publicly available software (Eureqa) cracked only 71; on a harder physics-based
    test set, the success rate jumped from 15% to 90% [s:002].
one_sentence_insight: Physics equations hide symmetries and separable structure that a neural network
  can detect, letting you shrink the search space before brute-forcing.
the_trick: Use a neural network not to produce the final formula, but as a diagnostic probe that reveals
  which variables can be eliminated or combined, then recursively re-launch the full algorithm on each
  simpler sub-problem [s:010]. The network acts as a smooth interpolator that can be evaluated at arbitrary
  points, enabling symmetry and separability tests that require function values outside the original dataset.
  Whenever a strategy successfully reduces the problem, a fresh instantiation of the entire six-strategy
  pipeline is launched on the simpler sub-problem, chaining reductions until brute-force search becomes
  tractable.
counterfactual: Without the neural-network-driven symmetry and separability detection, even equations
  like Newton's law of gravitation with nine variables would remain intractable for brute-force search,
  because the combinatorial explosion of symbol strings makes exhaustive enumeration hopeless [s:012].
enabling_conditions:
- Physics equations typically possess exploitable structural properties — dimensional analysis, symmetries,
  separability, or low-order polynomial structure — that can be systematically detected before search.
- A neural network with sufficient capacity (six hidden layers, softplus activations) can approximate
  the mystery function to RMS validation errors between 10^-3 and 10^-5 times the function's RMS value,
  enabling derivative-free tests at arbitrary input points [s:025].
- The recursive architecture allows each successful simplification to trigger a fresh full-algorithm run
  on the reduced sub-problem, chaining multiple reduction strategies until the remaining search space
  is small enough for brute-force enumeration [s:010].
problem_structure:
  objects: A table of numerical data points {x_1, ..., x_n, y} where y = f(x_1, ..., x_n), with f being
    an unknown composition of elementary functions (+, -, *, /, sqrt, exp, log, sin, cos, arcsin, tanh)
    over between one and nine independent variables [s:038].
  unknown: The correct symbolic expression for the unknown function f, matching the data to within noise
    tolerance (RMS errors ranging from 10^-5 to 10^-2) [s:040].
  constraints: The number of candidate symbol strings grows exponentially with expression length, making
    exhaustive search intractable [s:004]. The function may be observed only through noisy data points,
    and the search space is discrete and combinatorial rather than continuous.
  objective: Discover the exact symbolic expression f' such that algebraic simplification of f' - f produces
    zero, verified via symbolic computation (Mathematica Simplify or SymPy simplify) [s:037].
  regime: Multi-variable symbolic regression with up to nine independent variables, where the target function
    is a composition of elementary mathematical functions and data may contain noise at the 10^-5 to 10^-2
    level [s:038][s:040].
  invariants: Physics equations typically conserve dimensional consistency (unit exponents on both sides
    must match), may exhibit translational or scaling symmetries in subsets of variables, and often decompose
    into separable factors or sums — structural properties that remain invariant regardless of the specific
    numerical values in the data table [s:006][s:014].
failed_attempts:
- approach: Genetic algorithms (Eureqa) treating symbolic regression as flat optimization over exponentially
    large discrete space
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Genetic algorithms like Eureqa replace brute-force search with biology-inspired mutation,
    selection, and recombination strategies, but they still treat the search as a flat optimization over
    an exponentially large discrete space without exploiting the structural simplifying properties — symmetries,
    separability, low-order polynomial structure, and dimensional constraints — that physics equations
    typically possess [s:005][s:006]. Eureqa solved 71 out of 100 Feynman Lectures equations but failed
    on 29, and on a more difficult physics-based test set its success rate was only 15% [s:002].
  span: s:005
operator_interface:
  requires:
  - A tabular dataset of input-output pairs for a black-box function with a bounded number of input variables
  - The target function exhibits at least one exploitable structural property (symmetry, separability,
    dimensional reduction, or low-order polynomial form)
  - A smooth, differentiable interpolant of the function can be learned to sufficient accuracy from the
    available data
  produces:
  - A recursively decomposed set of sub-problems each with fewer variables or simpler structure, amenable
    to brute-force or closed-form solution
  - A discovered symbolic expression for the original function, assembled bottom-up from sub-problem solutions
  conflicts_with:
  - Functions lacking all six exploitable structural properties (no symmetry, no separability, no dimensional
    structure, no polynomial component, high compositional depth) where the algorithm falls through to
    brute-force search alone
  - Functions whose complexity exceeds the neural network's expressibility or where the network converges
    to poor local minima, degrading all downstream structural tests
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'The algorithm recursively partitions a high-variable problem into a cascade
    of lower-variable sub-problems via six ordered strategies (dimensional analysis, polynomial fitting,
    brute-force enumeration, neural-network probing, symmetry detection, separability detection). Each
    successful strategy reduces the variable count or expression complexity, and the full algorithm is
    re-launched on each simpler sub-problem, creating a recursive decomposition tree whose depth equals
    the number of structural properties exploited.

    '
  abstract_form: 'Recursively decompose a high-dimensional symbolic search problem into simpler sub-problems
    by using a learned smooth interpolant as a diagnostic probe to detect exploitable structural properties
    (symmetries, separability, dimensional constraints, polynomial forms), then re-launch the full algorithm
    on each reduced sub-problem until brute-force search becomes tractable.

    '
  before_state: 'A black-box function f(x₁, …, xₙ) given only as a table of numerical input-output pairs,
    with n potentially large enough that exhaustive symbolic enumeration over candidate expressions is
    computationally intractable (search space grows exponentially with expression length).

    '
  obstacle: 'The number of candidate symbolic expressions grows exponentially with string length, making
    brute-force search over all possible formulas infeasible for any non-trivial multi-variable function
    — even equations with nine variables require search spaces larger than could be enumerated in a cosmological
    timescale.

    '
  transformation: 'Train a neural network as a smooth, differentiable interpolant of f at arbitrary input
    points. Use the interpolant to systematically test for six structural properties: (1) dimensional
    analysis to reduce variable count, (2) low-order polynomial fitting after transformations, (3) brute-force
    symbolic search on short expressions, (4) translational and scaling symmetry detection (checking whether
    variable pairs can be replaced by sums, differences, products, or ratios), (5) additive separability
    (f = g + h), and (6) multiplicative separability (f = g · h). When any property is detected, the problem
    is reduced to one or more simpler sub-problems, and the full algorithm is recursively re-launched
    on each sub-problem.

    '
  invariant_exploited: 'Physics equations and many structured functions are not arbitrary — they hide
    exploitable invariants: translational and scaling symmetries (f invariant under xᵢ → xᵢ + a or xᵢ
    → λxᵢ), additive and multiplicative separability (f factors or splits across variable subsets), dimensional
    constraints (unit-consistency reduces independent variable count), and low-order polynomial structure
    (often after simple transformations like squaring or logarithming). The neural network serves as a
    universal differentiable probe that can evaluate f at arbitrary points, enabling algebraic tests of
    these invariants that require off-grid evaluations impossible with the original discrete dataset alone.

    '
  cost_paid: 'Neural network training cost (six hidden layers, 100K data points, 100 epochs with Adam
    optimizer) plus the cost of recursive re-launching of the full algorithm at each decomposition step.
    The neural network''s finite expressibility imposes a precision floor: validation RMS errors range
    from 10⁻³ to 10⁻⁵ times the function''s RMS value, which sets the detection thresholds for symmetry
    (ε_sym = 7ε_NN) and separability (ε_sep = 10ε_NN) tests. Functions lacking all six structural properties
    fall through to brute-force search alone, paying the full exponential cost with no decomposition benefit.

    '
  preconditions:
  - The target function must exhibit at least one of the six exploitable structural properties (dimensional
    reducibility, polynomial form, short symbolic expression, translational/scaling symmetry, additive
    separability, or multiplicative separability) at some level of the recursive decomposition
  - A smooth neural network interpolant must achieve sufficient accuracy (RMS error below the detection
    thresholds) to reliably distinguish true structural properties from noise
  - The function must be evaluable at arbitrary off-grid input points, which the neural network provides
    but the original discrete dataset does not
  failure_modes:
  - Functions lacking all six structural properties (no dimensional structure, no polynomial component,
    no symmetry, no separability, high compositional complexity) fall through to brute-force search, which
    remains exponentially intractable
  - Neural network convergence to poor local minima or insufficient expressibility degrades the accuracy
    of all downstream structural tests, causing false negatives in symmetry and separability detection
  - Recursive decomposition can fail if a sub-problem's structural properties are masked by the transformation
    applied at a higher level, requiring the algorithm to backtrack or try alternative transformations
sources:
- id: PMC-7159912
  title: 'AI Feynman: A physics-inspired method for symbolic regression'
  url: https://doi.org/10.1126/sciadv.aay2631
solves:
- P-ai-feynman-a-physics-inspired-method-for-symbolic-regres
uses:
- neural-network-as-structural-probe
breaks_obstacle:
- exponential-search-space-combinatorial-explosion
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2d973c21311b
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.64
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The number of candidate symbolic expressions grows exponentially with string length, so brute-force search over all symbol strings "may take longer than the age of our universe" for any non-trivial physics equation [s:004].
- **What Changed:** The authors trained a neural network as a smooth interpolator of the mystery function, then used that network to detect hidden symmetries, separability, and other simplifying structure — recursively breaking a hard multi-variable problem into simpler sub-problems with fewer variables [s:006].
- **What Moved:** On 100 equations from the Feynman Lectures on Physics, AI Feynman discovered all 100, while the previous best publicly available software (Eureqa) cracked only 71; on a harder physics-based test set, the success rate jumped from 15% to 90% [s:002].
- **One-Sentence Insight:** Physics equations are rarely arbitrary — they hide symmetries, separability, and dimensional structure that a neural network can detect, letting you shrink the search space before brute-forcing [s:008].
- **The Trick:** Use a neural network not to produce the final formula, but as a diagnostic probe that reveals which variables can be eliminated or combined, then recursively re-launch the full algorithm on each simpler sub-problem [s:010].
- **Counterfactual:** Without the neural-network-driven symmetry and separability detection, even equations like Newton's law of gravitation with nine variables would remain intractable for brute-force search, because the combinatorial explosion of symbol strings makes exhaustive enumeration hopeless [s:012].

## 1. What Was the Problem?

Symbolic regression asks: given a table of numbers where each row is $\{x_1, \ldots, x_n, y\}$ with $y = f(x_1, \ldots, x_n)$, discover the correct symbolic expression for the unknown function $f$ [s:003]. This is the same task Kepler faced in 1601 when he spent four years and roughly 40 failed attempts fitting Mars orbit data to ovoid shapes before discovering the ellipse [s:003]. The problem is likely NP-hard in principle, because encoding functions as strings of symbols means the number of candidate strings grows exponentially with string length [s:004]. Special cases like linear regression (affine functions) or polynomial fitting reduce to solving systems of linear equations, but the general symbolic regression problem — where $f$ could be any composition of elementary functions — remains unsolved [s:004]. The challenge is not just finding *any* fit, but finding the *correct symbolic expression* that matches the data, optionally in the presence of noise [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The dominant prior approach was genetic algorithms, notably implemented in the commercial Eureqa software, which replace brute-force search with biology-inspired strategies of mutation, selection, inheritance, and recombination [s:005]. These algorithms work by treating useful symbol strings as "genes" that can form part of a candidate formula or program [s:005]. While genetic algorithms have been successfully applied to antenna design, vehicle routing, robot navigation, code breaking, and program synthesis, they still struggle with the combinatorial explosion inherent in symbolic regression [s:005]. The core bottleneck is that Eureqa and similar tools treat the search as a flat optimization over an exponentially large discrete space, without exploiting the structural simplifying properties that physics equations typically possess — symmetries, separability, low-order polynomial structure, and dimensional constraints [s:006]. Eureqa solved 71 out of 100 Feynman Lectures equations but failed on 29, and on a more difficult physics-based test set its success rate was only 15% [s:002]. The missing ingredient was a systematic way to detect and exploit hidden simplicity in the data before launching a search [s:006].

## 3. What Solution Worked

AI Feynman combines neural network fitting with a suite of physics-inspired techniques in a recursive algorithm that tries six strategies in turn [s:007]. The six strategies exploit specific simplifying properties common in physics: (1) dimensional analysis to reduce variables, (2) polynomial fitting for low-degree expressions, (3) brute-force symbolic search over short expressions, (4) neural network approximation to enable further tests, (5) translational and scaling symmetry detection via the neural network, and (6) additive and multiplicative separability detection via the neural network [s:008]. When a strategy successfully transforms the problem, the resulting simpler sub-problems are recursively fed back into fresh instantiations of the full algorithm [s:010]. The neural network is a six-hidden-layer feed-forward network with softplus activations (128 neurons in the first three layers, 64 in the last three), trained on 100,000 data points for 100 epochs with Adam optimizer and weight decay of $10^{-2}$ [s:024]. The algorithm achieved 100% success on the 100 Feynman Lectures equations and improved the state-of-the-art success rate on a harder physics test set from 15% to 90% [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Dimensional analysis** reduces the number of independent variables by requiring unit consistency on both sides of the equation. The method constructs a matrix $M$ of unit exponents, solves $Mp = b$, and uses the null space of $M$ to define dimensionless variables, typically reducing a nine-variable problem to six or fewer [s:014]. The choice of null-space basis is optimized to make the new variables depend on as few original variables as possible, yielding integer powers that are easier to discover [s:015].

2. **Polynomial fitting** tests whether the mystery (or a transformed version of it) is a low-order polynomial of degree up to $d_{\max} = 4$, solving a system of linear equations for the coefficients and declaring success if the RMS error drops below threshold $\epsilon_p$ [s:016]. Transformations like squaring, inverting, or taking logarithms of the dependent variable are applied first, because many physics formulas become polynomials only after such transformations — for example, the 3D Euclidean distance formula becomes a simple polynomial once squared [s:032].

3. **Brute-force symbolic search** enumerates all syntactically correct symbol strings in reverse Polish notation, trying shorter strings first and using a description-length criterion to penalize overfitting in the discrete search space [s:018]. Three symbol subsets are tried in turn to balance alphabet size against expression length, and two variants automatically solve for multiplicative or additive constants [s:020].

4. **Neural network fitting** provides a smooth, differentiable interpolant of the mystery function at arbitrary input points, enabling tests that require evaluating $f$ at points not in the original dataset — such as checking whether $f(x_1, x_2) = f(x_1 + a, x_2 + a)$ for various $a$ [s:023]. The network achieves RMS validation errors between $10^{-3} f_{\text{rms}}$ and $10^{-5} f_{\text{rms}}$ across the tested equations [s:025].

5. **Symmetry detection** uses the neural network to test whether any pair of input variables can be replaced by their difference, sum, product, or ratio without changing the output, each corresponding to a translational or scaling symmetry [s:027]. When found, the problem is reduced by one variable and re-launched recursively [s:027].

6. **Separability detection** uses the neural network to test whether the function factors as $f(x_1, x_2) = g(x_1)h(x_2)$ (multiplicative) or $f(x_1, x_2) = g(x_1) + h(x_2)$ (additive), splitting the problem into two independent sub-problems each with fewer variables [s:028]. For multiplicative separability, the non-separability measure $\Delta_{\text{sep}}$ is computed and compared against a threshold of 10 times the neural network validation error [s:029].

7. **Recursive re-launching** is the key architectural choice: whenever a module successfully transforms the mystery into a simpler one, a fresh instantiation of the entire algorithm is launched on the simpler sub-problem, which may itself trigger further dimensional analysis, symmetry detection, or separability splitting [s:010]. This recursive structure is what makes the algorithm tractable on problems like Newton's gravitation with nine variables, which is solved by chaining dimensional analysis, two translational symmetry detections, multiplicative separability, and polynomial fitting [s:012].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example inspired by the separability test described in the paper: suppose we have a function $f(x_1, x_2) = g(x_1) \cdot h(x_2)$ where $g(x_1) = x_1^2$ and $h(x_2) = \sin(x_2)$ [d:toy_check]. The paper's separability test checks whether $\Delta_{\text{sep}} = \frac{f(x_1, c_2) \cdot f(c_1, x_2)}{f(c_1, c_2) \cdot f(x_1, x_2)}$ equals 1 for all data points, where $c_1, c_2$ are the means of $x_1, x_2$ [s:029]. If $\Delta_{\text{sep}} = 1$, the function is multiplicatively separable and can be split into two univariate sub-problems [s:029]. Below is a deterministic numpy check verifying that $\Delta_{\text{sep}}$ vanishes (equals 1) for a multiplicatively separable function:

```python
# [d:toy_check]
import numpy as np

# Define a multiplicatively separable function f(x1, x2) = x1^2 * sin(x2)
def f(x1, x2):
    return x1**2 * np.sin(x2)

# Fixed test points
x1 = np.array([1.0, 2.0, 3.0, 4.0])
x2 = np.array([0.5, 1.0, 1.5, 2.0])

# Constants c1, c2 = means of x1, x2 (as described in [s:029])
c1 = np.mean(x1)
c2 = np.mean(x2)

# Compute Delta_sep = f(x1,c2)*f(c1,x2) / (f(c1,c2)*f(x1,x2))
numerator = f(x1, c2) * f(c1, x2)
denominator = f(c1, c2) * f(x1, x2)
delta_sep = numerator / denominator

# For a multiplicatively separable function, delta_sep should be exactly 1
assert np.allclose(delta_sep, 1.0), f"Separability test failed: {delta_sep}"
print("Delta_sep =", delta_sep)  # Should all be 1.0
```

This confirms the algebraic identity that for any $f(x_1, x_2) = g(x_1)h(x_2)$, the ratio $\frac{f(x_1, c_2) \cdot f(c_1, x_2)}{f(c_1, c_2) \cdot f(x_1, x_2)} = \frac{g(x_1)h(c_2) \cdot g(c_1)h(x_2)}{g(c_1)h(c_2) \cdot g(x_1)h(x_2)} = 1$, which is exactly the test the AI Feynman algorithm uses to detect multiplicative separability [s:029].

## 6. Verification & Where It Breaks

The algorithm was verified on 100 equations from the Feynman Lectures on Physics, with all 100 solved correctly — a mystery function $f$ is deemed correctly solved if algebraic simplification of $f' - f$ using Mathematica's `Simplify` or SymPy's `simplify` produces zero [s:037]. The database (FSReD) includes data tables, unit tables, and ground-truth equations for each mystery, with equations involving between one and nine independent variables and elementary functions including $+, -, *, /, \sqrt{}, \exp, \log, \sin, \cos, \arcsin$, and $\tanh$ [s:038]. Noise tolerance varies by equation, ranging from $10^{-5}$ to $10^{-2}$, and the algorithm successfully solves equations even with noise at these levels [s:040]. The neural network's validation error sets the precision thresholds for symmetry ($\epsilon_{\text{sym}} = 7\epsilon_{\text{NN}}$) and separability ($\epsilon_{\text{sep}} = 10\epsilon_{\text{NN}}$) detection, which roughly optimizes performance [s:027]. Where the algorithm breaks down: functions that lack any of the six exploitable properties (no dimensional structure, no polynomial component, no symmetry, no separability, high compositional complexity) would fall through to brute-force search alone, which "would, in many cases, take longer than the age of our universe" [s:017]. The neural network's limited expressibility and convergence to local minima also impose a floor on achievable accuracy, with practical RMS errors between $10^{-3}$ and $10^{-5}$ times the function's RMS value [s:025].
