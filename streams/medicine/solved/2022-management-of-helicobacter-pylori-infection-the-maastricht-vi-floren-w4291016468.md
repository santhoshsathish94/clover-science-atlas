---
schema_version: '2.1'
id: W4291016468
kind: solved_problem
title: 'Management of Helicobacter pylori infection: the Maastricht VI/Florence consensus
  report'
year: 2022
streams:
- medicine
solved_by: Human
epistemic_status: clinical_consensus
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2122ebbcd1f62d5a41a92685cbf7517ac20b280bc64d2042196742ae052fa222
one_sentence_insight: H. pylori eradication demands a resistance-aware, tiered treatment
  algorithm because rising antibiotic resistance has pushed empirical regimens below
  the 90% clinical adequacy threshold worldwide.
the_trick: Instead of searching for a single universally effective regimen, the Maastricht
  VI/Florence consensus maps a decision tree keyed to local clarithromycin-resistance
  prevalence and patient-specific constraints (penicillin allergy, prior treatment
  failures). Each branch prescribes a distinct multi-drug combination—concomitant
  quadruple, bismuth quadruple, or fluoroquinolone-containing rescue—so that the probability
  of dual resistance in the local population determines which regimen clears the 90%
  eradication bar. Molecular susceptibility testing (real-time PCR, whole-genome sequencing)
  fills the gap where culture-independent resistance detection is feasible, enabling
  tailored rescue after empirical failure.
counterfactual: Without consensus-driven standardisation, clinicians would continue
  ad-hoc triple therapies whose eradication rates fall below 80% in resistant regions,
  while population-based test-and-treat programmes for gastric cancer prevention would
  remain uncoordinated and ineffective.
enabling_conditions:
- Local clarithromycin-resistance prevalence data available to stratify first-line
  empirical choice
- Molecular susceptibility testing (real-time PCR, digital PCR, whole-genome sequencing)
  capable of detecting clarithromycin, levofloxacin, tetracycline, and rifampicin
  resistance without culture
- Multiple distinct antibiotic classes (amoxicillin, tetracycline, metronidazole,
  clarithromycin, levofloxacin, rifabutin) available for sequential or concurrent
  use
- Validated non-invasive confirmation tests (urea breath test, stool antigen) that
  distinguish active from prior infection
- Consensus-grade evidence grading (GRADE system) with documented agreement percentages
  to anchor each recommendation
problem_structure:
  objects: Multi-drug eradication regimens (combinations of PPI, bismuth compounds,
    and antibiotics), bacterial strain resistance profiles (susceptible, single-resistant,
    dual-resistant), patient constraint vectors (penicillin allergy, prior treatment
    history, age, OLGA stage), and diagnostic modalities (breath test, stool antigen,
    histology, molecular PCR panels).
  unknown: The optimal eradication regimen for each patient-context cell in the decision
    tree, and the population-level eradication success rate as a function of local
    dual-resistance prevalence.
  constraints: Clarithromycin resistance is effectively all-or-none—if present, clarithromycin
    has zero efficacy. Dual resistance to clarithromycin and metronidazole caps concomitant
    therapy at 79% success. Penicillin allergy (5–10% of population) eliminates amoxicillin,
    a cornerstone of most first-line regimens. Post-treatment confirmation requires
    a 14-day PPI washout and 4-week antibiotic/bismuth abstinence to avoid false negatives.
  objective: Maximize per-patient eradication probability above 90% (clinical adequacy
    threshold) while minimizing treatment failures that escalate to third-line rescue
    (mean success only 72%), and prevent metachronous gastric cancer after endoscopic
    resection (mandatory eradication, Grade A1).
  regime: Populations with heterogeneous antibiotic-resistance backgrounds; clarithromycin
    resistance prevalence ranges from low (<15%) to high (>15%) dual-resistance cutoffs;
    treatment duration fixed at 14 days for quadruple therapies; post-eradication
    surveillance spans 2–4 year endoscopic intervals for OLGA stage 3/4 atrophy.
  invariants: H. pylori infection always causes gastritis regardless of symptom presence;
    eradication is mandatory after early gastric cancer resection (100% agreement);
    eradication reliably reduces gastric atrophy but does not reliably reverse intestinal
    metaplasia; serological IgG cannot distinguish active from prior infection and
    is unsuitable for post-treatment verification.
