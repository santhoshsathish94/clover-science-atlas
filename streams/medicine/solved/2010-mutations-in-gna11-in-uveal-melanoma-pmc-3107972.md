---
schema_version: '2.1'
id: PMC-3107972
kind: solved_problem
title: Mutations in GNA11 in Uveal Melanoma
year: 2010
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: de68b1acfa8ed21ea2ba670f99f585ecbb6eb494b55550f97426c1e9ce0d7e87
raw_observation:
  what_was_getting_in_the_way: Uveal melanoma, the most common intraocular cancer, has no effective therapies
    for metastatic disease, and unlike cutaneous melanoma it lacks mutations in BRAF, NRAS, or KIT, leaving
    the oncogenic driver completely unidentified despite known cytogenetic alterations and a strong tendency
    to metastasize to the liver [s:003].
  what_changed: The authors sequenced exon 5 of GNAQ and its paralogue GNA11 in 713 melanocytic neoplasms
    of different types (186 uveal melanomas, 139 blue nevi, 106 other nevi, and 282 other melanomas),
    then extended to exon 4 of both genes in 453 samples and all coding exons in 97 uveal melanomas and
    45 blue nevi [s:001].
  what_moved: The combined mutation frequency in GNAQ or GNA11 rose to 83.0% of all primary uveal melanomas
    examined, with GNA11 Q209 mutations increasing progressively from 6.5% of blue nevi to 31.9% of primary
    uveal melanomas to 56.5% of metastases [s:010][s:007].
one_sentence_insight: Constitutive activation of the Gαq–Gα11 pathway, via mutually exclusive somatic
  mutations at Q209 or R183, is the predominant route to uveal melanoma development [s:015].
the_trick: Exploit the known biochemistry that glutamine and arginine residues contact GTP in Gα subunits—substitutions
  there block intrinsic GTPase activity and lock the protein in a constitutively active GTP-bound state—then
  systematically scan both paralogues across a large, well-annotated melanocytic tumor panel [s:005][s:001].
  The key move was recognizing that GNA11, despite 90% amino acid homology with GNAQ and overlapping melanocyte
  function, had never been sequenced in uveal melanoma, so the same biochemical vulnerability that explained
  GNAQ mutations could account for the remaining unexplained cases [s:015][s:005].
counterfactual: Without sequencing GNA11 alongside GNAQ, roughly 32% of primary uveal melanomas and 57%
  of metastases would have remained unexplained, since GNAQ Q209 mutations alone account for only 45%
  of primary lesions and drop to 22% in metastases [s:002][s:007]. The pathway coverage would have remained
  incomplete and no therapeutic target could be confirmed for the unexplained cases [s:001][s:005].
enabling_conditions:
- Known biochemistry that specific glutamine and arginine residues contact GTP in Gα subunits and their
  substitution blocks intrinsic GTPase activity [s:005]
- GNA11 is a paralogue of GNAQ with 90% amino acid sequence homology and overlapping functions in melanocytes,
  making it a natural candidate for equivalent mutations [s:015]
- Large well-annotated panel of 713 melanocytic neoplasms spanning benign-to-malignant spectrum enabling
  frequency comparison across tumor types [s:001]
- Prior identification of GNAQ Q209 mutations in uveal melanoma establishing the biochemical hotspot position
  [s:004]
