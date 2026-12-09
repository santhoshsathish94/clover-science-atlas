---
schema_version: '2.1'
id: PMC-2750906
kind: solved_problem
title: 'The impact of global signal regression on resting state correlations: Are
  anti-correlated networks introduced?'
year: 2008
streams:
- neuroscience
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: dc6e4975b6cc728412312c7148557533be1ac74b7195066f11bbba3489c0863f
one_sentence_insight: Global signal regression mathematically forces the sum of seed-voxel
  correlations to be non-positive, guaranteeing anti-correlated networks as an artifact.
the_trick: The authors prove algebraically that after regressing out the global mean
  signal, the mean of the regression coefficients β across all voxels equals exactly
  1, which forces the sum of residual time series to zero at every time point and
  therefore the sum of correlations to any seed voxel to be ≤ 0. This identity holds
  unconditionally regardless of the underlying neural signal, making anti-correlations
  a mathematical certainty rather than a biological finding.
counterfactual: Without this algebraic proof, the field had no way to distinguish
  genuine anti-correlated networks from preprocessing artifacts, leaving a widely
  accepted interpretation of resting-state brain organization unchallenged. Researchers
  continued to interpret negative correlations as evidence of intrinsic antagonistic
  networks rather than recognizing them as a guaranteed consequence of the correction
  technique.
enabling_conditions:
- All voxel time series are mean-zero after preprocessing so the global signal is
  a true average
- The global signal is defined as the arithmetic mean of every voxel's time course,
  making the mean β identically 1
- Correlations are computed on residual time series after GLM regression, not on raw
  signals
problem_structure:
  objects: Mean-zero BOLD time series for N voxels, a global signal defined as their
    arithmetic mean, GLM regression coefficients β_i per voxel, and Pearson correlation
    coefficients between a seed voxel and all others.
  unknown: Whether the sum of seed-voxel correlation coefficients can be positive
    after global signal regression, and whether observed anti-correlated networks
    reflect neural signal or preprocessing artifact.
  constraints: Each voxel time series must be mean-zero; the global regressor is the
    exact average of all voxel signals; residuals are orthogonal to the global signal
    by construction of OLS; the mean of all β_i equals exactly 1.
  objective: Prove or disprove that global signal regression mathematically guarantees
    non-positive sum of seed correlations, thereby manufacturing anti-correlated networks
    regardless of underlying neural architecture.
  regime: Resting-state fMRI in the 0.01–0.1 Hz frequency band where neuronal fluctuations
    and physiological noise (cardiac, respiratory, CO₂-driven) overlap spectrally,
    making orthogonality between global signal and signal of interest impossible to
    guarantee.
  invariants: The sum of residual time series across all voxels is identically zero
    at every time point; the mean of regression coefficients β across all voxels equals
    exactly 1; the dot product of the seed residual with the sum of all residuals
    is zero.
failed_attempts:
- approach: Treating global signal regression as a pure noise-removal step that only
    eliminates non-neural physiological confounds (cardiac, respiratory, CO₂-driven
    vasomotor changes) without affecting neuronal signal
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The assumption of orthogonality between the global regressor and
    the signal of interest breaks down at rest because the timing, spatial extent,
    and relative phase of resting-state fluctuations are unknown and vary session
    to session, so the global signal shares frequency content with the neuronal signal
    it is supposed to leave untouched [s:010].
  span: s:010
- approach: Extrapolating conclusions from task-based fMRI methodology papers (where
    global signal regression was validated) to seed-based resting-state connectivity
    analyses
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior methodology papers focused exclusively on task paradigms where
    the experimental design constrains the global signal's relationship to the condition
    regressor, but this constraint vanishes at rest where no such design exists, so
    the validation never transferred to resting-state connectivity [s:006].
  span: s:006
- approach: Accepting anti-correlated networks as genuine neural organization based
    on empirical observation without any formal mathematical or controlled simulation
    test isolating the effect of global signal regression
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a mathematical proof or controlled simulation isolating the
    effect of global signal regression on correlation structure, the field had no
    way to distinguish genuine anti-correlations from preprocessing artifacts, leaving
    the interpretive ambiguity unresolved [s:012].
  span: s:012
operator_interface:
  requires:
  - A set of N mean-zero time series whose global mean is computed and used as a single
    regressor
  - A seed voxel or reference signal whose correlations to all other elements are
    of interest
  produces:
  - A proof-level guarantee that the sum of Pearson correlations between any seed
    and all N elements after regression is ≤ 0
  - A diagnostic criterion distinguishing genuine negative correlations from regression-induced
    artifacts
  conflicts_with:
  - When the global regressor is orthogonal to the signal of interest by design (e.g.,
    balanced task paradigms with counterbalancing), the artifact vanishes and the
    constraint is vacuous
