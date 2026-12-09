---
schema_version: '2.1'
id: ARXIV-1006.3799
kind: solved_problem
title: Single-atom-resolved fluorescence imaging of an atomic Mott insulator
year: 2010
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6ad65c148d1aabbc46050addfb9e9569f7372ea1bb7c3cf822d6b118da9fcb7f
one_sentence_insight: Freezing a quantum gas in the zero-tunneling limit and applying
  calibrated PSF deconvolution to fluorescence images resolves individual atoms on
  individual lattice sites.
the_trick: The experiment ramped optical lattice depths to suppress quantum tunneling,
  effectively freezing each atom in place so that fluorescence photons could be collected
  from stationary targets over 900 ms. A measured point-spread function—obtained by
  averaging 68 isolated single-atom signals—was then used in a deconvolution algorithm
  that tested candidate occupation configurations against the raw blurred image, recovering
  discrete site-by-site atom numbers with ~99.5% fidelity.
counterfactual: Without single-site reconstruction, the experiment could still produce
  bulk density profiles, but it could not identify individual defects, measure local
  number squeezing, or extract in-situ temperature and entropy from a single image.
enabling_conditions:
- Zero-tunneling limit achieved by ramping horizontal lattice depths to V_x,y = 23(2)
  E_r within 75 ms, freezing atoms in place
- High-numerical-aperture objective (NA = 0.68) collecting ~5000 photons per atom
  during 900 ms molasses illumination
- Empirically measured PSF from 68 isolated single-atom signals, enabling calibrated
  deconvolution rather than naive thresholding
- Pancake-shaped 2D geometry isolating a single lattice plane, reducing overlap from
  adjacent layers
problem_structure:
  objects: A 2D array of lattice sites, each holding an integer occupation number
    n ∈ {0, 1, 2, …}, embedded in a blurred fluorescence image produced by convolution
    with a known point-spread function.
  unknown: The discrete occupation number at each lattice site, and derived local
    thermodynamic quantities (temperature T, chemical potential μ, number variance)
    from the reconstructed distribution.
  constraints: Each atom's fluorescence is spread over neighboring sites by a PSF
    with FWHM ≈ 700 nm while the lattice period is only 532 nm, so sites are optically
    unresolvable without deconvolution. Site-to-site fluorescence varies by ±20%,
    and camera noise includes Poissonian and super-Poissonian contributions from EMCCD
    amplification.
  objective: Minimize the difference between the raw fluorescence image and the PSF-convolved
    reconstruction from candidate occupation configurations, then fit the resulting
    density and variance profiles to a zero-tunneling grand-canonical model to extract
    T, μ, and interaction strength U.
  regime: Strongly interacting 2D bosonic Mott insulator in the zero-tunneling limit,
    with on-site interaction U dominant over tunneling J, at temperatures on the order
    of T ~ 0.07–0.09 U/k_B.
  invariants: Total atom number is conserved during the fast lattice ramp (within
    ~1% loss over 900 ms detection). The PSF is spatially stable and independently
    measurable. In Mott domains, the integer filling is spatially constant and number
    fluctuations vanish, providing a self-consistency check on the reconstruction.
failed_attempts:
- approach: Prior high-resolution and single-atom-sensitive detection techniques applied
    to ultracold atoms on optical lattices
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing techniques could detect individual atoms on a lattice but
    had not been applied to strongly correlated quantum many-body systems, so they
    could not resolve the local occupation-number distribution needed to identify
    Mott domains, measure number squeezing, or extract thermodynamic quantities from
    a single in-situ image.
  span: s:006
- approach: Simple thresholding of raw fluorescence brightness to assign occupation
    numbers per site
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The point-spread function (FWHM ≈ 700 nm) was wider than the lattice
    spacing (532 nm), so each atom's signal bled into neighboring sites; combined
    with ±20% site-to-site fluorescence fluctuations and inhomogeneous molasses intensity,
    raw brightness at any single pixel could not uniquely determine whether a site
    was occupied, making thresholding ambiguous.
  span: s:022