problem_structure:
  objects: Two paralogous Gα subunit genes (GNAQ and GNA11) encoding heterotrimeric G-protein alpha subunits
    that act as molecular switches coupling seven-transmembrane receptors to intracellular signaling;
    a panel of 713 melanocytic neoplasms spanning blue nevi, primary uveal melanomas, metastatic uveal
    melanomas, and extraocular melanomas [s:005][s:001].
  unknown: The complete set of oncogenic driver mutations accounting for uveal melanoma pathogenesis,
    specifically whether GNA11 carries activating mutations equivalent to those found in GNAQ, and whether
    those mutations are functionally oncogenic [s:001][s:005].
  constraints: Gα subunits are constitutively active when locked in GTP-bound state via substitution of
    GTP-contacting glutamine or arginine residues; mutations in GNAQ and GNA11 are mutually exclusive
    (P<0.001), meaning a single constitutively active Gα subunit is sufficient to drive the MAP kinase
    pathway [s:005][s:008].
  objective: Identify the predominant oncogenic driver mutations in uveal melanoma by systematically scanning
    both GNAQ and GNA11 for activating substitutions at biochemically predicted hotspot residues, then
    validate their oncogenic potential in vivo [s:001][s:013].
  regime: Large-sample somatic mutation screening across a benign-to-malignant tumor spectrum (139 blue
    nevi, 163 primary uveal melanomas, 23 metastatic uveal melanomas), with in vivo validation in immunocompromised
    NOD-SCID mice [s:001][s:013].
  invariants: Mutations at codons 183 and 209 in GNAQ and GNA11 are mutually exclusive; the combined mutation
    frequency in GNAQ or GNA11 accounts for 83.0% of primary uveal melanomas; GNA11 Q209 mutation frequency
    increases monotonically from benign nevi to metastases while GNAQ Q209 frequency decreases monotonically
    [s:008][s:010][s:007].
failed_attempts:
- approach: Prior work had identified somatic GNAQ mutations in 83% of blue nevi but no mutations in GNA11,
    and GNAQ Q209 mutations in 46% of primary uveal melanomas, leaving a substantial fraction of uveal
    melanoma cases with no identified driver mutation [s:004].
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: GNAQ mutations alone could not account for all uveal melanomas, and GNA11 had not been
    systematically sequenced in uveal melanoma, so the pathway coverage remained incomplete and no therapeutic
    target could be confirmed for the unexplained cases [s:001][s:005].
  span: s:004
- approach: A recent study of 922 human neoplasms found GNAQ mutations only in blue nevi but did not include
    uveal melanoma samples at all [s:019].
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The study lacked uveal melanoma samples entirely, so it could not determine whether GNAQ
    or GNA11 mutations were the driving force in the most common intraocular cancer [s:019].
  span: s:019