operator_card:
  operator_class: partialling_out
  abstract_form: 'Regressing out the mean of a set of variables from each variable
    individually forces the sum of residual correlations with any reference element
    to be ≤ 0, manufacturing negative correlations as a structural artifact of the
    correction rather than reflecting intrinsic signal structure.

    '
  before_state: 'A set of N mean-zero time series with arbitrary pairwise correlation
    structure, including a global mean signal computed as their average.

    '
  obstacle: 'The global mean signal is a linear combination of all N series, so regressing
    it out from each series imposes a hard algebraic constraint (sum of residuals
    ≡ 0) that couples all elements, making it impossible for all pairwise correlations
    with a seed to remain positive.

    '
  transformation: 'For each element i, compute residual x_i(t) = S_i(t) − β_i · G(t)
    where G(t) = (1/N) Σ S_j(t) and β_i = ⟨S_i, G⟩ / ⟨G, G⟩. The identity Σ β_i =
    N and Σ x_i(t) = 0 for all t follows, forcing Σ corr(x_seed, x_i) ≤ 0.

    '
  invariant_exploited: 'The algebraic identity that the mean of OLS coefficients from
    regressing N variables on their own average equals exactly 1, which collapses
    the sum of residual time series to identically zero at every time point, thereby
    constraining the sum of correlations to any seed to be non-positive.

    '
  cost_paid: 'All neuronal signal sharing frequency content with the global regressor
    is removed (not just nuisance variance); the 1/sin²(θ) Frisch–Waugh–Lovell variance
    inflation applies whenever the global regressor is collinear with the signal of
    interest, which is guaranteed when both occupy the same low-frequency band.

    '
  preconditions:
  - Each input time series must be mean-centered before regression
  - The global regressor must be the arithmetic mean of all N input series (not a
    subset or weighted average)
  - The signal of interest must not be orthogonal to the global regressor (i.e., must
    share frequency content with it)
  failure_modes:
  - When the global regressor is orthogonal to the signal of interest by experimental
    design (e.g., balanced task paradigms), the constraint Σ β_i = N still holds but
    the artifact is negligible because the regressor captures no signal variance
  - When the number of elements N is very small, the constraint is dominated by the
    seed's own self-correlation (= 1) and the induced negative bias on remaining elements
    is weak
  - When the global signal is replaced by a subset-based nuisance regressor (e.g.,
    white-matter or CSF signals only), the algebraic identity Σ β_i = N no longer
    holds and the artifact does not arise
sources:
- id: PMC-2750906
  title: 'The impact of global signal regression on resting state correlations: Are
    anti-correlated networks introduced?'
  url: https://doi.org/10.1016/j.neuroimage.2008.09.036
solves:
- P-the-impact-of-global-signal-regression-on-resting-state-
uses:
- partialling-out-artifact-diagnosis
breaks_obstacle:
- spurious-negative-correlation-from-global-regression
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f9260cba9797
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 57.15
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Global signal regression mathematically forces the sum of seed-voxel correlations to be ≤ zero, meaning anti-correlated networks are a guaranteed artifact of the correction technique, not evidence of intrinsic brain organization [s:015].
- **The Trick:** The authors prove algebraically that after regressing out the global mean signal, the mean of the regression coefficients β across all voxels equals exactly 1, which forces the sum of residual time series to zero and therefore the sum of correlations to a seed voxel to be ≤ 0 [s:013][s:014].
- **Counterfactual:** Without global signal regression, resting-state data show very few negatively correlated voxels passing threshold (as little as 0.59 % of the brain), yet after regression approximately equal numbers of positively and negatively correlated voxels appear, creating the illusion of anti-correlated networks [s:034][s:037].

## 1. What Was the Problem?

