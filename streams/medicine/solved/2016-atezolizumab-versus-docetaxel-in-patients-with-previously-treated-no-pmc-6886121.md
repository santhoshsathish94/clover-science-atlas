---
schema_version: '2.1'
id: PMC-6886121
kind: solved_problem
title: 'Atezolizumab versus docetaxel in patients with previously treated non-small-cell lung cancer (OAK):
  a phase 3, open-label, multicentre randomised controlled trial'
year: 2016
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ed6a384e5a989c89e262adb20b8d165aaa30a957303ec92c86b9553579345a75
one_sentence_insight: Atezolizumab, an anti-PD-L1 antibody, significantly improved overall survival over
  docetaxel in previously treated advanced NSCLC regardless of PD-L1 expression level or histology.
the_trick: Atezolizumab binds PD-L1 and simultaneously blocks both the PD-L1→PD-1 and PD-L1→B7-1 co-inhibitory
  interactions, reinvigorating suppressed T-cells while leaving PD-L2→PD-1 intact to limit autoimmunity.
  This dual-checkpoint blockade with a built-in safety margin enables sustained immune activation beyond
  disease progression, as 40% of patients continued treatment past progression and achieved durable responses
  (median duration 16.3 months vs 6.2 months with docetaxel).
counterfactual: Without PD-L1-targeted therapy, second-line NSCLC patients were confined to docetaxel,
  which offered only a median OS of 9.6 months alongside 43% grade 3–4 treatment-related adverse events
  and 19% discontinuation rates. Anti-PD-1 antibodies left the PD-L1→B7-1 interaction intact, potentially
  leaving a residual immunosuppressive pathway active.
enabling_conditions:
- Atezolizumab blocks both PD-L1→PD-1 and PD-L1→B7-1 interactions simultaneously, unlike anti-PD-1 agents
- PD-L2→PD-1 interaction is left intact, providing a safety margin against autoimmunity
- Favourable tolerability (15% vs 43% grade 3–4 treatment-related AEs) enables prolonged treatment duration
- 40% of patients continued treatment beyond progression, enabling sustained antitumour immune activation
- PD-L1 expression acts as a modifier of treatment effect rather than a strict eligibility gate
problem_structure:
  objects: Patients with previously treated advanced non-small-cell lung cancer (NSCLC), randomised 1:1
    into two treatment arms; PD-L1 expression levels (TC0–TC3, IC0–IC3) as stratifying biomarker; immune
    checkpoint molecules PD-1, PD-L1, PD-L2, and B7-1 as biological targets.
  unknown: Whether atezolizumab achieves a statistically significant overall survival benefit over docetaxel
    in the intention-to-treat population and in PD-L1–stratified subgroups, and whether PD-L1 expression
    level should serve as a treatment eligibility gate.
  constraints: Patients must have progressed after 1–2 prior platinum-based chemotherapy regimens; open-label
    design introduces potential assessment bias; post-progression crossover (17% of docetaxel patients
    received subsequent immunotherapy) may confound OS estimates; EGFR-mutant subgroup shows decreased
    immunogenicity.
  objective: Demonstrate statistically significant improvement in overall survival (primary endpoint)
    for atezolizumab versus docetaxel, with coprimary endpoint in the PD-L1 TC1/2/3 or IC1/2/3 population,
    while characterising safety and tolerability.
  regime: Phase 3 randomised controlled trial in heavily pre-treated advanced NSCLC (N=1225); second-
    or third-line setting after platinum-based chemotherapy; median follow-up in a population with limited
    prior immunotherapy exposure.
  invariants: Overall survival is the gold-standard endpoint unaffected by assessment timing; hazard ratio
    estimated via stratified Cox proportional hazards regression provides a time-to-event measure robust
    to differential follow-up; PD-L1 expression level is a continuous modifier of treatment effect rather
    than a binary gate.
failed_attempts:
- approach: Docetaxel as standard second- or third-line chemotherapy
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Docetaxel offered only a median OS of 9.6 months in the ITT population and carried a
    heavy toxicity burden, with 54% of patients experiencing grade 3–4 adverse events, 43% having treatment-related
    grade 3–4 events, and 19% discontinuing treatment due to adverse events, making the toxicity-to-benefit
    ratio unacceptable.
  span: s:003