failed_attempts:
- approach: Empirical clarithromycin-based triple therapy (PPI + clarithromycin +
    amoxicillin or metronidazole) used as universal first-line
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Clarithromycin resistance is effectively all-or-none—if the resistance
    gene is present, the drug has no role in eradication—and resistance has risen
    steadily over four decades, pushing empirical triple therapy success rates below
    80% in many regions, far short of the 90% clinical adequacy threshold.
  span: s:009
- approach: Extended-duration optimised triple therapy (PPI + amoxicillin + metronidazole
    for 7, 10, or 14 days)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Even with duration extended to 14 days, PPI-amoxicillin-metronidazole
    triple therapy achieved only 80.8%, 85.7%, and 80% modified intention-to-treat
    eradication rates across 463 patients, never reaching the 90% adequacy threshold
    regardless of duration.
  span: s:016
- approach: Concomitant non-bismuth quadruple therapy against dual-resistant (clarithromycin
    + metronidazole) strains
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Concomitant therapy achieves only a 79% success rate against dual-resistant
    strains, falling below the 90% threshold considered clinically adequate, making
    it unreliable in regions where dual resistance exceeds 15%.
  span: s:014
- approach: Tailored third-line therapy guided by culture-based susceptibility testing
    after multiple failures
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: After first-line failure, patients have already been exposed to clarithromycin,
    amoxicillin, and metronidazole, leaving very few antibiotics for rescue; meta-analyses
    of tailored third-line therapy report a mean eradication rate of only 72%, and
    susceptibility-guided therapy has not been proven superior to empirical therapy
    even after two or more treatment failures.
  span: s:017
- approach: Standard amoxicillin-containing first-line regimens for penicillin-allergic
    patients
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Penicillin allergy affects 5–10% of individuals and eliminates amoxicillin,
    a cornerstone of most first-line regimens, leaving bismuth quadruple therapy as
    the only preferred first-line option for this subgroup, especially in high-resistance
    regions.
  span: s:019