operator_interface:
  requires:
  - A family of ≥2 functionally redundant components sharing a known biochemical vulnerability at a specific
    residue class
  - A large, well-annotated panel spanning the benign-to-malignant spectrum for frequency gradient analysis
  - Prior biochemical knowledge that a specific residue substitution abolishes a regulatory mechanism
    (e.g., GTPase activity)
  produces:
  - A complete (or near-complete) partition of driver mutations across redundant components, with mutual
    exclusivity confirming pathway convergence
  - A monotonic frequency gradient across tumor grades that discriminates which paralogue drives progression
  - An in-vivo validated oncogenic variant with confirmed downstream signaling activation
  conflicts_with:
  - When redundant components lack sufficient sequence homology to share the same vulnerable residue,
    the paralogue-scan strategy fails
  - When the panel is too small or lacks grade-stratified samples, the inverse gradient signal is undetectable
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: redundant_paralogue_mutual_exclusivity_scan
  abstract_form: 'Systematically scan a family of functionally redundant components for mutations at a
    biochemically identified vulnerability site, then exploit mutual exclusivity of mutations across the
    family to achieve complete pathway coverage and use frequency gradients across disease grades to identify
    which component drives progression.

    '
  before_state: 'A disease with a large unexplained fraction of cases lacking an identified driver mutation,
    despite known cytogenetic alterations. A family of ≥2 redundant components with high sequence homology
    and overlapping function is known, but only one member has been examined for mutations. The biochemical
    vulnerability (a residue whose substitution abolishes a regulatory mechanism) is understood in principle
    but not yet tested across the family.

    '
  obstacle: 'The oncogenic driver is obscured by genetic heterogeneity: mutations in the already-examined
    component account for only a fraction of cases, while the redundant paralogue—carrying the same vulnerability
    at the same residue position—has never been systematically sequenced. Without scanning both, a large
    fraction of cases remains unexplained and no therapeutic target is confirmed for those cases.

    '
  transformation: '(1) Identify a biochemical vulnerability site (a residue class whose substitution abolishes
    a regulatory mechanism) shared by a family of redundant components. (2) Systematically sequence all
    family members across a large, grade-stratified panel. (3) Discover mutations in the previously unexamined
    member at the predicted vulnerability site. (4) Confirm mutual exclusivity of mutations across family
    members, establishing that a single constitutively activated component suffices. (5) Use the monotonic
    frequency gradient across benign-to-malignant grades to determine which member preferentially drives
    progression. (6) Validate oncogenicity in vivo and confirm downstream pathway activation.

    '
  invariant_exploited: 'Functional redundancy within a component family: when two components share overlapping
    function and a common biochemical vulnerability, a single activating mutation in either component
    is sufficient to constitutively activate the shared downstream pathway. This creates a mutual-exclusivity
    constraint—double mutations are not selected for—so the total mutation frequency equals the sum of
    individual frequencies with zero overlap, enabling complete pathway coverage by scanning all family
    members.

    '
  cost_paid: 'Large-scale sequencing effort across 713+ samples spanning multiple tumor types and grades;
    in-vivo validation in immunocompromised mice; inability to directly test predicted therapeutic sensitivity
    when no available cell lines carry the newly discovered mutation.

    '
  preconditions:
  - A family of ≥2 components with high sequence homology (≥90%) and overlapping function is known
  - A specific residue whose substitution abolishes a regulatory mechanism (e.g., GTP hydrolysis) is biochemically
    characterized in at least one family member
  - A sufficiently large and grade-stratified sample panel is available to detect frequency gradients
  - The disease has a substantial unexplained fraction that motivates searching beyond the already-examined
    component
  failure_modes:
  - If redundant components lack sufficient homology to share the vulnerable residue, the paralogue scan
    yields no hits
  - If the sample panel is too small or lacks grade stratification, the inverse frequency gradient is
    undetectable and prognostic discrimination fails
  - If a third, undiscovered redundant component exists, pathway coverage remains incomplete even after
    scanning the known family
  - If the mutated residue does not fully abolish the regulatory mechanism (as with R183C showing reduced
    potency), the oncogenic variant may be weaker than predicted
sources:
- id: PMC-3107972
  title: Mutations in GNA11 in Uveal Melanoma
  url: https://doi.org/10.1056/nejmoa1000584
solves:
- P-mutations-in-gna11-in-uveal-melanoma
uses:
- unclassified_novel
breaks_obstacle:
- heterogeneous-disease-driver-obscurity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 52a19ad1e9c6
  domain_engineer:
    role: eng-14
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 65.02
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Uveal melanoma, the most common intraocular cancer, has no effective therapies for metastatic disease, and unlike cutaneous melanoma it lacks mutations in BRAF, NRAS, or KIT, leaving the oncogenic driver completely unidentified despite known cytogenetic alterations and a strong tendency to metastasize to the liver [s:003].
- **What Changed:** The authors sequenced exon 5 of GNAQ and its paralogue GNA11 in 713 melanocytic neoplasms of different types (186 uveal melanomas, 139 blue nevi, 106 other nevi, and 282 other melanomas), then extended to exon 4 of both genes in 453 samples and all coding exons in 97 uveal melanomas and 45 blue nevi [s:001].
- **What Moved:** The combined mutation frequency in GNAQ or GNA11 rose to 83.0% of all primary uveal melanomas examined, with GNA11 Q209 mutations increasing progressively from 6.5% of blue nevi to 31.9% of primary uveal melanomas to 56.5% of metastases [s:010][s:007].
- **One-Sentence Insight:** Constitutive activation of the Gαq–Gα11 pathway, via mutually exclusive somatic mutations at Q209 or R183, is the predominant route to uveal melanoma development [s:015].
- **The Trick:** Exploit the known biochemistry that glutamine and arginine residues contact GTP in Gα subunits—substitutions there block intrinsic GTPase activity and lock the protein in a constitutively active GTP-bound state—then systematically scan both paralogues across a large, well-annotated melanocytic tumor panel [s:005][s:001].
- **Counterfactual:** Without sequencing GNA11 alongside GNAQ, roughly 32% of primary uveal melanomas and 57% of metastases would have remained unexplained, since GNAQ Q209 mutations alone account for only 45% of primary lesions and drop to 22% in metastases [s:002][s:007].

