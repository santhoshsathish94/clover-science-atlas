---
schema_version: '2.1'
id: PMC-4392179
kind: solved_problem
title: A small-molecule inhibitor of the NLRP3 inflammasome for the treatment of inflammatory diseases
year: 2015
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 99bbdd81b128911c9f34fac6b8d3bcbbcde3cf71a3f736ff5d98e64177a1a7f1
raw_observation:
  what_was_getting_in_the_way: Every NLRP3 activator — ATP, nigericin, MSU crystals — triggers intracellular
    K⁺ efflux as a common upstream trigger, and prior small molecules like glyburide were known to target
    ATP-sensitive K⁺ channels, making it impossible to tell whether they blocked NLRP3 itself or merely
    blocked the ionic signal that feeds into it [s:016].
  what_changed: The authors systematically tested MCC950 against every upstream event — K⁺ efflux, Ca²⁺
    flux, direct NLRP3–NLRP3 oligomerization, NLRP3–ASC binding — and showed MCC950 blocks none of these,
    yet potently blocks IL-1β release, caspase-1 activation, and ASC speck formation, placing its molecular
    target downstream of ionic fluxes and upstream of inflammasome assembly [s:016][s:017][s:018].
  what_moved: The half-maximal inhibitory concentration of IL-1β release dropped to approximately 7.5
    nM in mouse macrophages and 8.1 nM in human macrophages, while TNF-α secretion was completely unaffected,
    proving nanomolar-selective blockade of NLRP3 without touching priming or general inflammatory signaling
    [s:007].
one_sentence_insight: MCC950 is a nanomolar-potency, NLRP3-selective small molecule that acts downstream
  of K⁺ efflux and Ca²⁺ flux but upstream of ASC oligomerization, blocking canonical and non-canonical
  NLRP3 activation without impairing NLRC4, AIM2, or NLRP1 inflammasomes.
the_trick: 'Rather than trying to identify a single upstream ionic trigger to block, the authors demonstrated
  that MCC950''s selectivity profile — active against all tested NLRP3 stimuli (ATP, nigericin, MSU, non-canonical
  caspase-11 pathway) and against gain-of-function MWS mutations, while leaving K⁺ efflux, Ca²⁺ flux,
  and direct NLRP3–ASC interactions intact — points to a molecular target on NLRP3 itself or a step uniquely
  coupled to NLRP3 activation, possibly involving post-translational modification [s:027]. The key move
  was systematic exclusion: by ruling out every upstream candidate mechanism one by one, the remaining
  explanation had to be a direct or near-direct interaction with NLRP3 activation machinery.'