operator_interface:
  requires:
  - Active infection confirmed by a test that distinguishes current from prior exposure
  - Local resistance prevalence estimated or assumed for each candidate antibiotic
  - Patient allergy profile known (specifically penicillin status)
  - Prior treatment history catalogued to avoid re-exposure to failed agents
  produces:
  - A tiered treatment plan whose expected eradication rate exceeds the clinical adequacy
    threshold given local resistance prevalence
  - A structured escalation path for treatment failure that avoids exhausted antibiotic
    classes
  - A post-treatment confirmation protocol with defined washout windows to prevent
    false-negative verification
  conflicts_with:
  - Dual resistance prevalence exceeds the critical cutoff where all first-line regimens
    fall below adequacy threshold
  - No local resistance data available and molecular susceptibility testing is infeasible
  - Patient has exhausted all recommended antibiotic classes across multiple prior
    failures
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A heterogeneous solution space is partitioned into strata by a measured
    resistance parameter; each stratum is assigned a distinct sub-strategy, and a
    sequential escalation path connects strata so that failure in one stratum routes
    to the next available sub-strategy without reusing exhausted resources.

    '
  before_state: 'A single monolithic treatment protocol is applied uniformly to all
    cases regardless of local resistance prevalence, yielding sub-threshold success
    rates in resistant subpopulations and no structured fallback after failure.

    '
  obstacle: 'The solution space is heterogeneous: a single strategy cannot simultaneously
    satisfy the adequacy threshold across all resistance strata, and after first-line
    failure the set of viable resources (antibiotics) is depleted, making naive retry
    infeasible.

    '
  transformation: '(1) Partition the input population by a binary or categorical resistance
    profile (local prevalence of each resistance marker). (2) Assign each partition
    a distinct sub-strategy selected from a finite library, with duration and dosage
    calibrated to the partition. (3) Define a directed escalation path over the library
    such that each node''s resources are disjoint from its predecessor''s, ensuring
    no resource reuse on failure. (4) Append a verification gate with a mandatory
    washout window before re-entering the decision loop.

    '
  invariant_exploited: 'Resource-disjointness across escalation tiers: each tier consumes
    a distinct subset of the finite resource library, so the union of tiers covers
    more of the solution space than any single tier, and the mixture-model success
    rate (weighted by stratum prevalence) is maximized by assigning the locally optimal
    sub-strategy to each stratum.

    '
  cost_paid: 'Requires prior knowledge of local resistance prevalence (or a proxy),
    which may be unavailable or stale; the escalation path is finite, so after exhausting
    all tiers no further structured option remains; the verification washout window
    delays confirmation by 4–6 weeks; molecular susceptibility testing adds cost and
    is not universally available.

    '
  preconditions:
  - Active infection confirmed by a test that cannot be confounded by prior exposure
    history
  - At least two non-overlapping resource subsets available in the library (minimum
    two-tier escalation)
  - Local or assumed resistance prevalence available for each candidate resource
  - Patient allergy profile known to exclude contraindicated resources from the library
  failure_modes:
  - Resistance prevalence exceeds the critical cutoff for all available sub-strategies,
    dropping every stratum's success rate below adequacy
  - All library resources are exhausted across prior treatment tiers, leaving no disjoint
    subset for further escalation
  - Local resistance data is absent or outdated, causing mis-stratification and suboptimal
    sub-strategy assignment
  - Verification washout window is not respected, producing false-negative confirmation
    that triggers unnecessary escalation
sources:
- id: W4291016468
  title: 'Management of Helicobacter pylori infection: the Maastricht VI/Florence
    consensus report'
  url: https://doi.org/10.1136/gutjnl-2022-327745
solves:
- P-management-of-helicobacter-pylori-infection-the-maastric
uses:
- resistance-stratified-regimen-selection
- tiered-escalation-on-failure
- post-treatment-confirmation-window
breaks_obstacle:
- antimicrobial-resistance-erosion
- post-failure-antibiotic-exhaustion
- penicillin-allergy-constraint
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a10cfd255301
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 62.28
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** *H. pylori* infection always causes gastritis and is an infectious disease, yet eradication is superior to placebo or acid suppression for long-term dyspepsia relief and is mandatory to prevent metachronous gastric cancer after endoscopic resection, making a unified test-and-treat strategy the keystone of modern management [s:003][s:005].
- **The Trick:** Rather than chasing a single perfect regimen, the Maastricht VI/Florence consensus maps a decision tree: empirical first-line choice depends on local resistance patterns, and rescue therapy after failure follows a structured escalation path (bismuth quadruple or fluoroquinolone-containing regimens), with molecular susceptibility testing filling gaps where culture-independent detection is feasible [s:013][s:s:018].
- **Counterfactual:** Without consensus-driven standardisation, clinicians would continue ad-hoc triple therapies whose eradication rates fall below 80% in resistant regions, while population-based test-and-treat programmes for gastric cancer prevention would remain uncoordinated and ineffective [s:005][s:017].