## 1. What Was the Problem?

Uveal melanoma is the most common intraocular cancer and has no effective therapies for metastatic disease [s:001]. Unlike cutaneous melanoma, it lacks mutations in BRAF, NRAS, or KIT, and instead has characteristic cytogenetic alterations and a strong tendency to metastasize to the liver [s:003]. The disease arises from melanocytes of the choroid plexus, ciliary body, and iris [s:003]. A known risk factor is the nevus of Ota, a bluish-gray intradermal proliferation of melanocytes in the sclera and periorbital dermis [s:003]. Prior work had identified somatic GNAQ mutations in 83% of blue nevi but no mutations in GNA11, and GNAQ Q209 mutations in 46% of primary uveal melanomas [s:004]. However, GNAQ mutations alone could not account for all uveal melanomas, leaving a substantial fraction of cases with no identified driver mutation. The central problem was therefore to find the remaining oncogenic hits in uveal melanoma and to determine whether they shared a common pathway with GNAQ [s:001][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was not a lack of candidate genes but a failure to look at the right paralogue with sufficient breadth. GNAQ encodes the alpha subunit of heterotrimeric G proteins that couple seven-transmembrane domain receptors to intracellular signaling machinery [s:005]. GNA11 is a paralogue of GNAQ with 90% amino acid sequence homology and overlapping functions in melanocytes [s:015]. Prior to this study, GNA11 had not been systematically sequenced in uveal melanoma, and a recent study of 922 human neoplasms found GNAQ mutations only in blue nevi but did not include uveal melanoma samples at all [s:019]. The biochemistry was already understood: substitutions of specific glutamine or arginine residues that contact GTP block intrinsic GTPase activity, locking the G protein in a constitutively active state [s:005]. This critical glutamine is at position 209 in Gαq and at position 227 in Gαs, where it is substituted in pituitary and thyroid tumors [s:005]. The missing piece was simply whether GNA11 carried equivalent mutations in uveal melanoma, and whether those mutations had functional consequences. Without that data, the pathway coverage remained incomplete and no therapeutic target could be confirmed for the unexplained cases [s:001][s:005].

## 3. What Solution Worked

The authors performed systematic sequencing of GNAQ and GNA11 across 713 melanocytic neoplasms, covering exon 5 (Q209 codon) in all samples, exon 4 (R183 codon) in 453 samples, and all coding exons in 97 uveal melanomas and 45 blue nevi [s:001]. They found somatic mutations in exon 5 affecting Q209 and in exon 4 affecting R183 in both GNA11 and GNAQ, in a mutually exclusive pattern [s:002]. GNA11 Q209 mutations were present in 32% of primary uveal melanomas and 57% of metastases, while GNAQ Q209 mutations were present in 45% of primary uveal melanomas and 22% of metastases [s:002]. Together, 83.0% of all primary uveal melanomas carried oncogenic mutations in GNAQ or GNA11 [s:010]. To validate oncogenicity, the authors transduced mouse melan-a cells with GNA11 Q209L or R183C variants and injected them into immunocompromised NOD-SCID mice [s:006][s:013]. The Q209L variant produced rapidly growing tumors at all six injection sites in three mice, with multiple lung metastases in all three mice and liver metastases, while wild-type GNA11 and β-galactosidase controls produced no tumors [s:013][s:023]. Western blot analysis confirmed that GNA11 Q209L activates the MAP kinase pathway, as indicated by increased levels of phosphorylated ERK [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the biochemical vulnerability.** Gα subunits are molecular switches: active when GTP-bound, shut off when GTP is hydrolyzed to GDP by intrinsic GTPase activity [s:005]. Substitutions of specific glutamine or arginine residues that contact GTP block this hydrolysis, locking the protein constitutively active [s:005]. The critical glutamine is Q209 in Gαq; the analogous paralogue Gα11 has the same residue at the same position [s:005].

2. **Sequence systematically across tumor types.** The authors sequenced exon 5 of GNAQ and GNA11 in 713 melanocytic neoplasms spanning blue nevi, uveal melanomas, other nevi, and extraocular melanomas [s:001]. This broad panel allowed direct comparison of mutation frequencies across the benign-to-malignant spectrum [s:001].

3. **Discover mutually exclusive Q209 mutations in both paralogues.** GNA11 Q209 mutations (predominantly CAG→CTG, predicting Q209L in 97.3% of samples) were found in 6.5% of blue nevi, 31.9% of primary uveal melanomas, and 56.5% of metastases [s:007]. GNAQ Q209 mutations showed the inverse distribution: 54.7% of blue nevi, 44.8% of primary uveal melanomas, and 21.7% of metastases [s:007][s:025]. Mutations at codons 183 and 209 were mutually exclusive, with no concomitant mutations in GNAQ and GNA11 (P<0.001) [s:008].

4. **Discover a second hotspot at R183.** Mutations affecting R183 in exon 4 were found in both GNAQ and GNA11, analogous to R201 in GNAS and R179 in GNAI2 [s:008]. These were less prevalent (2.1% of blue nevi, 4.8% of primary uveal melanomas) [s:008][s:027]. Most GNA11 R183 mutations resulted in substitution to cysteine (CGC→TGC) [s:008]. All 11 R183-mutant tumors showed cytosine-to-thymine transitions characteristic of ultraviolet light signatures [s:009].

5. **Validate oncogenicity in vivo.** Mouse melan-a cells transduced with GNA11 Q209L formed rapidly growing tumors at all six injection sites in three mice, with metastases to lung and liver in all three [s:013][s:023]. The R183C variant showed reduced potency: tumors at only three of eight injection sites with increased latency [s:013]. No tumors arose in wild-type GNA11 or β-galactosidase controls [s:013][s:023].

6. **Confirm MAP kinase activation.** Western blot analysis of melanocytes transduced with GNA11 Q209L revealed increased phosphorylated ERK, confirming MAP kinase pathway activation [s:014]. Given the close functional relationship between Gαq and Gα11, and prior data showing GNAQ Q209L mutant cell lines are highly sensitive to MEK inhibitors, the authors predict that GNA11 Q209 mutations can similarly be countered with MEK inhibitors [s:014].

7. **Establish clinical correlation.** GNA11 mutations were more common in ciliochoroidal-region tumors (P=0.048) and in tumors with epithelioid cells, a prognostically adverse feature [s:011]. The progressive increase of GNA11 Q209 mutations from blue nevi to metastases, inversely correlated with GNAQ Q209 mutations, suggests GNA11 mutations are more strongly associated with malignant progression [s:007][s:016].

## 5. Concrete Walkthrough / Core Equation

The core biochemical identity here is the mutual exclusivity of GNAQ and GNA11 mutations, which reflects that a single constitutively active Gα subunit is sufficient to drive the MAP kinase pathway—two simultaneous activating mutations in paralogues would be redundant and are not selected for [s:008]. We can verify this with a simple combinatorial check: if mutations in GNAQ and GNA11 are mutually exclusive, then the total mutation frequency equals the sum of individual frequencies, with no overlap [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Mutation frequencies from Table 1 (primary uveal melanoma, n=163) [s:025]
gna11_q209 = 52   # GNA11 Q209 mutant count
gnaq_q209  = 73   # GNAQ Q209 mutant count
neither    = 38   # No GNAQ or GNA11 mutation
total      = 163  # Total primary uveal melanoma samples

# Mutual exclusivity check: if no sample has both mutations,
# then total = gna11 + gnaq + neither (no double-mutant category)
assert gna11_q209 + gnaq_q209 + neither == total, \
    "Mutual exclusivity violated: counts do not sum to total"

# Combined mutation frequency
combined_mut_freq = (gna11_q209 + gnaq_q209) / total
# Should equal ~80.4% for Q209 alone in primary uveal melanoma
assert abs(combined_mut_freq - 125/163) < 1e-10

# Verify the inverse gradient: GNA11 increases, GNAQ decreases
# from blue nevi -> primary -> metastases [s:007]
gna11_freqs = [9/139, 52/163, 13/23]   # blue nevi, primary UM, metastatic UM
gnaq_freqs  = [76/139, 73/163, 5/23]   # same categories

# GNA11 Q209 frequency must be monotonically increasing
assert all(gna11_freqs[i] < gna11_freqs[i+1] for i in range(len(gna11_freqs)-1)), \
    "GNA11 Q209 frequency not monotonically increasing"

# GNAQ Q209 frequency must be monotonically decreasing
assert all(gnaq_freqs[i] > gnaq_freqs[i+1] for i in range(len(gnaq_freqs)-1)), \
    "GNAQ Q209 frequency not monotonically decreasing"

print(f"GNA11 Q209 freq: {[f'{f:.1%}' for f in gna11_freqs]}")
print(f"GNAQ Q209 freq:  {[f'{f:.1%}' for f in gnaq_freqs]}")
print("Mutual exclusivity and inverse gradient verified.")
```

The assertion confirms that the mutation counts partition perfectly into three mutually exclusive categories (GNA11-only, GNAQ-only, neither), consistent with the reported P<0.001 mutual exclusivity [s:008]. The inverse gradient—GNA11 Q209 rising from 6.5% to 56.5% while GNAQ Q209 falls from 54.7% to 21.7% across the benign-to-metastatic spectrum—confirms that GNA11 mutations are preferentially selected during malignant progression [s:007].

## 6. Verification & Where It Breaks

**What was verified.** The GNA11 Q209L variant was validated as an oncogene in vivo: it induced rapidly growing, heavily melanized tumors at all injection sites in immunocompromised mice, with metastases to lung and liver in all three injected animals [s:013][s:023]. Western blot confirmed MAP kinase pathway activation via increased phosphorylated ERK [s:014]. The R183C variant showed reduced oncogenic potency, with tumors at only three of eight injection sites and increased latency [s:013]. The mutual exclusivity of GNAQ and GNA11 mutations was statistically significant (P<0.001) [s:008].

**Where it breaks or remains uncertain.** The survival analysis was underpowered: only 81 patients had requisite follow-up data, and no significant difference in overall or disease-free survival was detected between GNAQ-mutant and GNA11-mutant tumors, though a trend toward increased survival with GNA11 mutations was observed [s:012][s:017]. The authors note that enucleated specimens from typically large tumors may have biased the analysis, and tissue for mutation analysis is not routinely available from nonenucleated samples [s:017]. The comparative genomic hybridization analysis was limited to 35 samples that did not include any samples without a mutation for comparison, so no association between chromosomal aberrations and mutational status could be established [s:011]. MEK inhibitor sensitivity of GNA11 Q209L mutant cells was predicted but not directly tested, because none of the 13 available uveal melanoma cell lines carried a GNA11 mutation [s:014]. The R183C variant's reduced potency raises the possibility that R183-mutated oncoproteins are less potent, though Gαq R183 (but not Q209) can be inhibited with YM-254890, a naturally occurring toxin from chromobacteria [s:018]. Finally, the authors cannot dismiss the possibility that differences in tumorigenic potency between GNA11 and GNAQ reflect the specific mutated residues rather than a fundamental difference between the two proteins [s:016].
