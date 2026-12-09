---
schema_version: '2.1'
id: PMC-3329765
kind: solved_problem
title: 'MrBayes 3.2: Efficient Bayesian Phylogenetic Inference and Model Choice Across
  a Large Model Space'
year: 2012
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 5f1dc242def8992ebb1c27108ef0184c77bd2c6f4924a0e05e5610522dc806ce
one_sentence_insight: MrBayes 3.2 unified convergence diagnostics, GPU-accelerated
  likelihood, model-jumping, stepping-stone marginal likelihood, relaxed clocks, and
  species-tree coalescent into a single coherent MCMC pipeline.
the_trick: 'Rather than solving each sub-problem—convergence, speed, model selection,
  dating—with separate tools, MrBayes 3.2 wove them all into the same MCMC machinery:
  stepping-stone marginal likelihood estimation reuses the full MCMC engine including
  Metropolis coupling and convergence diagnostics, and model-jumping samples across
  all 203 time-reversible rate matrices during the same run. This means every new
  capability inherits the existing convergence checks and parallelism rather than
  requiring independent validation.'
counterfactual: Without these integrations, users would still need to select a substitution
  model a priori, run separate software for species trees, and rely on the noisy harmonic-mean
  estimator for Bayes factors, leaving convergence unmonitored and likelihood calculations
  bottlenecked on a single CPU core.
enabling_conditions:
- Streaming SSE instructions available on modern x86 CPUs for low-level parallelization
- BEAGLE library providing GPU-accelerated likelihood computation
- MPI support for distributing independent chains across processors
- MCMC framework flexible enough to host model-jumping and stepping-stone as additional
  proposal layers
- Multispecies coalescent algorithms rewritten for speed and native integration
problem_structure:
  objects: Phylogenetic tree topologies (bipartitions/splits), substitution-model
    rate matrices (203 time-reversible nucleotide matrices), branch lengths, node
    ages, relaxed-clock rate multipliers, species-tree coalescent parameters, and
    marginal likelihood integrals over power posteriors.
  unknown: The joint posterior distribution over tree topologies, branch lengths,
    substitution models, divergence times, and species-tree parameters given sequence
    data, plus the marginal likelihood for model comparison.
  constraints: MCMC chains must converge to the same posterior (monitored via ASDSF,
    PSRF, ESS); likelihood calculations are dominated by scalar arithmetic over large
    alignment matrices; model space is discrete (203 rate matrices) and must be explored
    stochastically; relaxed clocks require node calibrations and birth-death priors;
    species-tree inference requires integrating over gene-tree uncertainty under the
    coalescent.
  objective: Efficiently sample from the joint posterior over trees, models, and times;
    quantify convergence quantitatively; estimate marginal likelihoods accurately
    for Bayesian model choice; and accelerate likelihood computation to make large
    analyses tractable.
  regime: Large nucleotide or codon alignments (hundreds to thousands of taxa) under
    realistic multi-model, multi-locus, relaxed-clock scenarios where single-chain
    scalar CPU computation is prohibitively slow.
  invariants: Split frequencies across independent runs should agree at convergence
    (ASDSF → 0); PSRF should approach 1.0; effective sample size should exceed thresholds;
    the posterior distribution over substitution models is the target of model-jumping
    proposals; power posteriors bridge continuously from posterior to prior in stepping-stone
    estimation.
failed_attempts:
- approach: Convergence assessment by visual inspection or absence of quantitative
    diagnostics in MrBayes 3.0
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without a quantitative metric like ASDSF, users could not reliably
    determine whether independent MCMC runs had reached the same posterior distribution,
    making results suspect and convergence claims unverifiable.
  span: s:005
- approach: Single-threaded scalar CPU likelihood computation in MrBayes 3.0
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Likelihood computation—the dominant cost in phylogenetic MCMC—was
    confined to scalar CPU arithmetic with no parallelism, so codon and amino-acid
    models in particular crawled, making large analyses painfully slow.
  span: s:009
- approach: Fixed a priori substitution model selection with no integration over model
    uncertainty
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Users had to pick a substitution model before the analysis began,
    with no way to integrate over model uncertainty during the MCMC run itself, forcing
    commitment to a single model regardless of data support.
  span: s:019
- approach: Harmonic-mean estimator for Bayes factors
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The harmonic mean of likelihoods was known to be a poor and noisy
    estimator of marginal likelihood, yet no more accurate alternative was available
    inside the software, leaving Bayesian model choice unreliable.
  span: s:020
- approach: External software (BEST) for species-tree coalescent inference
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Relaxed clock models and species-tree coalescent were either missing
    or required external software (BEST) that remained slow and computationally demanding,
    fragmenting the analysis pipeline.
  span: s:018