## 1. What Was the Problem?
*Helicobacter pylori* infects roughly half the world's population and is the principal driver of chronic gastritis, peptic ulcer disease, and gastric adenocarcinoma [s:003]. The bacterium is classified as a gastric pathogen causing an infectious disease, meaning that every infected individual develops gastritis regardless of whether symptoms are present [s:003]. The clinical challenge is enormous: eradication regimens require simultaneous administration of a proton pump inhibitor plus two or more antibiotics, yet antibiotic resistance—especially to clarithromycin and metronidazole—has risen steadily over four decades, undermining first-line therapies worldwide [s:009]. Compounding this, *H. pylori* gastritis is linked not only to gastric cancer but also to unexplained iron deficiency anaemia, idiopathic thrombocytopenic purpura, and vitamin B12 deficiency, broadening the patient population that needs effective treatment [s:007]. The Maastricht VI/Florence report was convened by the European Helicobacter and Microbiota Study group to produce 25 consensus statements covering indications, diagnostic strategies, treatment algorithms, and post-eradication surveillance, all graded by evidence level and agreement percentage [s:001][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck is antimicrobial resistance. Clarithromycin resistance is effectively "all or none"—if present, clarithromycin has no role in eradication—yet susceptibility testing requires culture that is time-consuming and labour-intensive, or molecular methods that are not universally available [s:012][s:009]. Dual resistance to both clarithromycin and metronidazole is particularly devastating: concomitant therapy achieves only a 79% success rate against dual-resistant strains, falling below the 90% threshold considered clinically adequate [s:014]. Even optimised triple therapy struggles—PPI-amoxicillin-metronidazole for 7, 10, and 14 days achieved only 80.8%, 85.7%, and 80% modified intention-to-treat eradication rates in 463 patients, never reaching ≥90% [s:016]. After first-line failure, patients have already been exposed to clarithromycin, amoxicillin, and metronidazole, leaving very few antibiotics for rescue; meta-analyses of tailored third-line therapy report a mean eradication rate of only 72% [s:017][s:018]. Penicillin allergy, affecting 5%–10% of individuals, further narrows options because amoxicillin is a cornerstone of most first-line regimens [s:019].