- approach: Anti-PD-1 antibodies (nivolumab, pembrolizumab) leaving PD-L1→B7-1 interaction intact
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Anti-PD-1 antibodies blocked PD-L1→PD-1 and PD-L2→PD-1 interactions but left the PD-L1→B7-1
    co-inhibitory interaction intact, potentially leaving a residual immunosuppressive pathway active
    that could limit the full reinvigoration of anti-tumour T-cell responses.
  span: s:006
- approach: PD-L1 expression as a strict biomarker gate for treatment eligibility (based on prior phase
    2 POPLAR data)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior phase 2 data (POPLAR) suggested benefit even at lower PD-L1 levels, but this had
    not been confirmed at phase 3 scale, and whether PD-L1 expression should serve as a strict eligibility
    gate or merely a modifier of treatment effect remained an open confounding question that could restrict
    patient access to therapy.
  span: s:007
operator_interface:
  requires:
  - A targetable inhibitory receptor-ligand pair expressed on or by the adversarial cell population
  - An existing cytotoxic or immunosuppressive baseline therapy with known toxicity ceiling to serve as
    comparator
  - A biomarker assay capable of stratifying the population by target expression level
  produces:
  - Selective de-inhibition of a specific immune effector pathway with reduced off-target autoimmune activation
  - Durable response tail enabling prolonged treatment duration beyond conventional stopping criteria
  - Biomarker-modulated but not biomarker-gated therapeutic benefit across expression strata
  conflicts_with:
  - Cell populations with low immunogenicity (e.g., specific driver-mutation subtypes) where the target
    pathway is not the dominant escape mechanism
  - Settings where the inhibitory ligand is not expressed on the adversarial population, rendering the
    blockade inert
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Selectively block one specific inhibitory receptor-ligand interaction axis to de-inhibit
    a downstream effector mechanism, while deliberately leaving a parallel inhibitory axis intact to preserve
    a natural safety boundary against systemic overactivation.

    '
  before_state: 'An adversarial population (e.g., rapidly proliferating cells) evades the host''s endogenous
    effector mechanism by exploiting a specific inhibitory checkpoint pathway; the existing standard-of-care
    intervention (cytotoxic agent) suppresses the adversary but at high collateral cost to the host system.

    '
  obstacle: 'The existing intervention (cytotoxic chemotherapy) achieves only marginal survival gain over
    no treatment while imposing severe toxicity (grade 3–4 adverse events in >40% of subjects), and prior
    inhibitors of the same checkpoint family leave a parallel ligand-receptor interaction unblocked, sustaining
    residual suppression of the effector mechanism.

    '
  transformation: 'Apply a selective molecular binder that occupies one specific ligand in a receptor-ligand
    pair, simultaneously blocking two downstream inhibitory interactions emanating from that ligand, while
    leaving a second ligand-receptor axis in the same pathway unblocked to maintain a physiological brake
    on autoimmunity.

    '
  invariant_exploited: 'Asymmetric ligand-receptor topology: one ligand engages two distinct receptors
    (blocking it cuts two inhibitory signals), while a second ligand engages only one receptor (leaving
    it intact preserves a homeostatic brake). This structural asymmetry allows selective pathway de-inhibition
    without full pathway ablation.

    '
  cost_paid: 'Benefit is contingent on the adversary relying on the targeted pathway for immune evasion;
    populations with alternative dominant escape mechanisms (e.g., low immunogenicity subtypes) show no
    benefit. Additionally, the delayed and non-monotonic response kinetics mean that conventional progression-based
    stopping rules may terminate therapy before the effector mechanism fully engages, requiring post-progression
    continuation as a workaround.

    '
  preconditions:
  - The target inhibitory ligand is expressed on or by the adversarial population at sufficient frequency
    to engage the binder
  - The host effector mechanism (e.g., adaptive immune cells) is present and functionally competent
  - A baseline comparator with known toxicity and survival profiles exists to enable controlled evaluation
  - A stratification biomarker (target expression level) is available for subgroup analysis, though not
    required as a treatment gate
  failure_modes:
  - Adversarial subpopulations with low immunogenicity or alternative dominant escape pathways show no
    differential benefit over the comparator
  - The delayed immune activation kinetics cause apparent disease progression before true response, leading
    to premature treatment discontinuation under conventional criteria
  - Open-label design introduces assessment bias in progression-based endpoints
  - Post-progression crossover to related interventions confounds the measured survival difference, potentially
    underestimating true effect size
sources:
- id: PMC-6886121
  title: 'Atezolizumab versus docetaxel in patients with previously treated non-small-cell lung cancer
    (OAK): a phase 3, open-label, multicentre randomised controlled trial'
  url: https://doi.org/10.1016/s0140-6736(16)32517-x