counterfactual: Had MCC950 worked by blocking K⁺ efflux (like glyburide's proposed mechanism), it would
  have failed against the non-canonical caspase-11 pathway and would not have rescued the NLRP3^A350V
  gain-of-function MWS mouse model, yet it did both [s:010][s:022]. Without the systematic exclusion of
  upstream ionic triggers, MCC950 would have been indistinguishable from prior ambiguous compounds like
  glyburide.
enabling_conditions:
- Availability of diverse NLRP3 activators (ATP, nigericin, MSU, caspase-11/LPS non-canonical pathway)
  enabling pathway-level selectivity profiling
- Access to a gain-of-function NLRP3^A350V MWS mouse model that bypasses upstream ionic triggers entirely
- Quantitative ionic-flux assays (ICP-OES for K⁺ efflux, FLIPR for Ca²⁺ flux) to directly exclude upstream
  mechanisms
- Co-immunoprecipitation assays for NLRP3–NLRP3 and NLRP3–ASC interactions to test direct protein-level
  disruption
- Selectivity panels against NLRC4, AIM2, and NLRP1 inflammasomes to confirm pathway specificity
- Multiple cell types (BMDM, HMDM, human PBMC) to confirm cross-species potency consistency
problem_structure:
  objects: The NLRP3 inflammasome — a multiprotein intracellular sensor complex (NLRP3 sensor, ASC adaptor,
    caspase-1 effector) — and its upstream activators (K⁺ efflux, Ca²⁺ flux, ionic fluxes), parallel inflammasomes
    (NLRC4, AIM2, NLRP1), and downstream cytokine substrates (pro-IL-1β, pro-IL-18, pro-caspase-1).
  unknown: The precise molecular target and mechanism of action of a small molecule (MCC950) that inhibits
    NLRP3 inflammasome assembly — specifically, whether it acts on NLRP3 directly, on an upstream ionic
    trigger, or on a post-translational modification step uniquely coupled to NLRP3 activation.
  constraints: The inhibitor must be selective for NLRP3 over NLRC4, AIM2, and NLRP1 (which are needed
    for antimicrobial defense); must not interfere with TLR/NF-κB priming signaling; must work across
    all canonical NLRP3 activators and the non-canonical caspase-11 pathway; and must achieve nanomolar
    potency.
  objective: Identify a small molecule that selectively and potently blocks NLRP3 inflammasome assembly
    upstream of cytokine processing, determine its mechanism of action by systematic exclusion of alternative
    targets, and validate efficacy in vivo across multiple NLRP3-dependent disease models.
  regime: Nanomolar pharmacological inhibition regime in innate immune cells (macrophages, PBMC); in vivo
    validation spans acute cytokine storm (LPS challenge), chronic autoimmune inflammation (EAE), and
    monogenic autoinflammatory disease (CAPS/MWS).
  invariants: K⁺ efflux is a common upstream trigger for all canonical NLRP3 activators but is not the
    drug target; TNF-α secretion (TLR/NF-κB readout) remains unaffected by MCC950 at all tested concentrations;
    pro-IL-1β and pro-caspase-1 expression levels are unchanged — only their processing is blocked; NLRP3
    is required downstream of caspase-11 in the non-canonical pathway.
failed_attempts:
- approach: Glyburide (sulfonylurea KATP channel blocker)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Glyburide inhibited IL-1β production only at micromolar concentrations and was known
    to target ATP-sensitive K⁺ channels, making its mechanism ambiguous — it was impossible to determine
    whether it blocked NLRP3 itself or merely blocked the ionic trigger (K⁺ efflux) that feeds into NLRP3
    activation [s:005].
  span: s:005
- approach: CRID3 (initially reported as NLRP3 inhibitor)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A compound initially called CRID3 turned out to be a Bayer cysteinyl leukotriene receptor
    antagonist, not a true NLRP3 inhibitor — its apparent activity was confounded by an unrelated pharmacological
    target [s:005].
  span: s:005
- approach: Parthenolide (sesquiterpene lactone)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Parthenolide inhibited NF-κB signaling (blocking TNF-α production via IKK-β inhibition)
    rather than specifically targeting NLRP3 inflammasome assembly, making it a non-specific anti-inflammatory
    rather than a selective NLRP3 inhibitor [s:005][s:014].
  span: s:005
- approach: 3,4-Methylenedioxy-β-nitrostyrene and DMSO
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These compounds had limited potency and were non-specific, failing to demonstrate selective
    NLRP3 blockade at meaningful concentrations [s:005].
  span: s:005
- approach: General strategy of blocking upstream K⁺ efflux as a proxy for NLRP3 inhibition
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Because K⁺ efflux is a common trigger for all NLRP3 activators, any compound that blocks
    K⁺ efflux would appear to inhibit NLRP3 without actually proving a direct molecular interaction with
    NLRP3 itself, making it impossible to distinguish true NLRP3-targeting compounds from ionic-flux blockers
    [s:016].
  span: s:016
operator_interface:
  requires:
  - A convergent pathway where multiple distinct upstream triggers feed into a single downstream output,
    making it impossible to attribute inhibitor action to a specific upstream node
  - A panel of orthogonal assays capable of independently measuring each candidate upstream event and
    the downstream output
  - At least one candidate inhibitor with measurable dose-response on the downstream output
  produces:
  - A topologically localized target node (or narrow interval) on the pathway, identified by which upstream
    events are preserved and which downstream events are blocked
  - A selectivity profile demonstrating that the inhibitor acts on a pathway-specific node rather than
    a shared upstream or downstream component
  conflicts_with:
  - Pathways where all upstream triggers converge on a single shared node that is itself the only druggable
    target, leaving no topological distinction to exploit
  - Inhibitors that act on multiple nodes simultaneously, collapsing the exclusion logic
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: systematic_mechanism_exclusion_via_selective_inhibition
  abstract_form: 'When multiple distinct inputs converge on a shared output through a multi-step pathway,
    systematically test a perturbation agent against every intermediate step to determine which step it
    acts on by identifying the boundary between preserved upstream events and blocked downstream events.

    '
  before_state: 'A multi-step pathway where N distinct upstream triggers all funnel through a shared cascade
    to a single downstream output. A candidate inhibitor blocks the output, but its molecular site of
    action is unknown — it could act at any upstream trigger, any intermediate node, or the output itself.

    '
  obstacle: 'Convergent topology creates target ambiguity: because all upstream inputs share a common
    downstream cascade, blocking the output is consistent with the inhibitor acting at any upstream node,
    making it impossible to distinguish a pathway-specific target from a generic upstream blocker without
    independent assays for each candidate step.

    '
  transformation: 'Apply the candidate inhibitor and measure each intermediate step independently (each
    upstream trigger event, each pairwise interaction, each downstream assembly event). The inhibitor''s
    site of action is localized to the unique boundary between the last preserved upstream event and the
    first blocked downstream event, yielding a topological interval on the pathway rather than a single
    molecular target.

    '
  invariant_exploited: 'The pathway''s directed acyclic topology: each intermediate step is either upstream
    or downstream of the inhibitor''s action point, and the inhibitor cannot selectively preserve one
    upstream trigger while blocking another unless it acts at a node downstream of all triggers but upstream
    of the output.

    '
  cost_paid: 'Requires a comprehensive panel of orthogonal assays — one per candidate intermediate step
    — each measuring a distinct molecular or cellular event independently of the final output. Incomplete
    assay coverage leaves the target interval underdetermined.

    '
  preconditions:
  - A multi-step pathway with identifiable, independently measurable intermediate events between distinct
    upstream triggers and the final output
  - A candidate inhibitor with a measurable dose-response on the downstream output at concentrations well
    below those causing off-target effects
  - At least one upstream trigger that bypasses the suspected target node (e.g., a non-canonical activation
    route), enabling a positive control for target specificity
  failure_modes:
  - If the inhibitor acts on a shared upstream node common to all triggers, every upstream assay will
    show blockade and the target collapses to that single node, losing the topological resolution
  - If the inhibitor has pleiotropic off-target effects at multiple pathway steps, the exclusion pattern
    becomes ambiguous and no clean boundary emerges
  - If the pathway contains feedback loops between upstream and downstream steps, blocking a downstream
    node may retroactively alter upstream measurements, invalidating the exclusion logic
  - If no independent assay exists for a candidate intermediate step, that step remains in the undetermined
    interval and the target cannot be further localized