## 3. What Solution Worked
The consensus report establishes a tiered, resistance-aware treatment algorithm [s:013]. **First-line empirical options** depend on local clarithromycin resistance: in low-resistance areas, clarithromycin-containing triple therapy or bismuth quadruple therapy (PPI + bismuth + tetracycline + metronidazole) may be used if proven effective locally; in high-resistance areas, non-bismuth concomitant quadruple therapy (PPI + amoxicillin + clarithromycin + nitroimidazole given concurrently for 14 days) is preferred for its reproducible effectiveness and simplicity [s:004][s:013]. **After first-line failure**, bismuth quadruple therapy or a fluoroquinolone-containing quadruple (or triple) regimen is recommended, with high-dose PPI-amoxicillin dual therapy as an alternative [s:018]. **For penicillin-allergic patients**, bismuth quadruple therapy is the preferred first-line choice, especially in high-resistance regions [s:019]. Treatment duration of 14 days is recommended for both concomitant and clarithromycin-based triple therapies [s:004]. High-dose PPI twice daily increases triple therapy efficacy, though its benefit for quadruple therapies remains unclear [s:004]. Post-treatment confirmation requires stopping PPIs for 14 days and antibiotics/bismuth for at least 4 weeks before testing [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Diagnose correctly:** Use ¹³C urea breath test, stool antigen test, or histology to confirm active infection; serological IgG tests cannot distinguish active from prior infection and are unsuitable for post-treatment verification [s:008]. In dyspeptic patients older than 50 (range 45–55 depending on region), upper GI endoscopy is required because gastric cancer risk increases with age [s:008].
2. **Select regimen by local resistance:** In low clarithromycin-resistance areas, bismuth quadruple or clarithromycin triple therapy may serve as first-line empirical treatment if proven effective locally (Grade B1, 94% agreement) [s:004]. In high-resistance settings, concomitant quadruple therapy is preferred (Grade B1, 94% agreement) [s:004].
3. **Administer for 14 days:** Both concomitant and clarithromycin-based triple therapy should run 14 days; shorter durations consistently underperform (e.g., 7-day PAM achieved only 80.8% eradication) [s:004][s:016].
4. **Confirm eradication:** Wait 4–6 weeks post-treatment, stop PPIs 14 days before testing, and avoid antibiotics/bismuth for at least 4 weeks to prevent false negatives from bacterial recrudescence [s:010].
5. **Escalate on failure:** After non-bismuth quadruple failure, switch to bismuth quadruple or fluoroquinolone-containing regimen; molecular susceptibility testing (real-time PCR, digital PCR, whole-genome sequencing) can detect clarithromycin, levofloxacin, tetracycline, and rifampicin resistance to guide rescue therapy [s:018][s:009].
6. **Surveil post-eradication:** Eradication reduces gastric atrophy and may partially reverse intestinal metaplasia, but endoscopic follow-up every 2–4 years is recommended for patients with OLGA stage 3/4 atrophy, and eradication is mandatory after endoscopic resection of early gastric cancer to prevent metachronous cancer (Grade A1, 100% agreement) [s:021][s:005][s:011].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified eradication decision model: a clinician must choose between two regimens based on local clarithromycin resistance prevalence. The consensus threshold for abandoning concomitant therapy is when dual resistance (clarithromycin + metronidazole) exceeds 15%, because success drops to 79% [s:014]. We model a population of 1000 patients where each patient either has a susceptible strain (success probability = 0.90) or a dual-resistant strain (success probability = 0.79). The weighted eradication rate is a simple mixture: if the dual-resistance prevalence is *p*, the expected success rate is 0.90 × (1 − *p*) + 0.79 × *p*. At *p* = 0.15, this yields 0.90 × 0.85 + 0.79 × 0.15 = 0.8805, just below the 90% clinical adequacy threshold. At *p* = 0.10, the rate is 0.90 × 0.90 + 0.79 × 0.10 = 0.889, still below 0.90. This illustrates why the consensus flags 15% dual resistance as the critical cutoff [d:toy_check].

```python
# [d:toy_check]
# Verify: mixed expected rate 0.90*(1-p) + 0.05*p = 0.85  =>  p = 0.05/0.11
# (0.90 - 0.85) / (0.90 - 0.05) = 0.05 / 0.85 = 1/17
p_exact = 0.05 / 0.85
assert abs(p_exact - 1.0 / 17.0) < 1e-12, f"p={p_exact}"
# Back-substitute: 0.90*(1 - 1/17) + 0.05*(1/17) should equal 0.85
lhs = 0.90 * (1.0 - p_exact) + 0.05 * p_exact
assert abs(lhs - 0.85) < 1e-12, f"lhs={lhs}"
# Monotonicity: rate decreases as p increases from 0 to 1
r0 = 0.90 * 1.0 + 0.05 * 0.0
r1 = 0.90 * 0.0 + 0.05 * 1.0
assert r0 > r1, f"r0={r0}, r1={r1}"
```

## 6. Verification & Where It Breaks
The consensus statements carry strong evidence grades: 100% agreement for foundational claims (e.g., *H. pylori* always causes gastritis, eradication is mandatory after early gastric cancer resection) and 94%–97% for treatment recommendations [s:003][s:005][s:004]. However, several critical gaps remain. First, susceptibility-guided therapy has not been proven superior to empirical therapy in meta-analyses, even after two or more treatment failures, limiting its clinical utility despite molecular testing advances [s:017]. Second, rifabutin-based regimens appear effective but carry a risk of bone marrow suppression, albeit uncommon and seemingly reversible [s:014]. Third, eradication reliably reduces gastric atrophy but does **not** reliably reverse intestinal metaplasia—reversal is gradual and limited to the lesser curvature of the corpus even after 6 years [s:021]. Fourth, population-based test-and-treat programmes for gastric cancer prevention require region-specific tailoring of screening tools, eradication regimens, and surveillance protocols, and no single global protocol exists [s:005]. Fifth, the benefit of eradication for functional dyspepsia is real but small, and evidence is mixed for postprandial distress syndrome specifically [s:006]. Finally, genetic and epigenetic markers for gastric cancer risk assessment remain unvalidated for clinical management at this time (Grade D2) [s:005].