operator_interface:
  requires:
  - A parametric probabilistic model with a computable likelihood function over discrete
    and continuous parameters
  - Multiple independent sampler chains (or a single chain with Metropolis-coupled
    heated runs)
  - A discrete model space (finite set of candidate sub-models) for model-jumping
    or stepping-stone comparison
  produces:
  - Posterior distribution samples over tree topologies, continuous parameters, and
    discrete model indices simultaneously
  - Quantitative convergence diagnostics (ASDSF, PSRF, ESS) certifying inter-chain
    agreement
  - Marginal likelihood estimates via power-posterior stepping-stone for Bayesian
    model comparison
  conflicts_with:
  - Analyses requiring within-chain multithreading (MPI parallelism is chain-level
    only)
  - Soft or probabilistic topological constraints (constraint system is binary on/off)
  - Very large datasets where stepping-stone power-posterior sampling becomes computationally
    prohibitive
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A suite of previously separate inference sub-problems (convergence
    assessment, likelihood acceleration, model averaging, marginal likelihood estimation,
    and heterogeneous model integration) is unified into a single Markov-chain Monte
    Carlo pipeline by reusing the same sampler engine, parallelization infrastructure,
    and diagnostic machinery for each sub-problem.

    '
  before_state: 'Multiple independent computational sub-problems—convergence monitoring,
    likelihood evaluation, model selection, model averaging, and specialized model
    classes (relaxed clocks, coalescent species trees)—each require separate software,
    separate parameter tuning, and separate convergence criteria, with no shared infrastructure
    or diagnostics.

    '
  obstacle: 'Each sub-problem was addressed by a distinct tool with its own input
    format, convergence criterion, and computational bottleneck, forcing users to
    run and reconcile multiple pipelines and leaving key gaps (no quantitative convergence
    metric, no GPU acceleration, noisy marginal-likelihood estimator, rigid a-priori
    model choice) unresolved in any single tool.

    '
  transformation: 'Redesign the core MCMC engine so that (1) convergence diagnostics
    are computed on-the-fly across parallel chains, (2) likelihood evaluation is delegated
    to hardware accelerators (SIMD, GPU) behind a uniform interface, (3) discrete
    model indices become additional MCMC dimensions sampled by reversible-jump proposals,
    (4) marginal likelihood is estimated by reusing the same power-posterior MCMC
    machinery (stepping-stone), and (5) heterogeneous model classes (relaxed clocks,
    coalescent) are expressed as additional parameters within the same state vector.

    '
  invariant_exploited: 'The MCMC stationary distribution is invariant to the dimensionality
    of the parameter space; adding discrete model indices, power-posterior temperature
    ladders, or clock/coalescent parameters does not break the Markov chain''s ability
    to converge to the correct posterior, so all sub-problems can share one sampler.

    '
  cost_paid: 'Stepping-stone marginal likelihood requires running MCMC at multiple
    intermediate power-posterior temperatures, multiplying wall-clock cost; GPU acceleration
    requires compatible hardware; model-jumping increases per-step computation; MPI
    parallelism is limited to chain count with no within-chain threading.

    '
  preconditions:
  - A computable likelihood function for each candidate sub-model
  - A finite, enumerable set of discrete sub-models for model-jumping or stepping-stone
    comparison
  - Access to parallel hardware (multiple cores or GPUs) to benefit from the unified
    parallelization
  failure_modes:
  - Convergence diagnostics (ASDSF, PSRF) confirm inter-chain agreement but cannot
    certify discovery of the global posterior mode
  - Stepping-stone becomes computationally prohibitive for very large datasets or
    very large power-posterior ladders
  - Parsimony-biased tree proposals have only tentative empirical validation, so their
    convergence benefit is not guaranteed
  - Binary (on/off) topological constraints cannot express soft probabilistic priors
    on tree structure
sources:
- id: PMC-3329765
  title: 'MrBayes 3.2: Efficient Bayesian Phylogenetic Inference and Model Choice
    Across a Large Model Space'
  url: https://doi.org/10.1093/sysbio/sys029