Resting-state fMRI studies had reported that the brain contains intrinsically anti-correlated networks: a default mode network (DMN) positively correlated with the posterior cingulate cortex seed and a task-positive network negatively correlated with it [s:002][s:003]. Every study making this claim had used global signal regression as a pre-processing step, removing the whole-brain average BOLD time course via a GLM [s:006][s:011]. Global signal regression was known to introduce spurious negative activations in task-based fMRI when the global signal was correlated with the experimental condition [s:007][s:008][s:009]. However, whether this same artifact could manufacture anti-correlated resting-state networks had never been tested [s:010][s:012]. The central question was whether the widely accepted interpretation of anti-correlated networks reflected genuine neural organization or was simply an unavoidable consequence of the preprocessing pipeline [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Researchers assumed that correlated low-frequency BOLD fluctuations directly reflected synchronized neuronal activity and that global signal regression merely removed non-neural physiological noise such as cardiac pulsation, respiration, and CO₂-driven vasomotor changes [s:005][s:006]. The assumption of orthogonality between the global regressor and the signal of interest—valid in some task designs—breaks down at rest because the exact timing, spatial extent, and relative phase of resting-state fluctuations are unknown and vary session to session [s:010]. Prior methodology papers focused exclusively on task paradigms and never tested whether their conclusions transferred to seed-based connectivity analyses [s:006]. Without a mathematical proof or controlled simulation isolating the effect of global signal regression on correlation structure, the field had no way to distinguish genuine anti-correlations from preprocessing artifacts [s:012]. The bottleneck was the lack of any formal demonstration that the technique itself could manufacture negative correlations regardless of the underlying neural signal [s:015].

## 3. What Solution Worked

The authors provided three complementary lines of evidence. First, a mathematical proof showed that after global signal regression the sum of correlation coefficients between any seed voxel and all other voxels must be less than or equal to zero, regardless of the signal content [s:013][s:014][s:015]. Second, controlled simulations with sine-wave fluctuations of known phase and amplitude confirmed that global signal regression introduces negative correlations even between voxels with identical signal modulations shifted only slightly in time [s:016][s:029]. Third, empirical data from a breath-hold/visual task paradigm and from actual resting-state scans demonstrated that without global signal regression very few negatively correlated voxels exist (maximum 0.59 % of brain), but after regression approximately half the voxels become negatively correlated with the PCC seed [s:034][s:037][s:038]. The solution was therefore a definitive demonstration that anti-correlated networks are introduced by the correction technique itself [s:039][s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the global signal** as the average of all N voxel time series, each assumed mean-zero after preprocessing [s:013].
2. **Regress** each voxel's time series on the global signal using a GLM, obtaining residual time series x_i(t) = S_i(t) − β_i · G(t) [s:013].
3. **Show that the mean β across all voxels equals exactly 1**, because the global signal is the average of all voxel signals [s:013][s:028].
4. **Prove that the sum of residual time series across all voxels is identically zero** at every time point, since Σ x_i(t) = Σ S_i(t) − (Σ β_i) · G(t) = G(t) − 1 · G(t) = 0 [s:014][s:028].
5. **Derive that the sum of dot products** between the seed residual and all other residuals must be ≤ 0, because the seed's dot product with the sum of all residuals equals zero and the seed's own self-dot-product is positive [s:014].
6. **Conclude** that the sum of Pearson correlation coefficients between the seed and all other voxels must be ≤ 0, so negative correlations are mathematically guaranteed [s:014][s:015].
7. **Validate empirically** with resting-state data: without global signal regression, negatively correlated voxels constituted at most 0.59 % of the brain; after regression, task-positive (anti-correlated) regions covered 5.11 % ± 4.65 % and task-negative regions 9.65 % ± 5.12 % [s:037][s:038].

## 5. Concrete Walkthrough / Core Equation

The core identity is that after global signal regression the sum of correlations to a seed must be ≤ 0. We verify this with a tiny deterministic example: three voxels whose time series are constructed so that their sum is nonzero (hence a global signal exists), then we regress and check the correlation sum [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Three voxel time series (mean-zero, 100 time points)
np.random.seed(42)  # fixed seed for reproducibility
T = 100
S1 = np.sin(np.linspace(0, 4*np.pi, T)) + 0.1*np.cos(np.linspace(0, 2*np.pi, T))
S2 = np.sin(np.linspace(0, 4*np.pi, T) + 0.3) + 0.2*np.cos(np.linspace(0, 2*np.pi, T))
S3 = np.sin(np.linspace(0, 4*np.pi, T) + 0.7) + 0.05*np.cos(np.linspace(0, 2*np.pi, T))

# Global signal = mean of all voxels
G = (S1 + S2 + S3) / 3.0

# Regress global signal from each voxel
def regress(y, x):
    beta = np.dot(y, x) / np.dot(x, x)
    return y - beta * x

x1, x2, x3 = regress(S1, G), regress(S2, G), regress(S3, G)

# Verify: sum of residuals is zero at every time point
assert np.allclose(x1 + x2 + x3, 0, atol=1e-12), "Sum of residuals must be zero"

# Verify: sum of correlations to seed (x1) is <= 0
r2 = np.corrcoef(x1, x2)[0, 1]
r3 = np.corrcoef(x1, x3)[0, 1]
assert r2 + r3 <= 1e-12, "Sum of seed correlations must be <= 0"
```

The assertion passes because the mathematical identity guarantees Σ r_i ≤ 0 whenever the seed's own self-correlation (= 1) is included in the sum, leaving the remaining correlations to sum to a negative value [s:014][s:015][d:toy_check].

## 6. Verification & Where It Breaks

The mathematical proof holds unconditionally: for any set of mean-zero time series, global signal regression forces the sum of seed correlations to be ≤ 0 [s:015]. Simulations confirmed this exactly—beta weights averaged to 1 (± ~10⁻¹⁵) and summed residuals were zero (± ~10⁻¹³) across all 1000 trials [s:028]. In real resting-state data, without global signal regression, negatively correlated voxels with the PCC seed constituted at most 0.59 % of the brain; after regression this jumped to 5.11 % ± 4.65 % [s:037]. The breath-hold/visual task experiments showed that the spatial pattern of introduced negative correlations depends entirely on the relative phase between the global confound and the local signal, not on neural architecture [s:033][s:042]. RVT correction, which targets only respiration-related low-frequency fluctuations, did not reduce correlations with the PCC, unlike global signal regression which dramatically reduced them—confirming that global signal regression removes neuronal signal, not just noise [s:035]. The technique breaks down as a "correction" tool whenever the global signal shares frequency content with the signal of interest, which is guaranteed at rest since resting-state fluctuations occupy the same 0.01–0.1 Hz band as physiological noise [s:010][s:041].