solves:
- P-atezolizumab-versus-docetaxel-in-patients-with-previousl
uses:
- selective-immune-checkpoint-blockade
- biomarker-stratified-subgroup-analysis
- post-progression-treatment-continuation
breaks_obstacle:
- residual-immunosuppression-via-unblocked-ligand-pathway
- cytotoxic-chemotherapy-toxicity-ceiling
- biomarker-gate-exclusion-of-responders
depends_on:
- id: PMC-5705936
  span: s:004
  reason: Span s:004 explicitly cites prior PD-1 inhibitors (nivolumab, pembrolizumab) demonstrating OS
    benefits over docetaxel, establishing the checkpoint-inhibition paradigm that this trial extends to
    the PD-L1 axis.
combines_with:
- PMC-5564292
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 49.25
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Atezolizumab, a humanised anti-PD-L1 monoclonal antibody, delivered a statistically significant overall survival benefit over docetaxel (HR 0·73, p=0·0003) in previously treated advanced NSCLC regardless of PD-L1 expression level or histology, establishing PD-L1 targeting as a viable therapeutic axis in phase 3 [s:003][s:004].
- **The Trick:** Rather than blocking PD-1 (which leaves PD-L1 free to engage B7-1), atezolizumab blocks both PD-L1→PD-1 *and* PD-L1→B7-1 interactions simultaneously, while leaving PD-L2→PD-1 intact to minimise autoimmunity — a dual-checkpoint blockade with a built-in safety margin [s:006].
- **Counterfactual:** Without PD-L1-targeted therapy, second-line NSCLC patients were confined to docetaxel, whose median OS of 9·6 months came with 43% grade 3–4 treatment-related adverse events and 19% discontinuation rates [s:003][s:042].

