# Clover Science Atlas — Canonical `SCHEMA.md` (v2.0)

Single source of truth enforced across all 20 Engineer forks, `verify_distillation_0b.py`, `k3` PR merge gate, and `Claude Opus 5.5` Final Review.

## 1. Required YAML Frontmatter
```yaml
---
schema_version: "2.0"
id: "<CANONICAL_ID>"
kind: "solved_problem"
title: "<Exact Breakthrough Title>"
year: 2022
streams: ["<primary-stream>"]
solved_by: "Human"                    # Human | AI+Human | Human+Verifier
epistemic_status: "replicated"        # proven | formally_verified | replicated | benchmark | clinical_rct
distillation_status: "recon_passed"   # draft | span_audited | recon_passed | opus_reviewed
source_tier: "A"
source_sha256: "<64-hex-sha256-of-ingested-spans>"
one_sentence_insight: "<=25 plain words stating the core winning truth with zero jargon"
the_trick: "<The single key conceptual move that unlocked the wall>"
counterfactual: "<What immediately breaks or blows up if you remove the_trick>"
enabling_conditions: ["<instrument, dataset, prior lemma, or hardware that made this possible>"]
sources:
  - id: "<CANONICAL_ID>"
    title: "<Paper Title>"
    url: "<Direct Open-Access URL>"
solves: ["P-<PROBLEM_SLUG>"]
uses: ["<mechanism-slug-1>", "<mechanism-slug-2>"]
breaks_obstacle: ["<obstacle-slug>"]
depends_on: []
combines_with: []
provenance:
  domain_engineer: "eng-XX"
  clarity_editor: "eng-YY"
  operator_normalizer: "eng-10"
  faithfulness_auditor: "eng-18"
  blind_critic: "eng-ZZ"
operator_card:
  operator_class: "<primary_class_from_controlled_vocab>"
  abstract_form: "<1 sentence with ZERO domain nouns>"
  before_state: "<input structure, constraints, and scale>"
  obstacle: "<formal barrier broken>"
  transformation: "<what structure was mapped/lifted/factored into what>"
  invariant_exploited: "<symmetry, conservation law, sparsity, inequality, or 0B verifier exploited>"
  cost_paid: "<compute, generality, accuracy, or assumption tradeoff paid>"
  preconditions: "<structural conditions required>"
  failure_modes: "<when this move fails>"
---
```

## 2. Controlled `operator_class` Vocabulary (20 Classes)
`change_of_representation` | `duality_or_inversion` | `symmetry_or_invariant` | `decomposition_or_factorization` | `coarse_graining_or_renormalization` | `relaxation_or_convexification` | `randomization_or_hashing` | `feedback_or_homeostasis` | `sparsity_or_compression` | `dimensional_lifting` | `reduction_to_known_problem` | `search_with_exact_verifier` | `evolutionary_or_directed_selection` | `catalysis_or_barrier_lowering` | `error_correction_or_polarization` | `equivariant_message_passing` | `orthogonalization_or_debiasing` | `empirical_bayes_shrinkage` | `diagonalization_or_impossibility` | `interferometric_or_differential_sensing`

## 3. Required Markdown Body Sections (Zero Academic Noise, `[s:NNN]` Anchored)
- `## 0. One-Sentence Insight & The Trick` (Plain <=25-word insight + counterfactual)
- `## 1. What Was the Problem?` (`[s:NNN]`)
- `## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)` (`[s:NNN]`)
- `## 3. What Solution Worked` (`[s:NNN]`)
- `## 4. How & Why It Worked (Step-by-Step, Zero Noise)` (Numbered causal steps, every step citing `[s:NNN]`)
- `## 5. Concrete Walkthrough / Core Equation` (Small worked numbers / toy case / equation with every symbol explained simply, `[s:NNN]`)
- `## 6. Verification & Where It Breaks` (Evidence + failure boundaries + enabling conditions, `[s:NNN]`)