operator_interface:
  requires:
  - A known or measurable point-spread function (or equivalent blur kernel) for the
    observation channel
  - A discrete lattice or grid geometry with known spacing and orientation
  - A generative model for the expected signal at each site (e.g., known local occupation
    distribution)
  - Signal-to-noise ratio sufficient to distinguish single-site contributions from
    blur tails
  produces:
  - Per-site discrete occupation numbers with quantified reconstruction fidelity
  - Local density and variance profiles extractable from a single snapshot
  - Thermodynamic parameters (temperature, chemical potential) fitted from spatial
    profiles
  conflicts_with:
  - When coherent inter-site tunneling or correlations invalidate the local independent-site
    model
  - When signal loss during observation exceeds the noise floor, corrupting the generative
    model
  - When the blur kernel is spatially varying beyond the calibrated average PSF
operator_card:
  operator_class: sparse_or_low_rank_projection
  abstract_form: 'Recover discrete per-site occupation numbers from a blurred, noisy
    continuous image by fitting a sparse combinatorial model (each site occupied or
    empty) convolved with a measured blur kernel, exploiting the sparsity of the underlying
    discrete state in the continuous observation.

    '
  before_state: 'A continuous, blurred, noisy 2D intensity image in which each lattice
    site''s contribution is spread over multiple neighboring sites by a known point-spread
    function, and site-to-site signal amplitudes fluctuate stochastically.

    '
  obstacle: 'The optical resolution (FWHM ≈ 700 nm) exceeds the lattice spacing (532
    nm), so individual site contributions overlap in the raw image; simple thresholding
    fails because inhomogeneous illumination and fluorescence fluctuations of ±20%
    create false positives/negatives, and no direct inversion of the blur is stable
    under noise.

    '
  transformation: 'For each candidate lattice site and its nearest neighbors, enumerate
    all discrete occupation configurations (occupied/empty), convolve each with the
    measured PSF, and select the configuration minimizing the residual between the
    convolved model and the raw image — a local sparse deconvolution that projects
    the continuous observation onto a discrete low-cardinality basis.

    '
  invariant_exploited: 'The underlying state is sparse in the site-occupation basis
    (each site holds 0 or a small integer number of particles), and the PSF is spatially
    stationary and independently measurable from isolated single-site signals, so
    the convolution model is exact up to noise.

    '
  cost_paid: 'Computational cost of enumerating neighbor configurations per site (exponential
    in neighborhood size, truncated to nearest neighbors); ±20% site-to-site fluorescence
    fluctuation tolerance; ~1% atom loss during the 900 ms detection window; reconstruction
    fidelity capped at ~99.5% rather than exact.

    '
  preconditions:
  - The system is frozen in a regime where inter-site tunneling is negligible, so
    each site's occupation is time-invariant during observation
  - The PSF is spatially stationary and can be measured independently from isolated
    single-site signals
  - The lattice geometry (spacing, orientation) is known or calibratable from a reference
    measurement
  - Atom loss during the observation window is small relative to the total signal
  failure_modes:
  - When inter-site tunneling is non-negligible, coherent particle-hole fluctuations
    invalidate the independent-site occupation model
  - When atom loss during detection becomes significant, the generative model underestimates
    true occupations
  - When the PSF varies spatially beyond the calibrated average, local deconvolution
    residuals increase and fidelity degrades
  - When the neighborhood truncation is too small, long-range PSF tails are unmodeled
    and reconstruction is biased
sources:
- id: ARXIV-1006.3799
  title: Single-atom-resolved fluorescence imaging of an atomic Mott insulator
  url: https://doi.org/10.1038/nature09378
solves:
- P-single-atom-resolved-fluorescence-imaging-of-an-atomic-m
uses:
- frozen-zero-tunneling-quench
- calibrated-psf-measurement
- local-neighbor-model-deconvolution
- azimuthal-profile-fitting
breaks_obstacle:
- sub-resolution-blur-hides-discrete-site-occupations
- inhomogeneous-signal-fluctuation-corrupts-thresholding
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6e0e20ee5c12
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 63.66
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Fluorescence imaging of a strongly interacting bosonic Mott insulator in an optical lattice can resolve individual atoms on individual lattice sites, allowing direct reconstruction of the atom distribution and identification of excitations with high fidelity [s:002].
- **The Trick:** The key trick was to freeze the quantum gas in the zero-tunneling limit, collect fluorescence photons from individual atoms, and apply a calibrated point-spread-function deconvolution algorithm to recover single-site occupation numbers from a single image [s:010][s:022].
- **Counterfactual:** Without single-site reconstruction, the experiment could still show bulk density profiles, but it could not identify individual defects, measure local number squeezing, or extract in-situ temperature and entropy from one image [s:006][s:013][s:014].