## 1. What Was the Problem?
Lung cancer remained the leading cause of cancer death globally, and outcomes for advanced NSCLC were poor despite recent advances [s:005]. Docetaxel had been the standard second- or third-line chemotherapy, but its efficacy was offset by substantial toxic effects [s:005]. Prior PD-1 inhibitors (nivolumab, pembrolizumab) had shown OS benefits over docetaxel, but no PD-L1-targeted antibody had yet been tested in a phase 3 randomised trial [s:004][s:008]. The field needed to determine whether directly blocking PD-L1 — a mechanistically distinct approach from anti-PD-1 — could replicate or improve upon the survival gains seen with checkpoint inhibitors in this heavily pre-treated population [s:006][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Docetaxel, the existing standard, offered only a median OS of 9·6 months in the ITT population and carried a heavy toxicity burden: 54% of patients experienced grade 3–4 adverse events, 43% had treatment-related grade 3–4 events, and 19% discontinued treatment due to adverse events [s:003][s:042]. Anti-PD-1 antibodies (nivolumab, pembrolizumab) had demonstrated OS improvements but left the PD-L1→B7-1 interaction intact, potentially leaving a residual immunosuppressive pathway active [s:005][s:006]. Additionally, a critical open question was whether PD-L1 expression status should serve as a strict biomarker gate for treatment eligibility — prior phase 2 data (POPLAR) suggested benefit even at lower PD-L1 levels, but this had not been confirmed at phase 3 scale [s:007][s:022].

## 3. What Solution Worked
The OAK trial randomised 1225 patients with previously treated advanced NSCLC (1–2 prior platinum-based regimens) 1:1 to atezolizumab 1200 mg IV every 3 weeks or docetaxel 75 mg/m² every 3 weeks [s:002][s:011]. Atezolizumab significantly improved overall survival in the ITT population (median 13·8 vs 9·6 months; HR 0·73, p=0·0003) and in the PD-L1 TC1/2/3 or IC1/2/3 population (median 15·7 vs 10·3 months; HR 0·74, p=0·0102) [s:003][s:019]. Critically, even patients with PD-L1 low or undetectable expression (TC0/IC0) derived benefit (median OS 12·6 vs 8·9 months; HR 0·75) [s:003][s:022]. Patients with high PD-L1 (TC3/IC3) derived the greatest benefit (median OS 20·5 vs 8·9 months; HR 0·41) [s:022]. Atezolizumab also showed a markedly better safety profile: 15% vs 43% treatment-related grade 3–4 adverse events and 8% vs 19% discontinuation [s:024][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Dual checkpoint blockade:** Atezolizumab binds PD-L1 and blocks both PD-L1→PD-1 and PD-L1→B7-1 interactions, reinvigorating suppressed T-cells to eliminate cancer cells while leaving PD-L2→PD-1 intact to limit autoimmunity [s:006].
2. **Sustained immune activation beyond progression:** 40% of atezolizumab patients continued treatment beyond disease progression, with a median duration of 3 additional cycles, enabling sustained antitumour immune activation that translated into OS benefit despite similar progression-free survival (HR 0·95) [s:018][s:021][s:031].
3. **Durable responses:** Median duration of response was 16·3 months with atezolizumab versus 6·2 months with docetaxel (p<0·0001), and 52% of atezolizumab responders had ongoing responses at data cutoff versus 18% with docetaxel [s:021].
4. **PD-L1 as a modifier, not a gate:** While high PD-L1 (TC3/IC3) patients derived the greatest OS benefit (HR 0·41), clinically meaningful survival improvement extended to all PD-L1 subgroups including TC0/IC0 (HR 0·75), suggesting atezolizumab may enhance anticancer immunity through mechanisms beyond pre-existing PD-L1-mediated suppression [s:022][s:029].
5. **Favourable tolerability enabling prolonged treatment:** The lower rate of severe adverse events (15% vs 43% grade 3–4 treatment-related) allowed more patients to remain on therapy longer (median 3·4 vs 2·1 months), with 21% of atezolizumab patients treated beyond 12 months versus 2% with docetaxel [s:018][s:024][s:042].

## 5. Concrete Walkthrough / Core Equation
The core statistical identity in this trial is the **hazard ratio (HR)** estimated via stratified Cox proportional hazards regression. The HR compares the hazard (instantaneous risk of death) between two groups over time. An HR < 1 favours the experimental arm. For the ITT population, the reported HR was 0·73 (95% CI 0·62–0·87), meaning atezolizumab reduced the hazard of death by 27% relative to docetaxel [s:015][s:019]. Below is a toy verification that the HR confidence interval is consistent with a log-scale normal approximation, using the reported point estimate and CI bounds [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Reported ITT HR and 95% CI from OAK trial [s:019]
HR = 0.73
CI_lower = 0.62
CI_upper = 0.87

# On the log scale, the 95% CI should be symmetric around log(HR)
log_hr = np.log(HR)
log_lower = np.log(CI_lower)
log_upper = np.log(CI_upper)

# Check symmetry: log(HR) - log(lower) ≈ log(upper) - log(HR)
left_margin = log_hr - log_lower
right_margin = log_upper - log_hr

# Tolerance for rounding in reported values
assert abs(left_margin - right_margin) < 0.05, \
    f"Log-scale CI not symmetric: left={left_margin:.4f}, right={right_margin:.4f}"

# Verify HR < 1 confirms survival benefit for atezolizumab
assert HR < 1.0, "HR should be < 1 for experimental arm benefit"

# Verify CI excludes 1.0 (statistical significance)
assert CI_upper < 1.0, "Upper CI bound should be < 1 for significance"

print(f"log(HR)={log_hr:.4f}, left_margin={left_margin:.4f}, right_margin={right_margin:.4f}")
print("All checks passed: HR=0.73 is consistent with a significant survival benefit.")
```

## 6. Verification & Where It Breaks
The OAK trial met both coprimary endpoints with strong statistical significance (ITT p=0·0003; TC1/2/3 or IC1/2/3 p=0·0102) [s:019]. However, a notable discordance exists: progression-free survival was similar between arms (HR 0·95, p=0·49) despite a clear OS benefit, which the authors attribute to initial tumour volume increase from immune infiltration, delayed antitumour activity, or post-progression immune activation sustained by continued treatment [s:021][s:031]. This means PFS underestimates the true clinical benefit of atezolizumab, particularly in lower PD-L1 populations [s:031]. The trial was open-label, introducing potential assessment bias [s:002]. Post-progression crossover confounded results: 17% of docetaxel patients received subsequent immunotherapy (primarily nivolumab), which may have diminished the measured OS difference [s:028]. Patients with EGFR mutations showed similar OS with both arms, suggesting decreased immunogenicity in that subgroup [s:030]. The benefit in never-smokers had wide confidence intervals and was not conclusive [s:030]. Finally, the PD-L1 interaction test suggested expression level may modify treatment effect, so the benefit in PD-L1-negative patients warrants further mechanistic investigation [s:022][s:029].