solves:
- P-mrbayes-3-2-efficient-bayesian-phylogenetic-inference-an
uses:
- markov_chain_monte_carlo_posterior_sampling
- metropolis_coupled_parallel_chains
- power_posterior_stepping_stone_marginal_likelihood
- streaming_simd_parallelization
- gpu_offloaded_likelihood_evaluation
breaks_obstacle:
- unquantified_mcmc_convergence
- single_thread_likelihood_bottleneck
- rigid_a_priori_model_selection
- noisy_harmonic_mean_bayes_factor_estimator
depends_on: []
combines_with:
- PMC-4271533
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 65.19
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** MrBayes 3.2 transformed Bayesian phylogenetic inference from a slow, single-chain, single-model exercise into a massively parallel, multi-model, GPU-accelerated framework that integrates relaxed clocks, species-tree coalescent, and Bayesian model choice into one coherent MCMC pipeline [s:001][s:019].
- **The Trick:** Rather than solving each sub-problem (convergence, speed, model selection, dating) with separate tools, MrBayes 3.2 wove them all into the same MCMC machinery—stepping-stone marginal likelihood estimation reuses the full MCMC engine including Metropolis coupling and convergence diagnostics, and model-jumping samples across all 203 time-reversible rate matrices during the same run [s:019][s:020].
- **Counterfactual:** Without these integrations, users would still need to select a substitution model a priori, run separate software for species trees (like BEST), and rely on the noisy harmonic-mean estimator for Bayes factors, leaving convergence unmonitored and likelihood calculations bottlenecked on a single CPU core [s:005][s:018][s:020].