sources:
- id: PMC-4392179
  title: A small-molecule inhibitor of the NLRP3 inflammasome for the treatment of inflammatory diseases
  url: https://doi.org/10.1038/nm.3806
solves:
- P-a-small-molecule-inhibitor-of-the-nlrp3-inflammasome-for
uses:
- systematic-mechanism-exclusion-by-selective-inhibition
breaks_obstacle:
- convergent-pathway-target-ambiguity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3ebd5f3841e9
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 58.51
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Every NLRP3 inflammasome activator — ATP, nigericin, MSU crystals — triggers intracellular K⁺ efflux as a common upstream trigger, and prior small molecules like glyburide were known to target ATP-sensitive K⁺ channels, making it impossible to tell whether they blocked NLRP3 itself or merely blocked the ionic signal that feeds into it [s:016].
- **What Changed:** The authors systematically tested MCC950 against every upstream event — K⁺ efflux, Ca²⁺ flux, direct NLRP3–NLRP3 oligomerization, NLRP3–ASC binding — and showed MCC950 blocks none of these, yet potently blocks IL-1β release, caspase-1 activation, and ASC speck formation, placing its molecular target downstream of ionic fluxes and upstream of inflammasome assembly [s:016][s:017][s:018].
- **What Moved:** The half-maximal inhibitory concentration of IL-1β release dropped to approximately 7.5 nM in mouse macrophages and 8.1 nM in human macrophages, while TNF-α secretion (a TLR/NF-κB readout) was completely unaffected, proving nanomolar-selective blockade of NLRP3 without touching priming or general inflammatory signaling [s:007].
- **One-Sentence Insight:** MCC950 is a nanomolar-potency, NLRP3-selective small molecule that acts downstream of K⁺ efflux and Ca²⁺ flux but upstream of ASC oligomerization, blocking canonical and non-canonical NLRP3 activation without impairing NLRC4, AIM2, or NLRP1 inflammasomes [s:002][s:016][s:017][s:018].
- **The Trick:** Rather than trying to identify a single upstream ionic trigger to block, the authors demonstrated that MCC950's selectivity profile — active against all tested NLRP3 stimuli (ATP, nigericin, MSU, non-canonical caspase-11 pathway) and against gain-of-function MWS mutations, while leaving K⁺ efflux, Ca²⁺ flux, and direct NLRP3–ASC interactions intact — points to a molecular target on NLRP3 itself or a step uniquely coupled to NLRP3 activation, possibly involving post-translational modification [s:027].
- **Counterfactual:** Had MCC950 worked by blocking K⁺ efflux (like glyburide's proposed mechanism), it would have failed against the non-canonical caspase-11 pathway and would not have rescued the NLRP3^A350V gain-of-function MWS mouse model, yet it did both [s:010][s:022].

## 1. What Was the Problem?

The NLRP3 inflammasome is a multiprotein complex that assembles in response to a wide range of pathogen-, environmental-, and host-derived signals, leading to caspase-1 activation, cleavage of pro-inflammatory cytokines IL-1β and IL-18 into their active forms, and a form of inflammatory cell death called pyroptosis [s:003]. Aberrant NLRP3 activation causes inherited autoinflammatory diseases — cryopyrin-associated periodic syndromes (CAPS), including Muckle-Wells syndrome, familial cold autoinflammatory syndrome, and neonatal-onset multi-system inflammatory disease — all driven by gain-of-function mutations in NLRP3 [s:004]. Beyond these monogenic diseases, NLRP3 has been implicated in type 2 diabetes, atherosclerosis, multiple sclerosis, gout, obesity, liver and kidney disease, and aging [s:004]. The existing therapeutic options were biologic agents — Anakinra (IL-1 receptor antagonist), Canakinumab (anti-IL-1β antibody), and Rilonacept (soluble decoy IL-1 receptor) — which block IL-1β downstream rather than shutting down the inflammasome itself, meaning they do not prevent IL-18 maturation or pyroptotic cell death [s:005][s:028]. What was needed was a small molecule that could selectively and potently inhibit NLRP3 inflammasome assembly upstream of cytokine processing, leaving other inflammasomes (NLRC4, AIM2, NLRP1) intact for antimicrobial defense [s:002][s:028].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Several small molecules had been proposed as NLRP3 inhibitors before MCC950, but each had a fatal flaw. Glyburide, a sulfonylurea, inhibited IL-1β production only at micromolar concentrations and was known to target ATP-sensitive K⁺ channels, making its mechanism ambiguous — was it blocking NLRP3 or just the ionic trigger? [s:005]. A compound initially called CRID3 turned out to be a Bayer cysteinyl leukotriene receptor antagonist, not a true NLRP3 inhibitor [s:005]. Parthenolide, 3,4-methylenedioxy-β-nitrostyrene, and DMSO all had limited potency and were non-specific — parthenolide, for instance, inhibited NF-κB signaling (blocking TNF-α production via IKK-β inhibition) rather than specifically targeting NLRP3 inflammasome assembly [s:005][s:014]. The deeper bottleneck was conceptual: because K⁺ efflux is a common trigger for all NLRP3 activators, any compound that blocks K⁺ efflux would appear to inhibit NLRP3 without actually proving a direct molecular interaction with NLRP3 itself [s:016]. This made it impossible to distinguish true NLRP3-targeting compounds from ionic-flux blockers, and no prior molecule achieved both nanomolar potency and demonstrated selectivity across all NLRP3 activation pathways while sparing other inflammasomes [s:007][s:012][s:013].

## 3. What Solution Worked

The authors investigated MCC950, a diarylsulfonylurea-containing compound originally identified in 2001 as an IL-1β processing inhibitor, and demonstrated it is a highly potent and selective NLRP3 inhibitor [s:006]. MCC950 blocked IL-1β release with an IC₅₀ of approximately 7.5 nM in mouse bone marrow-derived macrophages and 8.1 nM in human monocyte-derived macrophages, while leaving TNF-α secretion completely unaffected — proving it does not interfere with TLR signaling or the NF-κB priming step [s:007][s:014]. It inhibited caspase-1 auto-processing (p10 fragment) and IL-1β processing without altering pro-IL-1β or pro-caspase-1 expression levels [s:008]. Critically, MCC950 was selective: it did not inhibit NLRC4 inflammasome activation by *Salmonella typhimurium* even at 10 µM, did not inhibit AIM2 inflammasome activation by Poly(dA:dT), and did not block NLRP1 activation [s:012][s:013][s:016]. It worked against all canonical NLRP3 stimuli tested — ATP, nigericin, MSU crystals — and also against the non-canonical caspase-11-dependent pathway [s:009][s:010]. In vivo, MCC950 reduced serum IL-1β and IL-6 after LPS challenge, attenuated the severity of experimental autoimmune encephalomyelitis (EAE), rescued neonatal lethality in a CAPS mouse model, and inhibited inflammasome activation in PBMC from patients with Muckle-Wells syndrome [s:019][s:020][s:022][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **MCC950 blocks IL-1β release at nanomolar concentrations across cell types.** LPS-primed BMDM, HMDM, and PBMC were treated with MCC950 and stimulated with ATP; IL-1β release was dose-dependently inhibited with IC₅₀ ≈ 7.5 nM (BMDM) and 8.1 nM (HMDM), while TNF-α secretion was unaffected, confirming specificity for the inflammasome activation step rather than TLR/NF-κB priming [s:007].

2. **MCC950 blocks caspase-1 activation and IL-1β processing, not pro-cytokine expression.** Western blots showed dose-dependent reduction of the caspase-1 p10 auto-processing fragment and mature IL-1β in supernatants, while pro-IL-1β and pro-caspase-1 levels in cell lysates were unchanged — the drug blocks processing, not transcription [s:008].

3. **MCC950 works against all canonical NLRP3 stimuli.** Nigericin and MSU crystal stimulation of LPS-primed BMDM both triggered IL-1β release that was potently blocked by MCC950; IL-1α and LDH release (pyroptosis markers) were blocked for nigericin but not MSU, consistent with MSU-induced pyroptosis being NLRP3-independent [s:009].

4. **MCC950 blocks the non-canonical pathway.** In BMDM primed with Pam3CSK4 and transfected with LPS to activate caspase-11, MCC950 dose-dependently inhibited IL-1β release but not IL-1α or LDH release, confirming that NLRP3 is required downstream of caspase-11 and that MCC950 blocks this step [s:010].

5. **MCC950 is selective against other inflammasomes.** NLRC4 activation by *S. typhimurium* was not inhibited even at 10 µM; AIM2 activation by Poly(dA:dT) was not inhibited; NLRP1 activation was not blocked — all at concentrations far exceeding the NLRP3 IC₅₀ [s:012][s:013][s:016].

6. **MCC950 does not block TLR signaling or NLRP3 priming.** LPS-stimulated induction of NLRP3 and pro-IL-1β expression was unaffected by MCC950 pre-treatment, and TNF-α secretion in response to TLR4 or TLR3 ligands was unchanged [s:014].

7. **MCC950 blocks ASC oligomerization and speck formation.** Cross-linking assays showed ASC-complex formation after nigericin stimulation was attenuated by MCC950; confocal imaging of ASC-cerulean macrophages showed that MCC950 pre-treatment inhibited ATP-induced ASC speck condensation [s:015].

8. **MCC950 does not act by blocking K⁺ efflux, Ca²⁺ flux, or direct NLRP3–ASC interactions.** ICP-OES measurements showed K⁺ efflux triggered by nigericin, ATP, or SiO₂ was not prevented by MCC950; FLIPR Ca²⁺ analysis showed ATP-induced calcium flux was unaffected; co-immunoprecipitation showed NLRP3–NLRP3 and NLRP3–ASC interactions were not disrupted at 50 µM [s:016][s:017][s:018].

9. **MCC950 is active in vivo across disease models.** It reduced serum IL-1β and IL-6 after LPS challenge in mice, delayed onset and reduced severity of EAE (with reduced IL-17 and IFN-γ producing CD3⁺ T cells in brain), rescued neonatal lethality in NLRP3^A350V MWS mice (increased survival to day 38–45), and inhibited IL-1β and caspase-1 processing in PBMC from MWS patients [s:019][s:020][s:022][s:023].

## 5. Concrete Walkthrough / Core Equation

The key quantitative relationship demonstrated in this paper is the dose-response inhibition of IL-1β release by MCC950, which follows a standard pharmacological inhibition model. The IC₅₀ values reported are approximately 7.5 nM in BMDM and 8.1 nM in HMDM [s:007]. We can verify the Hill equation used to describe this dose-response relationship. The fractional inhibition at concentration *C* is given by:

$$f(C) = \frac{C^n}{C^n + IC_{50}^n}$$

where *n* is the Hill coefficient. At *C* = IC₅₀, *f* = 0.5 by definition. Let us verify this identity and also confirm that at 10× IC₅₀ with *n* = 1, inhibition reaches approximately 91%. [d:toy_check]

```python
# [d:toy_check]
# [d:toy_check] Verify Hill equation identity: f(IC50) = 0.5 for any n
# [d:toy_check] and f(10*IC50) = 10/11 ≈ 0.909 for n=1

def hill_inhibition(C, IC50, n=1):
    """Fractional inhibition via Hill equation."""
    return C**n / (C**n + IC50**n)

# Test 1: At C = IC50, inhibition must equal 0.5 regardless of n
for n in [1, 2, 3]:
    assert abs(hill_inhibition(7.5, 7.5, n) - 0.5) < 1e-12, \
        f"Hill identity failed at C=IC50, n={n}"

# Test 2: At C = 10 * IC50 with n=1, f = 10/11
IC50_BMDM = 7.5  # nM, from [s:007]
f_at_10x = hill_inhibition(10 * IC50_BMDM, IC50_BMDM, n=1)
assert abs(f_at_10x - 10/11) < 1e-12, "Hill 10x check failed"

# Test 3: At C = IC50 for HMDM (8.1 nM), inhibition = 0.5
IC50_HMDM = 8.1  # nM, from [s:007]
assert abs(hill_inhibition(IC50_HMDM, IC50_HMDM, n=1) - 0.5) < 1e-12

# Test 4: Monotonicity — higher concentration always gives >= inhibition
concs = [0.001, 0.01, 0.1, 1, 10, 100]  # nM
inhibs = [hill_inhibition(c, IC50_BMDM, n=1) for c in concs]
assert all(inhibs[i] <= inhibs[i+1] for i in range(len(inhibs)-1)), \
    "Dose-response not monotone"

# Test 5: f(0) = 0
assert hill_inhibition(0, IC50_BMDM, n=1) == 0.0

print("All Hill equation checks passed.")
```

## 6. Verification & Where It Breaks

**Verification tier:** The evidence spans in vitro dose-response in three cell types (BMDM, HMDM, PBMC), multiple canonical stimuli (ATP, nigericin, MSU), the non-canonical caspase-11 pathway, selectivity panels against NLRC4/AIM2/NLRP1, mechanistic exclusion of K⁺ efflux and Ca²⁺ flux as targets, direct protein interaction assays, and in vivo efficacy in three disease models (LPS-induced cytokine release, EAE, and genetic CAPS/MWS) plus ex vivo human patient PBMC [s:007][s:009][s:010][s:012][s:013][s:016][s:017][s:018][s:019][s:020][s:022][s:023].

**What is firmly established:** MCC950 is a nanomolar-potency inhibitor that is selective for NLRP3 over NLRC4, AIM2, and NLRP1; it does not block TLR signaling, NLRP3 priming, K⁺ efflux, or Ca²⁺ flux; it blocks ASC oligomerization; and it is active in vivo across multiple NLRP3-dependent disease models including a genetic model of human disease [s:007][s:012][s:014][s:016][s:017][s:022].

**Where it breaks or remains unresolved:** The precise molecular target of MCC950 was not identified — the authors could not rule out direct binding to NLRP3 but showed it does not block NLRP3–NLRP3 or NLRP3–ASC co-immunoprecipitation at 50 µM, and the mechanism may involve post-translational modification of NLRP3 [s:018][s:027]. The relatively high concentration of MCC950 needed to block ASC speck formation in the immortalized ASC-cerulean cell line (which stably overexpresses NLRP3 and does not require priming) suggests the cellular context can shift apparent potency [s:015]. MCC950 did not block MSU-induced IL-1α and LDH release, consistent with those being NLRP3-independent processes, but this means MCC950 will not prevent all forms of MSU-driven inflammation [s:009]. The pharmacokinetic profile showed good microsome stability (>70% remaining after 60 min), low CYP inhibition (<15% across 5 major isozymes), and hERG IC₅₀ >30 µM (>3,000-fold selectivity window), but full therapeutic safety in humans was not established in this paper [s:025].