## 1. What Was the Problem?
The problem was to detect strongly correlated quantum particles in situ with single-atom and single-site resolution, so that each underlying quantum particle in a many-body system could be recorded directly [s:002]. Ultracold atoms in optical lattices simulate strongly correlated quantum many-body systems, including the quantum phase transition from a superfluid to a Mott insulator and fermionized Tonks-Girardeau behavior for bosonic particles [s:005]. For such systems, it is crucial to image correlated many-body states locally, for example to probe how a Poissonian atom-number distribution evolves into highly number-squeezed Fock states on a lattice [s:005]. The concrete experimental target was a 2D bosonic Mott insulator of up to a few thousand ${}^{87}\mathrm{Rb}$ atoms prepared in one pancake-shaped antinode of a vertical optical standing wave [s:007]. The imaging system had numerical aperture $\mbox{NA}=0.68$ and optical resolution with FWHM $\approx 700$ nm at wavelength $780$ nm, while the lattice period was $532$ nm [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior progress had produced high-resolution and single-atom sensitive detection of atoms on a lattice, but those techniques had not yet been applied to strongly correlated quantum systems in the work presented here [s:006]. The bottleneck was not merely optical resolution, because the relevant task was to infer discrete occupation numbers from blurred fluorescence images while distinguishing atoms, holes, and thermal excitations in a correlated state [s:010][s:013]. A Mott insulator requires local information: incompressible Mott domains appear as connected regions of constant integer density and vanishing on-site number fluctuations, which cannot be established from a coarse global density alone [s:013]. The imaging problem was also complicated by experimental imperfections such as inhomogeneous molasses intensity, site-to-site fluorescence fluctuations, and a point spread function that spreads each atom over neighboring lattice sites [s:022]. The authors therefore needed a reconstruction algorithm that used a measured PSF and local neighbor models rather than simple thresholding of raw brightness [s:022].

## 3. What Solution Worked
The working solution combined deep-lattice preparation, fluorescence detection, and calibrated image deconvolution [s:003][s:007][s:022]. The experiment prepared a 2D Bose-Einstein condensate in a single lattice plane, then loaded additional lattice beams along the $x$- and $y$-directions to enter the strongly correlated Mott-insulating regime [s:003][s:007]. For Mott-insulator images, the lattices along $x$ and $y$ were increased in $s$-shaped ramps within $75$ ms to values of $V_{x,y}=23(2)\,E_r$, while BEC distributions were frozen by ramping the lattices within $0.1$ ms [s:010]. Detection used an optical molasses red-detuned by $45$ MHz from the free-space resonance, with total scattering rate $\sim 60$ kHz and total detection efficiency $\sim 9~\%$ [s:020]. The authors collected about $5000$ photons/atom during a $900$ ms illumination time, then reconstructed the atom-number distribution by comparing the raw image with a convolution of candidate occupations and the measured PSF [s:020][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Prepare a single 2D system by loading atoms into a single beam optical dipole trap, transporting the focus in front of the imaging system, compressing the cloud, evaporatively cooling for $500$ ms, and transferring atoms into the $z$-lattice [s:019].  
2. Use a vertical lattice depth of $V_z=26(2)\,E_r$ and additional $x$- and $y$-lattice beams at wavelength $\lambda=1064$ nm, giving a lattice period of $532$ nm [s:007].  
3. Increase the horizontal lattice depths to $V_{x,y}=23(2)\,E_r$ in $s$-shaped ramps within $75$ ms for Mott-insulator measurements, suppressing tunneling in the zero-tunneling limit [s:010].  
4. Illuminate atoms with an optical molasses and collect fluorescence through a custom microscope objective with $\mbox{NA}=0.68$ and FWHM $\approx 700$ nm at $780$ nm [s:007].  
5. Determine the lattice angle and spacing from a dilute thermal cloud by fitting equidistant Gaussians to histograms of distances between isolated atoms, yielding $\theta=45.85(1)^{\circ}$ for one axis and $-45.55(1)^{\circ}$ for the other [s:028].  
6. Measure the PSF by averaging $68$ isolated single-atom signals and fitting a double Gaussian with $\sigma_1=2.06(5)$ pixels, $\sigma_2=9.6(1.2)$ pixels, $a=0.075(2)$, and $C=1050(7)$ [s:030].  
7. Reconstruct occupations by testing model configurations for each lattice site and nearest neighbors, minimizing the difference between the original image and the PSF-convolved reconstruction [s:022].  
8. Validate the reconstruction on simulated images with known atom distributions, Poissonian and super-Poissonian camera noise, and $\pm 20~\%$ fluorescence fluctuations, obtaining fidelity $\sim 99.5~\%$ [s:023].  
9. Extract radial density and variance profiles by azimuthal averaging, correcting for $10~\%$ ellipticity, and fitting zero-tunneling density and variance expressions with $T$, $\mu$, and $r_0^2=2U/(m\omega_x\omega_y)$ as free parameters [s:012][s:025].  
10. Interpret constant integer-density plateaus with vanishing fluctuations as incompressible Mott domains, while high-entropy rings separating plateaus remain directly visible even when their width is of order one lattice site [s:013][s:002].

## 5. Concrete Walkthrough / Core Equation
In the zero-tunneling regime, the paper gives the local grand-canonical occupation distribution as $P_r(n)=e^{\beta[\mu_{\mathrm{loc}}(r)n-E_n]}/Z(r)$, with $Z(r)=\sum_n e^{\beta[\mu_{\mathrm{loc}}(r)n-E_n]}$ and $E_n=Un(n-1)/2$ [s:024]. A tiny deterministic example uses $U=1$, $\beta=2$, and $\mu_{\mathrm{loc}}=1.25$ for occupations $n=0,1,2,3$ [d:toy_check]. The unnormalized weights are $w_n=e^{\beta(\mu_{\mathrm{loc}}n-Un(n-1)/2)}$, and the normalized probabilities are $P_n=w_n/\sum_n w_n$ [d:toy_check]. The same code checks that the partition function equals the sum of the exponentials and that the probabilities sum to one within numerical tolerance [d:toy_check]. This verifies the algebraic identity behind the local occupation model used to fit density and variance profiles in the zero-tunneling regime [s:024][s:026].
```python
# [d:toy_check]
import numpy as np

U = 1.0
beta = 2.0
mu_loc = 1.25
n = np.array([0, 1, 2, 3], dtype=float)

E_n = U * n * (n - 1) / 2
w = np.exp(beta * (mu_loc * n - E_n))
Z = np.sum(w)
P = w / Z

assert np.isclose(Z, np.sum(np.exp(beta * (mu_loc * n - E_n))))
assert np.isclose(np.sum(P), 1.0)
assert np.all(P >= 0)
```

## 6. Verification & Where It Breaks
The reconstruction was verified by comparing raw fluorescence images with reconstructed distributions convolved with the measured PSF, and by testing the algorithm on simulated images with known atom distributions [s:010][s:022][s:023]. The simulated validation included Poissonian and super-Poissonian noise contributions from light hitting the EMCCD camera, including amplification, plus site-to-site fluorescence fluctuations of $\pm 20~\%$, yielding reconstruction fidelity $\sim 99.5~\%$ [s:023]. The physical analysis was verified by fitting radial density and variance profiles with zero-tunneling model functions, extracting temperatures such as $T=0.090(5)U/k_B$ and $T=0.074(5)U/k_B$ for two MI datasets [s:012]. The method breaks down when tunneling is no longer negligible, because coherent particle-hole fluctuations are then expected and defects are no longer only induced by thermal fluctuations [s:013]. It also degrades when atom losses during detection become significant; the experiment measured about $1~\%$ atom loss during the $900$ ms detection period, corresponding to a trap lifetime of $\sim 75$ s [s:023].