## 1. What Was the Problem?
Bayesian phylogenetic inference using MCMC had become the dominant paradigm in statistical phylogenetics by the late 2000s, but the software supporting it—MrBayes 3.0, released in 2003—had fallen behind the rapid advances in both evolutionary modeling and computational methods [s:002][s:003]. The explosion of probabilistic evolutionary models (relaxed clocks, species-tree coalescent, codon models) meant that the old software could not represent the models biologists actually wanted to fit [s:003]. At the same time, MCMC convergence remained a persistent practical headache: users had no built-in quantitative diagnostics to tell them whether their chains had actually explored the posterior, and likelihood calculations were bottlenecked on single-threaded CPU code, making large or complex analyses painfully slow [s:005][s:009]. Bayesian model choice via Bayes factors was hampered by the noisy harmonic-mean estimator, yet no more accurate alternative was available inside the software [s:019][s:020]. MrBayes 3.2 was built to close every one of these gaps simultaneously [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck was not any single algorithmic deficiency but a compounding set of practical limitations in MrBayes 3.0. First, convergence assessment was essentially absent: without a quantitative metric like the average standard deviation of split frequencies (ASDSF), users could not reliably determine whether independent MCMC runs had reached the same posterior distribution, making results suspect [s:005][s:006]. Second, likelihood computation—the dominant cost in phylogenetic MCMC—was confined to scalar CPU arithmetic with no parallelism, so codon and amino-acid models in particular crawled [s:009]. Third, the model space was rigid: users had to pick a substitution model before the analysis began, with no way to integrate over model uncertainty during the MCMC run itself [s:019]. Fourth, relaxed clock models and species-tree coalescent were either missing or required external software (BEST) that remained "slow and computationally demanding" [s:013][s:018]. Finally, Bayes factor estimation via the harmonic mean of likelihoods was known to be a poor estimator, yet no more accurate alternative was available inside the software [s:020]. Each of these gaps individually could stall an entire research program [s:004].

## 3. What Solution Worked
MrBayes 3.2 addressed every bottleneck through a unified redesign of the MCMC engine [s:004]. For convergence, it introduced ASDSF as a built-in quantitative diagnostic, plus PSRF for branch lengths, node times, and model parameters, and effective sample size reporting—all computed on the fly across parallel runs [s:005][s:006][s:007]. For speed, it added streaming SSE instructions for low-level CPU parallelization (roughly 2× speedup) and integrated the BEAGLE library to delegate likelihood calculations to GPUs, achieving speedups of more than 50× for codon problems [s:009]. For model uncertainty, it implemented Bayesian model-jumping across all 203 time-reversible rate matrices, available in every model where a 4×4 nucleotide component exists [s:019]. For model comparison, it replaced the noisy harmonic-mean estimator with the stepping-stone method, which samples from a series of power posteriors connecting the posterior to the prior [s:020]. For relaxed clocks, it added three distinct models (CPP, TK02, IGR) with node calibration and an expanded birth–death prior [s:013][s:017]. For species trees, it fully integrated the multispecies coalescent model directly into MrBayes, eliminating the need for external BEST software [s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Convergence diagnostics built in.** ASDSF compares split frequencies across independent runs and should approach 0.0; PSRF compares within-run vs. between-run variance and should approach 1.0; effective sample size is reported for single-run checks [s:005][s:006][s:007].
2. **New MCMC proposals accelerate mixing.** Subtree-swapping moves, extended subtree-pruning-and-regrafting, and parsimony-biased proposals improve tree-space exploration; auto-tuning adjusts proposal parameters to hit a target acceptance frequency automatically [s:008].
3. **Likelihood speed via SSE and BEAGLE.** Streaming SSE instructions parallelize arithmetic at the CPU level; BEAGLE offloads computation to GPUs, yielding speedups of more than 50× for codon models [s:009].
4. **MPI parallelization across chains.** Multiple simultaneous runs (heated and non-heated chains) are distributed across processors, and MPI can be combined with BEAGLE for layered parallelism [s:010].
5. **Checkpointing preserves long runs.** All parameter samples are written to a `.ckp` file at user-defined intervals, allowing restart without loss [s:011].
6. **Model-jumping integrates substitution-model uncertainty.** The MCMC samples across all 203 time-reversible rate matrices according to their posterior probability, available in nucleotide, doublet, and codon models [s:019].
7. **Stepping-stone replaces harmonic mean for Bayes factors.** Power posteriors bridge the posterior and prior, and the full MCMC machinery (convergence diagnostics, Metropolis coupling) is reused [s:020].
8. **Relaxed clocks and dating added.** Three relaxed clock models (CPP, TK02, IGR) with node calibration and expanded birth–death priors enable molecular dating directly within MrBayes [s:013][s:014][s:015][s:016][s:017].
9. **Multispecies coalescent fully integrated.** Species-tree inference from multiple gene trees is now native, with rewritten algorithms for speed [s:018].

## 5. Concrete Walkthrough / Core Equation
We illustrate the ASDSF convergence diagnostic with a tiny toy example. Suppose we have two independent MCMC runs, each producing a set of splits (bipartitions) with observed frequencies. The ASDSF is the average, across all qualifying splits, of the standard deviation of split frequencies between the two runs [s:006]. We consider three splits, each appearing in both runs with the following frequencies:

- Split A: run 1 = 0.90, run 2 = 0.88 [d:toy_check]
- Split B: run 1 = 0.50, run 2 = 0.52 [d:toy_check]
- Split C: run 1 = 0.05, run 2 = 0.04 (excluded because its frequency in both runs falls below the default cutoff of 0.10) [s:006][d:toy_check]

Only splits A and B qualify (frequency ≥ 0.10 in at least one run). The ASDSF is the average of the standard deviations of the two frequency pairs [s:006][d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Split frequencies from two independent MCMC runs
splits = {
    "A": (0.90, 0.88),
    "B": (0.50, 0.52),
    "C": (0.05, 0.04),  # below cutoff
}
cutoff = 0.10  # default cutoff from MrBayes [s:006]

# Filter splits: include if frequency >= cutoff in at least one run
qualifying = {k: v for k, v in splits.items() if max(v) >= cutoff}

# Compute ASDSF: average of standard deviations of split frequencies
std_devs = [np.std(v) for v in qualifying.values()]
ASDSF = np.mean(std_devs)

# Verify: only splits A and B qualify
assert set(qualifying.keys()) == {"A", "B"}, "Cutoff filtering failed"

# Verify: ASDSF equals mean of std([0.90,0.88]) and std([0.50,0.52])
expected = (np.std([0.90, 0.88]) + np.std([0.50, 0.52])) / 2
assert np.isclose(ASDSF, expected), f"ASDSF mismatch: {ASDSF} vs {expected}"

# Verify: ASDSF is small (converged runs should give near-zero ASDSF)
assert ASDSF < 0.02, f"ASDSF too large for converged runs: {ASDSF}"

print(f"Qualifying splits: {list(qualifying.keys())}")
print(f"ASDSF = {ASDSF:.6f} (should approach 0.0 for converged runs)")
```

The ASDSF value is approximately 0.01, well below any reasonable convergence threshold, confirming that these two runs have sampled similar split frequencies [s:006][d:toy_check].

## 6. Verification & Where It Breaks
MrBayes 3.2's convergence diagnostics (ASDSF, PSRF, effective sample size) provide quantitative checks that were absent in earlier versions, but they are still heuristics: ASDSF approaching 0.0 does not guarantee the chain has found the global optimum, only that independent runs agree [s:006][s:007]. The stepping-stone method for marginal likelihood estimation is more accurate than the harmonic mean but is "computationally more demanding," so it may be impractical for very large datasets [s:020]. The parsimony-biased tree proposals are described as having "tentative empirical results," meaning their convergence benefits are not yet fully characterized [s:008]. The MPI parallelization is limited to the total number of chains—there is no within-chain multithreading—so a single long chain cannot be accelerated by adding more cores [s:010]. Constraints on tree topology are binary (on or off) and cannot be associated with probabilities, limiting their expressiveness for soft phylogenetic priors [s:012]. Finally, the BEAGLE GPU acceleration requires compatible hardware; without it, users are limited to the roughly 2× speedup from SSE instructions [s:009]. The software is released under GPL v3.0 and is freely available, but these hardware and algorithmic boundaries define the practical envelope within which MrBayes 3.2 delivers reliable results [s:023].
