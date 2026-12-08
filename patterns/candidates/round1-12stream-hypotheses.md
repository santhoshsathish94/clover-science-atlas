# Cross-Stream Operator Hypotheses

## Analysis Method

I grouped the 12 operator cards by their structural mechanism (not just their class label), then searched for recurring deep patterns that span ≥3 distinct streams.

---

## Hypothesis 1: **Selective Amplification via Differential Cancellation**

> *Split a signal into parallel channels, apply a transformation that amplifies the target component while suppressing or canceling everything else, then recombine or subtract to isolate the signal of interest.*

| # | Stream | Card | Mechanism Alignment |
|---|--------|------|---------------------|
| 1 | **physics** | LIGO (interferometric_or_differential_sensing) | Split probe into two paths → differential subtraction cancels common-mode noise → amplify residual differential signal via resonant cavities |
| 2 | **economics** | DML (orthogonalization_or_debiasing) | Reformulate estimating equation so sensitivity to nuisance parameters vanishes to first order → decorrelate residual errors on independent data → isolate causal parameter |
| 3 | **neuroscience** | FFA (orthogonalization_or_debiasing) | Design targeted contrasts each eliminating exactly one alternative explanation → subtract away confounds → isolate face-selective signal |
| 4 | **cs** | Polar Codes (error_correction_or_polarization) | Combine/split copies through fixed kernel → drive sub-channels toward extremes → cancel useless channels → concentrate capacity on near-perfect ones |

**Proposed operator sketch:**
```
input: noisy composite signal S = target + nuisance
step 1: decompose S into parallel representations sensitive to target vs. nuisance differently
step 2: apply transformation that decorrelates or cancels nuisance contribution
step 3: recombine/subtract to yield amplified target estimate
guarantee: first-order nuisance sensitivity → zero (or second-order residual)
```

**Why this is non-trivial:** The four instances share the same *algebraic skeleton*—parallel decomposition + destructive interference of unwanted components—even though the domains (gravitational waves, causal inference, neuroimaging, coding theory) are maximally distant. The "orthogonalization" in economics and neuroscience is structurally identical to the "common-mode rejection" in physics.

---

## Hypothesis 2: **Dimensional or Representational Reframing to Dissolve Intractability**

> *Transform the problem into a different space (higher-dimensional embedding, eigenbasis, or alternative coordinate system) where an intractable operation becomes tractable or where a hidden dominant structure is revealed.*

| # | Stream | Card | Mechanism Alignment |
|---|--------|------|---------------------|
| 1 | **engineering** | Level-set methods (dimensional_lifting) | Embed lower-dimensional front into higher-dimensional scalar field → topology changes become smooth PDE evolution |
| 2 | **materials** | Monolayer MoS₂ (dimensional_lifting) | Confine to single layer → selectively raise heavy-mass state energies → reveal previously subdominant direct-gap transition as dominant |
| 3 | **mathematics** | Sensitivity Conjecture (change_of_representation) | Map Boolean hypercube problem to eigenvalue/linear-algebra framework → combinatorial bound becomes spectral inequality |
| 4 | **medicine** | HOMA (change_of_representation) | Reframe raw glucose/insulin measurements into a composite index → nonlinear physiological relationships become linearly interpretable |

**Proposed operator sketch:**
```
input: problem P in representation R where key operation is hard/singular
step 1: construct mapping φ: R → R' (lift, basis change, or reparameterization)
step 2: in R', the operation becomes smooth, spectral, or dominant-state-revealing
step 3: solve in R', project back to R if needed
key insight: the difficulty was an artifact of representation, not intrinsic
```

**Why this is non-trivial:** The engineering card literally lifts dimensions; the materials card lifts by *removing* a dimension (confinement); the math card lifts into spectral space; the medicine card lifts into a derived index space. All four share the meta-pattern: *the obstacle is representation-dependent, and a clever reframing is the solution itself.*

---

## Hypothesis 3: **Generate-and-Select via Cheap Proxy Scoring**

> *Replace a single expensive or sequential optimization with massive parallel generation of diverse candidates, then select the best via a cheap, fast, or noisy proxy evaluator.*

| # | Stream | Card | Mechanism Alignment |
|---|--------|------|---------------------|
| 1 | **ai-solved-science** | FunSearch (randomization_or_hashing) | Single-pass stochastic sampling burst → rank by cheap proxy score → recover quality without sacrificing diversity |
| 2 | **biology-genetics** | DESeq2 (empirical_bayes_shrinkage) | Generate noisy per-gene estimates → shrink toward global trend with calibrated prior → stabilize low-information items |
| 3 | **earth-climate** | Climate Sensitivity (decomposition_or_factorization) | Decompose into independently measurable axes → fit exponents per axis → recombine into predictive formula identifying dominant lever |
| 4 | **chemistry** | SchNet (equivariant_message_passing) | Generate continuous-filter kernels on-the-fly from pairwise distances → compose into smooth differentiable operator → cheap local evaluation replaces expensive global computation |

**Proposed operator sketch:**
```
input: search/estimation problem with expensive direct evaluation
step 1: generate many candidates or per-item estimates (cheap, parallel, noisy)
step 2: apply a fast proxy scorer or shrinkage prior that ranks/stabilizes
step 3: select or combine top-ranked items → quality emerges from volume + cheap filter
key insight: diversity of generation + cheapness of selection > sequential optimization
```

**Why this is non-trivial:** FunSearch explicitly does generate-then-rank. DESeq2 generates noisy estimates then stabilizes via empirical Bayes (a form of proxy-based selection). Climate sensitivity decomposes into cheap per-factor fits then recombines. SchNet replaces one expensive global interaction computation with many cheap local kernel evaluations composed together. The unifying pattern is *trading sequential expensive computation for parallel cheap computation + selection*.

---

## Summary Table

| Hypothesis | Core Pattern | Streams Covered | Confidence |
|------------|-------------|-----------------|------------|
| H1: Selective Amplification via Differential Cancellation | Parallel decomposition → nuisance cancellation → signal isolation | physics,
