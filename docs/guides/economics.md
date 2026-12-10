# People & Markets — Research Story Guide (227 Studies)

[Open Interactive Visual Feed](https://cloverframework.com/atlas/) • [All 12 Streams](./README.md)

<a id="open-world-net-07"></a>
## Heavy-Tailed Networks: Top-15% Tail View vs. Minimum-Distance Tail View Across 5 Graphs
**Plain Summary:** Do Most Networks Share One Shape? It Depends Where You Start Counting

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=OPEN-WORLD-NET-07)
- **Original Paper / Trial:** [Network Tail Study (NET-05)](https://github.com/santhoshsathish94/clover-science-atlas/blob/main/problems/open_world/OPEN-WORLD-NET-05-SCALEFREE-DEBATE.md)

- **What Gets Assumed:** Many studies have claimed that most networks, from protein webs to the internet, share one special shape where a few hubs collect most links.
- **What Research Actually Proved:** Across 5 real networks, none clearly fit the classic shape, and switching between two reasonable counting rules flipped the verdict on 2 of them. This agrees with a 2019 study of about 1,000 networks.
- **Real Dangers & Where It Breaks:** Designs or predictions built on an assumed network shape, for example about robustness or spreading, can mislead if the shape is not really there. Even simulated networks of 100,000 points were hard to classify cleanly.
- **The Real-World Takeaway:** Describe network shapes carefully and state the counting rule openly.

---

<a id="arxiv-07061062"></a>
## Power-Law Distributions in Empirical Data
**Plain Summary:** Maximum-likelihood estimation with goodness-of-fit tests reliably identifies power-law distributions

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-0706.1062)
- **Original Paper / Trial:** [Primary Paper (arXiv:0706.1062)](https://arxiv.org/abs/0706.1062)

- **Earlier Approaches & Context:** Least-squares fits to log-transformed histograms produce significantly biased estimates of the power-law exponent under relatively common conditions. Their error estimates give no warning of the bias, leaving experimenters with no indication that their results are substantially incorrect.
- **What This Study Found:** In this study, the authors report that power-law distributions can be reliably identified and parameterized by combining maximum-likelihood estimation with Kolmogorov-smirnov goodness-of-fit tests. This approach replaces biased log-log regression and provides proper statistical validation of whether power-law behavior holds.
- **Tested Setting & Boundaries:** The method operates in a finite-sample regime requiring at least 50 observations in the tail for reliable estimation. Asymptotic guarantees for maximum-likelihood consistency apply as sample size grows, and discrete data require a lower bound of at least 6 for continuous approximation accuracy.
- **Reading Within Scope:** These findings apply to any domain where empirical data are hypothesized to follow a power-law distribution, including natural and social science contexts. The methodology is relevant whenever researchers need to rigorously test whether observed heavy-tailed patterns genuinely follow power-law scaling.

---

<a id="arxiv-07090281"></a>
## Detrended Cross-Correlation Analysis: A New Method for Analyzing Two Nonstationary Time Series
**Plain Summary:** New method detects genuine power-law cross-correlations between non-stationary time series

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-0709.0281)
- **Original Paper / Trial:** [Primary Paper (arXiv:0709.0281)](https://arxiv.org/abs/0709.0281)

- **Earlier Approaches & Context:** Detrended fluctuation analysis was designed for a single time series and reduces to detrended variance when comparing a series to itself. No analogous method existed for quantifying cross-correlations between two distinct non-stationary series. The standard cross-correlation function critically assumes stationarity, which fails for long-range auto-correlated data.
- **What This Study Found:** In this study, the authors report that two non-stationary, long-range auto-correlated time series can be tested for genuine power-law cross-correlations by computing a detrended covariance across overlapping windows that scales as a clean power law. This method isolates true cross-correlation structure from spurious trends.
- **Tested Setting & Boundaries:** The method applies to finite-length, non-stationary time series with potential power-law auto-correlations and cross-correlations. Scaling analysis is performed over a range of window sizes where power-law behavior is expected, requiring careful selection of the scaling regime.
- **Reading Within Scope:** These findings apply to the analysis of pairs of non-stationary time series in contexts where long-range correlations may exist between distinct signals. The method is relevant for identifying whether apparent co-movement between two trending series reflects genuine power-law cross-correlation structure.

---

<a id="arxiv-10042931"></a>
## The online laboratory: conducting experiments in a real labor market
**Plain Summary:** Online labor markets can host valid randomized economic experiments at scale

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-1004.2931)
- **Original Paper / Trial:** [Primary Paper (arXiv:1004.2931)](https://arxiv.org/abs/1004.2931)

- **Earlier Approaches & Context:** Purpose-built online experiment platforms faced a chicken-and-egg problem where few subjects would register without many experiments, and few experimenters would post without many subjects. University student-pool laboratory experiments using computer-mediated tools were limited in the generalizability of their subject populations.
- **What This Study Found:** In this study, the authors report that embedding randomized experiments inside an existing online labor market leverages built-in trust, payment, and anti-collusion infrastructure. This approach produces valid causal evidence at scale with large samples of anonymous, independent subjects.
- **Tested Setting & Boundaries:** The tested setting involves hundreds of anonymous, independent subjects recruited from a general-population online workforce. Each subject participates in at most one experiment session with no repeated interaction, operating within a large-sample regime.
- **Reading Within Scope:** These findings apply to experimental economics conducted through existing online labor market platforms. The approach is suited to settings where a general-population workforce is available and each subject participates in at most one session.

---

<a id="arxiv-12022002"></a>
## Selecting and estimating regular vine copulae and application to financial returns
**Plain Summary:** Efficient matrix encoding enables automatic selection of regular vine copula structures

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-1202.2002)
- **Original Paper / Trial:** [Primary Paper (arXiv:1202.2002)](https://arxiv.org/abs/1202.2002)

- **Earlier Approaches & Context:** Full maximum likelihood estimation had only been implemented for problems in at most 10 dimensions and only for the restricted C-vine and D-vine subclasses. No algorithm was capable of jointly searching over arbitrary regular vine tree structures and selecting pair-copula families automatically.
- **What This Study Found:** In this study, the authors report that encoding an entire regular vine tree sequence into a single lower-triangular matrix lets a simple double loop recursively evaluate the full joint copula density without ever traversing the tree structure explicitly. This enables automated structure search and selection in moderate dimensions.
- **Tested Setting & Boundaries:** The method targets a finite-dimensional multivariate setting with up to approximately 16 dimensions in the paper's application. The combinatorial explosion of vine structures grows super-exponentially in dimension, so the method is aimed at moderate dimensions where full maximum likelihood is feasible but automated structure search is essential.
- **Reading Within Scope:** These findings apply to multivariate copula modeling in moderate-dimensional financial and statistical settings. The method is suited to problems where automated vine structure selection is needed and full maximum likelihood estimation remains computationally feasible.

---

<a id="arxiv-150507907"></a>
## Linking Economic Complexity, Institutions, and Income Inequality
**Plain Summary:** Economic complexity of exports predicts income inequality more strongly than economic output alone

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-1505.07907)
- **Original Paper / Trial:** [Primary Paper (arXiv:1505.07907)](https://arxiv.org/abs/1505.07907)

- **Earlier Approaches & Context:** economic output per capita explained only R-squared of 0.36 of Gini coefficient variance in bivariate regression, significantly underperforming the Economic Complexity Index. Aggregate income alone cannot capture the sophistication gradient of a country's productive structure.
- **What This Study Found:** In this study, the authors report that countries exporting complex, sophisticated products systematically have lower income inequality than countries exporting simple goods. The Economic Complexity Index explained R-squared of 0.58 of Gini variance, substantially outperforming aggregate income measures.
- **Tested Setting & Boundaries:** The analysis uses a cross-country panel spanning 79 countries over five decades from 1963 to 2008. Sparse temporal coverage requires decade-averaging and cross-sectional institutional controls to account for institutional variation.
- **Reading Within Scope:** These findings apply to cross-country comparisons of income inequality and export sophistication. The relationship between economic complexity and inequality holds across diverse national contexts when major institutional and income controls are included.

---

<a id="arxiv-150701729"></a>
## Measuring the Frequency Dynamics of Financial Connectedness and Systemic Risk*
**Plain Summary:** Financial connectedness varies across frequency bands revealing distinct systemic risk channels

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-1507.01729)
- **Original Paper / Trial:** [Primary Paper (arXiv:1507.01729)](https://arxiv.org/abs/1507.01729)

- **Earlier Approaches & Context:** Co-integration analysis and common stochastic trend decompositions provided only preliminary notions of frequency separation. These methods could not offer a general spectral decomposition of the full variance decomposition matrix across arbitrary frequency bands.
- **What This Study Found:** In this study, the authors report that financial connectedness varies dramatically across frequency bands, and measuring it only in aggregate hides which channels transmit systemic risk. The method provides a full frequency-domain decomposition of connectedness measures.
- **Tested Setting & Boundaries:** The tested setting involves finite-sample vector autoregression estimation with moderate dimensionality. The truncation horizon acts as an approximation factor in the frequency domain, with low-frequency accuracy sensitive to the choice of horizon.
- **Reading Within Scope:** These findings apply to the measurement of systemic risk and financial connectedness in multivariate financial systems. The frequency-domain approach is suited to settings where short-term and long-term spillover channels need to be distinguished.

---

<a id="arxiv-170908090"></a>
## The inefficiency of Bitcoin revisited: A dynamic approach
**Plain Summary:** Bitcoin returns shifted from predictable patterns to near-random-walk after 2014

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-1709.08090)
- **Original Paper / Trial:** [Primary Paper (arXiv:1709.08090)](https://arxiv.org/abs/1709.08090)

- **Earlier Approaches & Context:** The rescaled range method is systematically biased toward detecting long memory and cannot discriminate between different dynamic regimes present in the data. As highlighted by prior work, this method produces spurious detection of long-range dependence, making it unreliable for identifying genuine regime changes.
- **What This Study Found:** In this study, the authors report that Bitcoin daily returns shifted from a persistent predictable regime before 2014 to a near-random-walk regime after 2014. Volatility, however, remained long-memory throughout the entire period, revealing two distinct dynamic processes in the data.
- **Tested Setting & Boundaries:** The analysis uses approximately 1435 daily financial time series observations. Sliding-window analysis with 500-point windows yields approximately 935 overlapping estimates, with exponent extraction via six-scale log-log regression.
- **Reading Within Scope:** These findings apply to the dynamic analysis of Bitcoin daily returns and volatility over the sampled period. The distinction between return predictability and volatility persistence is relevant to understanding the evolving statistical properties of the asset.

---

<a id="arxiv-180203042"></a>
## Deep hedging
**Plain Summary:** Neural network hedging replaces analytical formulas and scales to high dimensions

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-1802.03042)
- **Original Paper / Trial:** [Primary Paper (arXiv:1802.03042)](https://arxiv.org/abs/1802.03042)

- **Earlier Approaches & Context:** Solving for optimal trading under temporary price impact in a one-dimensional Black-scholes model required solving a system of three coupled non-linear partial differential equations. Closed-form solutions existed only for a Bachelier model tracking problem, making the approach analytically intractable beyond the simplest settings.
- **What This Study Found:** In this study, the authors report that replacing analytical replication with a neural network trained end-to-end under a convex risk measure yields a model-free hedging policy. This approach scales to high dimensions and beats frictionless benchmarks.
- **Tested Setting & Boundaries:** The method was tested in multi-dimensional incomplete markets with proportional or fixed transaction costs. Portfolio sizes ranged from single-asset to high-dimensional books with many hedging instruments, using a finite probability space for numerical solution.
- **Reading Within Scope:** These findings apply to multi-dimensional incomplete markets where proportional or fixed transaction costs are present. The neural network approach is relevant for hedging portfolios that include many instruments, where traditional analytical methods become infeasible.

---

<a id="arxiv-180311266"></a>
## Hyperparameter tuning and performance assessment of statistical and machine-learning algorithms using spatial data
**Plain Summary:** Spatial data requires spatially disjoint folds for tuning and performance estimation

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-1803.11266)
- **Original Paper / Trial:** [Primary Paper (arXiv:1803.11266)](https://arxiv.org/abs/1803.11266)

- **Earlier Approaches & Context:** Random partitioning places spatially proximate observations into both training and test sets, so the model exploits shared unmeasured environmental gradients rather than learning genuine predictive relationships. This inflates the area under the receiver operating characteristic curve by 24 to 39 percent.
- **What This Study Found:** In this study, the authors report that when data are spatially autocorrelated, both hyperparameter tuning and performance estimation must use spatially disjoint folds. Using spatial cross-validation for both steps avoids the inflated accuracy that random partitioning produces.
- **Tested Setting & Boundaries:** The study used a finite-sample regime with 926 observations over 7,355 square kilometers. The response variable was binary with roughly a one-to-three class ratio, and the hyperparameter spaces were low-dimensional where random search saturates quickly.
- **Reading Within Scope:** These findings apply to settings where observations are spatially autocorrelated, such as ecological or environmental modeling. The requirement for spatially disjoint folds is relevant whenever nearby observations share unmeasured gradients that could leak information between training and test sets.

---

<a id="arxiv-180607928"></a>
## Shift-Share Designs: Theory and Inference*
**Plain Summary:** Shift-share standard errors must account for sector-level clustering, not geography

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-1806.07928)
- **Original Paper / Trial:** [Primary Paper (arXiv:1806.07928)](https://arxiv.org/abs/1806.07928)

- **Earlier Approaches & Context:** Heteroskedasticity-robust standard errors assume residuals are independent across observations, but shift-share regressors induce cross-regional residual correlation through shared sectoral exposure. This made heteroskedasticity-robust standard errors 55 percent too small on average.
- **What This Study Found:** In this study, the authors report that standard errors must account for sector-level clustering of residuals weighted by shares, not geographic clustering. Finite-sample placebo validation with 30,000 simulated samples confirmed the corrected inference procedure.
- **Tested Setting & Boundaries:** The setting involved a large cross-section of regions, such as 722 Commuting Zones, with a moderate number of sectors, such as 396 manufacturing sectors. Finite-sample placebo validation used 30,000 simulated samples to verify the approach.
- **Reading Within Scope:** These findings apply to shift-share designs in regional economics where many regions share exposure to common sectors. The corrected standard errors are relevant whenever shift-share regressors are used across large cross-sections of geographic units.

---

<a id="arxiv-181008243"></a>
## Fair Cake-Cutting in Practice
**Plain Summary:** Envy-free cake-cutting procedures produce less envy in real human behavior

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-1810.08243)
- **Original Paper / Trial:** [Primary Paper (arXiv:1810.08243)](https://arxiv.org/abs/1810.08243)

- **Earlier Approaches & Context:** Theoretical literature showed envy-free procedures like Selfridge-conway guarantee envy-free allocations only under non-strategic play. Strategic misrepresentation can produce envy even as a Nash equilibrium outcome, leaving no way to predict whether real humans would actually exploit these opportunities.
- **What This Study Found:** In this study, the authors report that envy-free cake-cutting procedures like Selfridge-conway produce significantly less envy in real human behavior than proportional-only procedures. This held despite all procedures being theoretically manipulable.
- **Tested Setting & Boundaries:** The laboratory setting involved 2 to 4 agents over 7 rounds with real human subjects. Participants had either heterogeneous or uniform valuations for the cake.
- **Reading Within Scope:** These findings apply to small-group fair-division settings with a limited number of participants and rounds. The results are relevant to laboratory or practical cake-cutting scenarios where real people must divide divisible resources.

---

<a id="arxiv-191007015"></a>
## Dynamically Aggregating Diverse Information
**Plain Summary:** Optimal attention allocation for learning correlated unknowns is history-independent

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-1910.07015)
- **Original Paper / Trial:** [Primary Paper (arXiv:1910.07015)](https://arxiv.org/abs/1910.07015)

- **Earlier Approaches & Context:** Without a structural condition ensuring that variance-minimizing strategies for different end dates are compatible, strategies for different stopping times conflict with one another. This made the problem intractable because the agent would need to solve for the stopping rule and attention allocation simultaneously.
- **What This Study Found:** In this study, the authors report that the optimal attention-allocation path for learning a linear combination of correlated unknowns is history-independent and identical across all decision problems. This result holds in continuous time with Gaussian priors and linear payoffs.
- **Tested Setting & Boundaries:** The analysis operates in a continuous-time, finite-attribute regime with Gaussian priors and linear payoffs. No asymptotic or large-sample approximation is invoked, so the result holds exactly within these assumptions.
- **Reading Within Scope:** These findings apply to continuous-time dynamic learning problems with Gaussian priors and linear payoffs over a finite set of attributes. The history-independence result is relevant for decision problems where an agent must allocate attention across correlated unknowns.

---

<a id="arxiv-191206831"></a>
## Periodic attractor in the discrete time best-response dynamics of the Rock-Paper-Scissors game
**Plain Summary:** Rock-paper-scissors best-response dynamics always settle into a repeating cycle

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-1912.06831)
- **Original Paper / Trial:** [Primary Paper (arXiv:1912.06831)](https://arxiv.org/abs/1912.06831)

- **Earlier Approaches & Context:** The approach by Bednarik and Hofbauer (2017) tracked orbits across all three regions simultaneously without exploiting the cyclic symmetry. This prevented them from constructing a single-region Poincaré map with finitely many branches, and they established only that the attractor lies in an annulus-shaped region.
- **What This Study Found:** In this study, the authors report that discrete-time best-response dynamics in Rock-paper-scissors always converges to a finite periodic orbit whose period is a multiple of three. This holds for any positive payoffs and any step size.
- **Tested Setting & Boundaries:** The analysis operates in a discrete-time regime with a fixed step size parameter in the open interval from zero to one. The authors perform asymptotic analysis of the period as the step size approaches zero, examining three sub-regimes: zero-sum, favourable, and unfavourable payoff structures.
- **Reading Within Scope:** These findings apply to discrete-time best-response dynamics in the Rock-paper-scissors game and similar cyclic games. The convergence to periodic orbits holds regardless of the specific positive payoff values or step size chosen.

---

<a id="arxiv-200207147"></a>
## Fair Prediction with Endogenous Behavior
**Plain Summary:** Equalizing error rates across groups minimizes crime when agents respond to enforcement

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2002.07147)
- **Original Paper / Trial:** [Primary Paper (arXiv:2002.07147)](https://arxiv.org/abs/2002.07147)

- **Earlier Approaches & Context:** Identifying the marginal agent in each group for outcome tests based on common posterior thresholds was practically difficult due to the infra-marginality problem. Virtually all prior work assumed agent types were fixed regardless of the decision rule, ignoring how enforcement changes behavior.
- **What This Study Found:** In this study, the authors report that when agents rationally respond to enforcement rules, equalizing false positive and false negative rates across groups minimizes crime. Equalizing predictive parity across groups does not achieve the same minimization.
- **Tested Setting & Boundaries:** The analysis uses a static partial-equilibrium setting with two groups and a continuous signal space. Agents are modeled as rational but inattentive, responding to marginal enforcement incentives rather than having fixed types.
- **Reading Within Scope:** These findings apply to algorithmic decision-making contexts where individuals can adjust their behavior in response to enforcement or screening rules. The results speak to fairness criteria in settings with endogenous behavioral responses.

---

<a id="arxiv-200600581"></a>
## Shared value economics: an axiomatic approach
**Plain Summary:** Shared value formalized as a coalition-formation problem with measurable economic and social criteria

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2006.00581)
- **Original Paper / Trial:** [Primary Paper (arXiv:2006.00581)](https://arxiv.org/abs/2006.00581)

- **Earlier Approaches & Context:** Without quantitative measurement techniques, shared-value claims could not be empirically verified or compared, leaving the concept disconnected from testable economic analysis. Porter and Kramer's original broad formulation allowed policies and operating practices to refer to almost any action, making the concept difficult to pin down precisely.
- **What This Study Found:** In this study, the authors report that shared value becomes rigorous when formalized as a coalition-formation problem whose value functions encode both economic and social utility. The formalization uses multiple-criteria rational optimization to give the concept axiomatic grounding.
- **Tested Setting & Boundaries:** The analysis operates in a finite-agent coalition-formation regime with multiple simultaneous criteria. No asymptotic or large-sample assumptions are required, making the framework applicable to settings with a manageable number of agents.
- **Reading Within Scope:** These findings apply to economic analysis of shared-value strategies where both economic and social objectives can be formalized simultaneously. The coalition-formation approach provides a testable framework for evaluating shared-value claims in finite-agent settings.

---

<a id="arxiv-200601022"></a>
## A novel approach for multi-agent cooperative pursuit to capture grouped evaders
**Plain Summary:** Neural-network clustering of evaders lets pursuers surround groups and cut capture time

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2006.01022)
- **Original Paper / Trial:** [Primary Paper (arXiv:2006.01022)](https://arxiv.org/abs/2006.01022)

- **Earlier Approaches & Context:** Without the membership function, pursuers lacked a principled mechanism to evaluate their suitability for targeting specific evaders, resulting in an average of 137.71 chase iterations. K-means clustering combined with the membership function achieved 61.6 iterations, a 22.66% improvement over the baseline but still far from the full method.
- **What This Study Found:** In this study, the authors report that clustering evaders into groups via a self-organizing neural network fed by membership vectors lets pursuers form coalitions that surround entire evader clusters simultaneously. This approach cuts average capture iterations by 39% compared to the baseline.
- **Tested Setting & Boundaries:** The testing used discrete grid environments of size 100 by 100 with moderate agent counts, specifically 33 pursuers and 9 evaders. The method scales with the number of evaders and grid size.
- **Reading Within Scope:** These findings apply to multi-agent cooperative pursuit scenarios in discrete grid environments with grouped evaders. The coalition-based approach is relevant for settings where pursuers must coordinate to capture multiple targets simultaneously.

---

<a id="arxiv-200604280"></a>
## On forward invariance in Lyapunov stability theorem for local stability
**Plain Summary:** Monotone-decrease neighborhoods for Lyapunov functions are not automatically basins of attraction

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2006.04280)
- **Original Paper / Trial:** [Primary Paper (arXiv:2006.04280)](https://arxiv.org/abs/2006.04280)

- **Earlier Approaches & Context:** The invariance conditions on intermediate sets required by transitivity theorems were difficult to verify in practice. These conditions may not hold for basins found via Lyapunov functions, making the chained convergence argument unsound without additional assumptions.
- **What This Study Found:** In this study, the authors report that a monotone-decrease neighborhood for a Lyapunov function is not automatically a basin of attraction because solution paths can escape it. However, a smaller forward-invariant neighborhood can always be constructed inside the monotone-decrease region.
- **Tested Setting & Boundaries:** The analysis covers local stability in continuous-time dynamical systems, including applications in evolutionary game theory and economics. Equilibria are treated as interior points of a compact state space, and Lyapunov functions are constructed locally.
- **Reading Within Scope:** These findings apply to local stability analysis in continuous-time dynamical systems used across economics and evolutionary game theory. The construction of forward-invariant neighborhoods is relevant wherever Lyapunov functions are built to characterize local equilibria.

---

<a id="arxiv-200605192"></a>
## An Optimal Distributionally Robust Auction
**Plain Summary:** Worst-case revenue-optimal auction uses bidder-specific linear scoring when only means are known

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2006.05192)
- **Original Paper / Trial:** [Primary Paper (arXiv:2006.05192)](https://arxiv.org/abs/2006.05192)

- **Earlier Approaches & Context:** The classical Myersonian framework requires the seller to know the full joint distribution of valuations to compute virtual value functions and derive the optimal allocation rule. When the distribution is unknown, these virtual values cannot be written down, leaving the seller without a clear revenue-optimal mechanism.
- **What This Study Found:** In this study, the authors identify the worst-case revenue-optimal mechanism under a setting where only bidder means and a valuation cap are known. They find that this mechanism is a linear score auction with bidder-specific affine scoring functions.
- **Tested Setting & Boundaries:** The result holds for any finite number of bidders with bounded valuations, requiring no asymptotic or large-market assumption. The problem is exact for any number of bidders that is at least 2.
- **Reading Within Scope:** These findings apply to auction settings where a seller has limited distributional information about bidders, knowing only their means and a cap on valuations. The linear scoring structure offers a practical mechanism design tool under such informational constraints.

---

<a id="arxiv-200614243"></a>
## Matching Multidimensional Types: Theory and Application
**Plain Summary:** Weak positive sorting characterizes optimal matching under pairwise supermodularity in multidimensional settings

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2006.14243)
- **Original Paper / Trial:** [Primary Paper (arXiv:2006.14243)](https://arxiv.org/abs/2006.14243)

- **Earlier Approaches & Context:** Global positive sorting, which requires matching agents in the same order on every attribute simultaneously, may simply be infeasible for arbitrary agent distributions. A concrete example with two firms and two workers shows that any matching violates at least one dimension's positive sorting.
- **What This Study Found:** In this study, the authors show that weak positive sorting—ruling out any pair of matched couples that violates global positive sorting while satisfying global negative sorting—characterizes a necessary optimality condition under pairwise supermodularity. This condition applies in finite-dimensional type spaces with multiple discrete or continuous attributes.
- **Tested Setting & Boundaries:** The results hold for any sample size and any dimension of attribute space, with no asymptotic regime invoked. The type space can be finite-dimensional with multiple discrete or continuous attributes.
- **Reading Within Scope:** These findings apply to matching markets where agents have multidimensional types, such as labor markets with workers and firms characterized by multiple attributes. The weak sorting condition provides a tractable optimality benchmark in such settings.

---

<a id="arxiv-200709213"></a>
## How Flexible is that Functional Form? Quantifying the Restrictiveness of Theories
**Plain Summary:** Good model fit is weak evidence unless one measures how much data the model could have fit

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2007.09213)
- **Original Paper / Trial:** [Primary Paper (arXiv:2007.09213)](https://arxiv.org/abs/2007.09213)

- **Earlier Approaches & Context:** Exact-fit methods require analytical guidance about what a model can fit, which is unavailable for many applied functional forms that lack closed-form representation theorems. Counting free parameters as a proxy for restrictiveness is also misleading, since a model with only three parameters can still be very flexible on binary lotteries.
- **What This Study Found:** In this study, the authors propose measuring a model's restrictiveness by quantifying how much synthetic data the model would have been able to fit, not just how well it fits real data. A model's good fit to real data is weak evidence unless one also knows how much synthetic data it could have matched.
- **Tested Setting & Boundaries:** The approach operates in a finite-sample, non-asymptotic regime over a compact eligible set of prediction rules. No large-sample or parametric-rate assumptions are invoked.
- **Reading Within Scope:** These findings apply broadly to economic modeling, where researchers choose among competing functional forms and need to assess how restrictive each form truly is. The method helps contextualize model fit statistics by accounting for the range of patterns a model could have produced.

---

<a id="arxiv-200713888"></a>
## Local Projection Inference Is Simpler and More Robust Than You Think
**Plain Summary:** Adding a single lag control to local projections fixes non-stationarity and removes need for robust errors

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2007.13888)
- **Original Paper / Trial:** [Primary Paper (arXiv:2007.13888)](https://arxiv.org/abs/2007.13888)

- **Earlier Approaches & Context:** The auxiliary rank condition required to rule out super-consistent limit distributions fails when some linear combinations of variables exhibit no persistence or when near-unit roots make certain coefficient combinations super-consistent. This causes the limiting distribution to become non-normal, undermining standard inference. Pre-testing for unit roots before applying standard inference introduces its own complications.
- **What This Study Found:** In this study, the authors show that adding a single lag control to a local projection regression simultaneously fixes the non-stationarity problem and eliminates the need for autocorrelation-robust standard errors. The regression score becomes serially uncorrelated even though the residuals do not.
- **Tested Setting & Boundaries:** The asymptotic regime allows the sample size to grow without bound, with the horizon growing with the sample size but at a slower rate. Persistence ranges over the full interval from negative one to one, including the unit-root boundary.
- **Reading Within Scope:** These findings apply to empirical macroeconomics and related fields where local projection methods are used to estimate impulse responses. The result simplifies inference in settings where the persistence of the underlying variables is uncertain or potentially close to a unit root.

---

<a id="arxiv-200808991"></a>
## The Vigilant Eating Rule: A General Approach for Probabilistic Economic Design with Constraints
**Plain Summary:** Vigilant Eating Rule extends probabilistic allocation to handle nearly arbitrary feasibility constraints efficiently

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2008.08991)
- **Original Paper / Trial:** [Primary Paper (arXiv:2008.08991)](https://arxiv.org/abs/2008.08991)

- **Earlier Approaches & Context:** The egalitarian simultaneous reservation rule handled constraints on ex-post allocations but required enumerating all feasible deterministic allocations, which is computationally infeasible in many domains due to exponential blowup. Naive greedy eating, which directly applies the unconstrained probabilistic serial rule, can violate feasibility when constraints are present.
- **What This Study Found:** In this study, the authors introduce the Vigilant Eating Rule, which extends the probabilistic serial rule to handle nearly arbitrary feasibility constraints on probabilistic allocations. The rule preserves stochastic-dominance efficiency and remains computable in polynomial time in the number of constraint inequalities.
- **Tested Setting & Boundaries:** The setting involves finite agents and finite objects with polytope-described constraint sets. Computational complexity is polynomial in the number of constraint inequalities.
- **Reading Within Scope:** These findings apply to economic design problems where probabilistic allocations must satisfy feasibility constraints, such as fair division or resource allocation settings. The rule offers a practical alternative when constraints rule out simpler unconstrained methods.

---

<a id="arxiv-200812032"></a>
## A competitive search game with a moving target
**Plain Summary:** Competitive search for a moving hidden target always has approximate equilibria

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2008.12032)
- **Original Paper / Trial:** [Primary Paper (arXiv:2008.12032)](https://arxiv.org/abs/2008.12032)

- **Earlier Approaches & Context:** Prior work on search games assumed perfect detection, single searchers, or cooperative teams. These approaches did not handle general finite Markov chains with imperfect detection in competitive multi-searcher settings.
- **What This Study Found:** In this study, the authors report that competitive search games with a moving hidden target always admit approximate pure-strategy equilibria. However, they provide explicit counterexamples showing that exact equilibria may fail to exist due to payoff discontinuity.
- **Tested Setting & Boundaries:** The tested setting involves finite-state, infinite-horizon discrete-time competitive search with imperfect detection. The dynamics can be time-varying or time-homogeneous Markov processes.
- **Reading Within Scope:** These findings apply to competitive search scenarios where multiple searchers pursue a hidden moving target with imperfect detection. The results cover settings modeled by finite-state Markov dynamics over an infinite time horizon.

---

<a id="arxiv-201001079"></a>
## On Statistical Discrimination as a Failure of Social Learning: A Multi-Armed Bandit Approach
**Plain Summary:** Statistical discrimination can emerge endogenously from rational hiring feedback loops

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2010.01079)
- **Original Paper / Trial:** [Primary Paper (arXiv:2010.01079)](https://arxiv.org/abs/2010.01079)

- **Earlier Approaches & Context:** The algorithmic fairness literature imposed discrimination-aware constraints as external rules. These approaches assumed exogenous asymmetry in worker skills rather than explaining how discrimination emerges endogenously from the learning process itself.
- **What This Study Found:** In this study, the authors report that statistical discrimination can emerge as a pure rational feedback loop. Insufficient hiring data for a minority group causes persistent underestimation that self-reinforces over time.
- **Tested Setting & Boundaries:** The analysis uses a sequential asymptotic regime in the number of firms or hires, with a fixed dimension of characteristics. The critical threshold is whether population ratios are balanced or imbalanced, which determines whether regret is sublinear or linear.
- **Reading Within Scope:** These findings apply to sequential hiring environments where firms learn about worker groups over time. The results are relevant whenever population ratios determine whether learning converges or discrimination persists.

---

<a id="arxiv-210202931"></a>
## Cutoff stability under distributional constraints with an application to summer internship matching
**Plain Summary:** Divisible supervisor budgets reduce internship matching to polynomial-time network flow

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2102.02931)
- **Original Paper / Trial:** [Primary Paper (arXiv:2102.02931)](https://arxiv.org/abs/2102.02931)

- **Earlier Approaches & Context:** Standard Deferred Acceptance cannot handle complex, non-transferable budget constraints where supervisors share divisible funding across projects. Without a polynomial-time method to verify matching feasibility, any algorithm searching for a stable matching would face computational barriers.
- **What This Study Found:** In this study, the authors report that modeling supervisor budgets as a divisible funding flow reduces matching feasibility to a polynomial-time network flow problem. This enables computation of a cutoff stable matching that always exists.
- **Tested Setting & Boundaries:** The tested setting is a finite discrete matching market with continuous, divisible budget allocations. The approach operates in a polynomial-time regime in the number of supervisors and projects.
- **Reading Within Scope:** These findings apply to matching markets where supervisors distribute divisible funding across projects, such as summer internship programs. The polynomial-time guarantee holds in the number of supervisors and projects involved.

---

<a id="arxiv-210601340"></a>
## Transaction Fee Mechanism Design
**Plain Summary:** Blockchain fee mechanism deters cheating bids and collusion by burning revenue

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2106.01340)
- **Original Paper / Trial:** [Primary Paper (arXiv:2106.01340)](https://arxiv.org/abs/2106.01340)

- **Earlier Approaches & Context:** An impossibility result by Chung and Shi showed that no transaction fee mechanism could satisfy both truthful bidding and a collusion-resistance condition for any positive integer. This established that the original formulation of collusion resistance was too strong to coexist with truthful bidding.
- **What This Study Found:** In this study, the authors report a blockchain fee mechanism that can simultaneously deter untruthful bids, miner deviations, and off-chain collusion. The mechanism achieves this by burning reserve-price revenue and setting the reserve price from public history.
- **Tested Setting & Boundaries:** The mechanism is tested in finite-capacity blockchains where on-chain demand persistently exceeds supply. Transactions arrive in a mempool and miners produce blocks at regular intervals, operating in a repeated-game setting where each block's reserve price depends on public history.
- **Reading Within Scope:** These findings apply to blockchain transaction fee design in settings where on-chain demand persistently exceeds block capacity. The mechanism's guarantees hold under the stated assumptions about miner behavior and repeated-game interaction.

---

<a id="arxiv-210802547"></a>
## Fairer Chess: A Reversal of Two Opening Moves in Chess Creates Balance Between White and Black
**Plain Summary:** Reversing chess opening moves creates a balanced game favoring neither side

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2108.02547)
- **Original Paper / Trial:** [Primary Paper (arXiv:2108.02547)](https://arxiv.org/abs/2108.02547)

- **Earlier Approaches & Context:** The astronomical number of choices in chess makes backward induction over the full game tree computationally intractable. Earlier alternation schemes like Marseillais chess allowed more than two consecutive double moves, creating imbalanced positions.
- **What This Study Found:** In this study, the authors report that reversing only the third and fourth moves of chess creates a Balanced Alternation sequence. This sequence brackets the game between White- and Black-favorable extremes, making a draw highly likely.
- **Tested Setting & Boundaries:** The setting is a finite deterministic two-player perfect-information game with an astronomically large game tree. Empirical evaluation uses engine depth-limited search, with Stockfish up to depth 49 and Lc0 up to depth 30.
- **Reading Within Scope:** These findings apply to deterministic two-player perfect-information games where move-order alternation affects outcome balance. The empirical evaluation covers engine depth-limited search up to depth 49 with Stockfish and depth 30 with Lc0.

---

<a id="arxiv-211002755"></a>
## Gambits: Theory and Evidence
**Plain Summary:** Chess gambits succeed because humans play sub-optimally, not optimally

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2110.02755)
- **Original Paper / Trial:** [Primary Paper (arXiv:2110.02755)](https://arxiv.org/abs/2110.02755)

- **Earlier Approaches & Context:** Chess engines like Stockfish could evaluate positions with near-perfect accuracy, but no one had connected engine evaluations to the behavioral question of why humans deviate from optimal play. The bridge between optimal Q-values and empirical human transition data had not been built.
- **What This Study Found:** In this study, the authors report that a Gambit is a policy whose Q-value is negative under optimal opponent play but positive along sub-optimal continuations. This makes such moves irrational in theory yet deadly in practice against real opponents.
- **Tested Setting & Boundaries:** The tested setting involves finite-horizon sequential decision-making with discrete states modeled as chess positions. Opponent transitions are near-deterministic under optimal play but stochastic under sub-optimal human play, estimated from millions of recorded games.
- **Reading Within Scope:** These findings apply to sequential decision-making contexts where optimal strategies diverge from observed human behavior. The framework connects theoretical optimality to empirical behavioral data in competitive settings.

---

<a id="arxiv-211103611"></a>
## Approximately Efficient Bilateral Trade
**Plain Summary:** Simple pricing mechanisms guarantee at least one-tenth of ideal trade gains

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2111.03611)
- **Original Paper / Trial:** [Primary Paper (arXiv:2111.03611)](https://arxiv.org/abs/2111.03611)

- **Earlier Approaches & Context:** Blumrosen and Mizrahi showed a seller-pricing bound under a monotone-hazard-rate condition, which fails for many realistic distributions and does not extend to arbitrary distributions. Brustle and colleagues gave an additive bound but did not bound seller-pricing against first-best gains, leaving the fundamental question unresolved.
- **What This Study Found:** In this study, the authors report that the more favorable of a seller-pricing or buyer-pricing mechanism always guarantees at least one-tenth of the first-best gains-from-trade in bilateral trade. This result holds universally across general distributions, not just special parametric families.
- **Tested Setting & Boundaries:** The tested setting covers general non-independent, non-monotone-hazard-rate distributions on the unit interval. The result must hold universally rather than only in special parametric families.
- **Reading Within Scope:** These findings apply to bilateral trade settings with arbitrary distributional assumptions on valuations. The universal guarantee holds regardless of whether distributions are independent or have monotone hazard rates.

---

<a id="arxiv-211205632"></a>
## Truthful Cake Sharing
**Plain Summary:** Leximin cake-sharing rule is truthful for any number of agents

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2112.05632)
- **Original Paper / Trial:** [Primary Paper (arXiv:2112.05632)](https://arxiv.org/abs/2112.05632)

- **Earlier Approaches & Context:** Participatory budgeting assumes a prespecified finite set of projects that agents approve or reject, which cannot capture the continuous, undivided nature of cake where agents have arbitrary interval-valued preferences. The maximum Nash welfare solution coincides with leximin for two agents but does not extend truthfully to three or more agents.
- **What This Study Found:** In this study, the authors report that the leximin solution—maximizing the worst-off agent's utility, then the second worst, and so on—is truthful for any number of agents with piecewise uniform utilities in cake sharing. The mechanism can block undesired parts to enforce truthfulness.
- **Tested Setting & Boundaries:** The tested setting involves a finite number of agents with arbitrary piecewise uniform utilities and arbitrary length constraints. Computation requires a quadratic number of linear programs, making the problem combinatorial-optimization rather than asymptotic.
- **Reading Within Scope:** These findings apply to fair division settings where agents have piecewise uniform preferences over a continuous resource. The truthfulness guarantee holds for any number of participants in cake-sharing mechanisms.

---

<a id="arxiv-220307279"></a>
## Fairly Dividing Mixtures of Goods and Chores under Lexicographic Preferences
**Plain Summary:** Fair allocations can fail to exist for mixed goods and chores

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2203.07279)
- **Original Paper / Trial:** [Primary Paper (arXiv:2203.07279)](https://arxiv.org/abs/2203.07279)

- **Earlier Approaches & Context:** The goods-only toolkit relies on picking sequences that simultaneously guarantee envy-free allocations and Pareto optimality under lexicographic preferences. For mixed items this equivalence collapses—a picking sequence can produce an allocation that is neither envy-free nor Pareto optimal.
- **What This Study Found:** In this study, the authors report that envy-free allocations can fail to exist even for objective mixed items under lexicographic preferences. This provides the first counterexample over any subdomain of additive valuations.
- **Tested Setting & Boundaries:** The tested setting involves a finite number of agents and items under lexicographic, non-additive valuation structures over mixed goods-and-chores instances. The regime is finite and combinatorial rather than asymptotic.
- **Reading Within Scope:** These findings apply to fair division settings involving both desirable goods and undesirable chores. The impossibility result holds specifically for lexicographic preference structures over mixed item categories.

---

<a id="arxiv-220317232"></a>
## Performative Power
**Plain Summary:** Firm power to steer behavior measurable without knowing market internals

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2203.17232)
- **Original Paper / Trial:** [Primary Paper (arXiv:2203.17232)](https://arxiv.org/abs/2203.17232)

- **Earlier Approaches & Context:** The performative prediction literature treated performativity purely as an optimization challenge for the learning algorithm, studying how to find more favorable predictors under distribution shift. No one connected performativity to the economic concept of power or proposed a measurable causal quantity for it.
- **What This Study Found:** In this study, the authors report that a firm's ability to steer participant behavior can be measured as a causal quantity without knowing market internals, products, or prices. This performative power concept captures how firms influence outcomes through their actions.
- **Tested Setting & Boundaries:** The tested setting involves a finite-population causal inference regime with a single firm or competing firms. As the number of competing firms grows toward infinity with uniform mixture, individual performative power vanishes, recovering a static economy.
- **Reading Within Scope:** These findings apply to market settings where firms can influence participant behavior through their actions. The framework works without requiring knowledge of underlying market structure, products, or pricing mechanisms.

---

<a id="arxiv-220406820"></a>
## On allocations that give intersecting groups their fair share
**Plain Summary:** Nested group structures allow fair-share allocation with a factor-two guarantee

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2204.06820)
- **Original Paper / Trial:** [Primary Paper (arXiv:2204.06820)](https://arxiv.org/abs/2204.06820)

- **Earlier Approaches & Context:** When protected groups are disjoint, the fair-share allocation problem reduces to allocating among agents with unequal entitlements. However, once groups intersect, this reduction breaks down completely, because an item assigned to satisfy a sub-group's share also contributes to the parent group's share.
- **What This Study Found:** In this study, the authors report that laminar (nested) group structures with identical valuations for both goods and chores admit a factor-two approximation guarantee. They also show that such an allocation can be found efficiently within a finite combinatorial framework.
- **Tested Setting & Boundaries:** The results hold in a finite combinatorial regime with arbitrary numbers of agents, items, and overlapping groups. The findings are exact rather than asymptotic and depend on the combinatorial structure of how groups intersect.
- **Reading Within Scope:** These findings apply to allocation settings where protected groups form a laminar, or nested, intersection pattern. They do not extend to arbitrary overlapping group structures where intersections are not laminar.

---

<a id="arxiv-221107412"></a>
## Model of spatial competition on discrete markets
**Plain Summary:** Buyer random walks on graphs reproduce classic spatial competition pricing outcomes

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2211.07412)
- **Original Paper / Trial:** [Primary Paper (arXiv:2211.07412)](https://arxiv.org/abs/2211.07412)

- **Earlier Approaches & Context:** The Hotelling linear-city model assumes continuous space and perfect rationality, which locks it to simple geometries and prevents it from representing real street networks or feature-similarity graphs. It also cannot handle bounded-rational buyers or dynamic price adjustment.
- **What This Study Found:** In this study, the authors report that coupling buyer random walks on a graph to adaptive seller pricing reproduces Hotelling fixed prices, Edgeworth cycles, and a measurable competition dimension derived from topology alone. The model works across finite discrete graphs of arbitrary topology.
- **Tested Setting & Boundaries:** The tested setting uses finite discrete graphs ranging from simple chains to real city street networks, with market size controlling the asymptotic scaling regime. The approach does not require continuous space or perfectly rational buyers.
- **Reading Within Scope:** These findings apply to spatial competition settings modeled on discrete graph structures, including real street networks and feature-similarity graphs. They do not address markets where space is continuous or where seller pricing is fixed rather than adaptive.

---

<a id="arxiv-230213455"></a>
## Nickell bias in panel local projection: Financial crises are worse than you think
**Plain Summary:** Hidden bias in panel projections causes underestimation of financial crisis damage

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2302.13455)
- **Original Paper / Trial:** [Primary Paper (arXiv:2302.13455)](https://arxiv.org/abs/2302.13455)

- **Earlier Approaches & Context:** Instrumental variable methods such as Arellano-bond and Blundell-bond suffer from weak instrument problems and poor finite-sample performance when regressors are persistent. Analytical bias corrections require closed-form formulas derived case by case, limiting their generality.
- **What This Study Found:** In this study, the authors report that panel local projection with fixed effects harbors a hidden Nickell bias stemming from the underlying dynamic vector autoregression structure. This bias systematically underestimates the true economic damage of financial crises.
- **Tested Setting & Boundaries:** The analysis uses large cross-section and moderate time-series panel asymptotics where the cross-section size divided by the cube of the time dimension approaches zero. The bias is first-order in the inverse of the time dimension and worsens with longer horizons and more persistent regressors.
- **Reading Within Scope:** These findings apply to macro-finance panel local projection applications involving persistent financial shock indicators. They are relevant whenever fixed effects are included in dynamic panel projections with moderate time dimensions.

---

<a id="arxiv-230310130"></a>
## GPTs are GPTs: Labor market impact potential of LLMs

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2303.10130)
- **Original Paper / Trial:** [Primary Paper (arXiv:2303.10130)](https://arxiv.org/abs/2303.10130)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="arxiv-230401385"></a>
## Should the Timing of Inspections be Predictable?
**Plain Summary:** Whether inspections should be predictable depends on how effort shapes survival probability

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2304.01385)
- **Original Paper / Trial:** [Primary Paper (arXiv:2304.01385)](https://arxiv.org/abs/2304.01385)

- **Earlier Approaches & Context:** Much of the existing literature on monitoring focuses on revealing the agent's current action, so the agent's incentive depends only on the current monitoring intensity. This leaves global deviations, such as sustained shirking that reshapes survival-probability curvature, entirely unaddressed.
- **What This Study Found:** In this study, the authors report that optimal inspection timing, whether periodic or random, depends on whether the agent's work makes the project's survival probability more or less convex over time. The key parameter regime involves the ratio of notable advance rate to breakdown rate and the evidence recovery rate under imperfect inspection technology.
- **Tested Setting & Boundaries:** The analysis uses a continuous-time infinite-horizon moral hazard framework with exponential exit rates. The key parameter regime is the ratio of notable advance rate to breakdown rate, representing the tension between innovation and maintenance, along with the evidence recovery rate under imperfect inspection technology.
- **Reading Within Scope:** These findings apply to settings where a principal must decide whether to schedule inspections predictably or randomly, such as regulatory oversight or quality control. The framework assumes continuous time and exponential exit rates rather than discrete or bounded-horizon settings.

---

<a id="arxiv-230407619"></a>
## Can ChatGPT forecast stock price movements? Return predictability and large language models
**Plain Summary:** Gpt-4 predicts stock price reaction direction at roughly 90 percent accuracy

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2304.07619)
- **Original Paper / Trial:** [Primary Paper (arXiv:2304.07619)](https://arxiv.org/abs/2304.07619)

- **Earlier Approaches & Context:** Supervised machine learning methods trained on actual return outcomes conflate a model's genuine reasoning ability with its capacity to memorize historical return patterns. This makes it impossible to determine whether the model truly reasons about financial implications or merely fits patterns in past data.
- **What This Study Found:** In this study, the authors report that Gpt-4, with zero financial training, predicts stock price reaction direction at roughly 90 percent accuracy and forecasts subsequent price drift. This reveals emergent financial reasoning arising from language pretraining alone.
- **Tested Setting & Boundaries:** The study uses a large-sample regime of 159,137 observations across 4,123 firms over a 31-month out-of-sample window from October 2021 to May 2024. The theoretical model operates in a regime where language model sophistication exceeds a critical threshold and news complexity varies across headlines.
- **Reading Within Scope:** These findings apply to stock price reaction prediction using large language models in out-of-sample financial settings. The results demonstrate that language pretraining alone can support financial reasoning without domain-specific fine-tuning.

---

<a id="arxiv-230511381"></a>
## Online Learning in a Creator Economy
**Plain Summary:** Platform jointly learns optimal creator contracts and recommendation policies online

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2305.11381)
- **Original Paper / Trial:** [Primary Paper (arXiv:2305.11381)](https://arxiv.org/abs/2305.11381)

- **Earlier Approaches & Context:** Prior recommender-system work focused on collaborative or content-based filtering without modeling the strategic response of content creators to contract changes. This left the contract-design dimension entirely unaddressed.
- **What This Study Found:** In this study, the authors report that a platform can jointly learn optimal creator contracts and recommendation policies by discretizing the contract space and running upper-confidence-bound bandit algorithms. The approach achieves near-optimal regret rates, with return-based contracts reaching regret scaling as T to the two-thirds power.
- **Tested Setting & Boundaries:** The setting involves finite-horizon rounds with online stochastic feedback. Feature-based contracts achieve regret scaling with a tight bound for linear families, and the framework handles the strategic dimension of creator behavior.
- **Reading Within Scope:** These findings apply to platform design in creator economies where contracts and recommendations must be learned simultaneously. The framework addresses settings where content creators respond strategically to contract terms.

---

<a id="arxiv-230612667"></a>
## The Power of Menus in Contract Design
**Plain Summary:** Menus of deterministic contracts yield far more profit than any single contract

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2306.12667)
- **Original Paper / Trial:** [Primary Paper (arXiv:2306.12667)](https://arxiv.org/abs/2306.12667)

- **Earlier Approaches & Context:** When too many types prefer a particular action under a single contract, incentive constraints force payments on intermediate outcomes that cascade and grow unboundedly. This bounds single-contract profit severely, limiting what any one contract can achieve.
- **What This Study Found:** In this study, the authors report that a menu of deterministic contracts can achieve profit scaling linearly with the number of agent types, which is orders of magnitude more than any single contract. This result holds in a principal-agent problem with multiple agent types.
- **Tested Setting & Boundaries:** The results hold in an asymptotic regime in the number of agent types and the number of outcomes, with welfare and cost parameters scaling as inverse powers of large exponential expressions. The analysis covers settings with multiple agent types and outcome structures.
- **Reading Within Scope:** These findings apply to contract design problems in principal-agent settings with heterogeneous agent types. The menu-based approach offers a structural advantage over single-contract mechanisms in such environments.

---

<a id="arxiv-230707672"></a>
## Feasible Conditional Belief Distributions
**Plain Summary:** Conditioning on realized state decomposes multi-receiver belief feasibility into independent checks

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2307.07672)
- **Original Paper / Trial:** [Primary Paper (arXiv:2307.07672)](https://arxiv.org/abs/2307.07672)

- **Earlier Approaches & Context:** Prior to this work, explicit solutions existed only for specific settings like quadratic objectives, threshold objectives, or binary actions. Each of these required a bespoke approach that did not generalize to arbitrary first-order persuasion problems.
- **What This Study Found:** In this study, the authors report that conditioning on the realized state decomposes multi-receiver belief feasibility into independent single-receiver checks with no joint constraints within a state. This provides a general characterization for first-order persuasion problems.
- **Tested Setting & Boundaries:** The setting involves finite state spaces, a finite number of receivers, and a full-support prior. The framework applies to first-order persuasion problems where the sender's objective depends only on receivers' first-order beliefs and the state.
- **Reading Within Scope:** These findings apply to multi-receiver persuasion and information design problems with first-order objectives. The decomposition simplifies feasibility analysis in settings where a sender communicates to multiple receivers.

---

<a id="arxiv-230809480"></a>
## The Inflation Attention Threshold and Inflation Surges

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2308.09480)
- **Original Paper / Trial:** [Primary Paper (arXiv:2308.09480)](https://arxiv.org/abs/2308.09480)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="arxiv-240307928"></a>
## Strategic Bidding in Knapsack Auctions
**Plain Summary:** Uniform-price knapsack auctions are truthful but yield less revenue than other formats

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2403.07928)
- **Original Paper / Trial:** [Primary Paper (arXiv:2403.07928)](https://arxiv.org/abs/2403.07928)

- **Earlier Approaches & Context:** Prior literature focused almost entirely on broad mechanism design seeking a truthful equilibrium without examining whether any practical auction format achieves truthfulness given a greedy allocation rule. The specific question of uniform-price versus discriminatory versus generalized second-price formats remained unaddressed.
- **What This Study Found:** In this study, the authors report that in knapsack auctions with public sizes and private values, the uniform-price auction is the unique dominant-strategy incentive-compatible mechanism. However, this truthful format generates lower revenue than discriminatory or generalized second-price alternatives.
- **Tested Setting & Boundaries:** The results hold in a finite combinatorial auction setting with indivisible objects. There is no asymptotic regime; results apply for any finite number of bidders and objects under independent private values.
- **Reading Within Scope:** These findings apply to knapsack auction settings where items have public sizes and bidders hold private values. The tension between truthfulness and revenue is specific to this combinatorial auction structure with indivisible objects.

---

<a id="arxiv-240317515"></a>
## Prediction-sharing During Training and Inference
**Plain Summary:** Four prediction-sharing contract types each become optimal under different information conditions

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2403.17515)
- **Original Paper / Trial:** [Primary Paper (arXiv:2403.17515)](https://arxiv.org/abs/2403.17515)

- **Earlier Approaches & Context:** Another line of work only considered inference-stage segmentation sharing without a unified framework, so the critical distinction between model-sharing and prediction-sharing contracts remained invisible. The economics literature on data markets and strategic machine learning had not examined strategic prediction-model sharing between parties.
- **What This Study Found:** In this study, the authors report that splitting prediction-sharing into training-phase and inference-phase contracts reveals four distinct contract types. Each of the four types can be uniquely optimal depending on the informational asymmetry present between the parties.
- **Tested Setting & Boundaries:** The analysis uses finite world-model sets with two concrete sub-models: a correlation model with known accuracy but unknown correlation, and a two-hypotheses model with structural asymmetry. A synthetic simulation on real loan data supplements the theoretical results.
- **Reading Within Scope:** These findings apply to settings where a data holder and a prediction consumer negotiate contracts about sharing predictions during both training and inference phases. The optimal contract depends on which informational asymmetries are present between the parties.

---

<a id="arxiv-240415633"></a>
## Artificial Intelligence for Multi-Unit Auction design
**Plain Summary:** Reinforcement learning simulates strategic bidding in multi-unit auctions without closed-form solutions

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2404.15633)
- **Original Paper / Trial:** [Primary Paper (arXiv:2404.15633)](https://arxiv.org/abs/2404.15633)

- **Earlier Approaches & Context:** Previous reinforcement learning applications in auction theory were restricted to simple approaches on single-unit or knapsack auctions. Extending to multi-unit settings compounds the state space, introduces a single-step episode structure unlike typical multi-step reinforcement learning, and causes value instability and divergence.
- **What This Study Found:** In this study, the authors report that model-free reinforcement learning algorithms can simulate strategic bidding in multi-unit auctions without closed-form equilibria. The top-performing algorithms converge to similar strategies despite starting from different initializations.
- **Tested Setting & Boundaries:** The setting involves finite repeated single-step auction episodes with moderate numbers of units and bidders. Analytical equilibrium computation is intractable in this regime, but simulation-based learning is feasible.
- **Reading Within Scope:** These findings apply to multi-unit auction environments where the number of units and bidders is moderate enough for simulation but too complex for closed-form equilibrium computation. The results are relevant to auction design in settings where analytical methods break down.

---

<a id="arxiv-240705460"></a>
## Basins of Attraction in Two-Player Random Ordinal Potential Games
**Plain Summary:** Basin sizes for equilibria in large random games follow an exponential-of-square-root law

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2407.05460)
- **Original Paper / Trial:** [Primary Paper (arXiv:2407.05460)](https://arxiv.org/abs/2407.05460)

- **Earlier Approaches & Context:** Classical results showed the number of pure Nash equilibria converges to a Poisson distribution as players or actions diverge, but these results say nothing about which equilibrium best-response dynamics actually reaches. The basin-size distribution, which determines how likely dynamics are to find each equilibrium, was left entirely uncharacterized.
- **What This Study Found:** In this study, the authors report that in large two-player ordinal potential games, the expected basin of attraction for the i-th best equilibrium follows a closed-form exponential-of-square-root law. This distribution concentrates around rank 0.21n, meaning the equilibrium most likely reached by best-response dynamics sits at a predictable rank.
- **Tested Setting & Boundaries:** The results hold in an asymptotic regime where the number of actions per player grows without bound. They apply for a parameter in the range from 0 up to but not including one-half, where the upper bound is sharp due to equilibrium concentration at one-half.
- **Reading Within Scope:** These findings apply to large two-player ordinal potential games where each player has many available actions. The basin-size law describes how best-response dynamics distribute across equilibria in such games.

---

<a id="arxiv-240803116"></a>
## Centralization in Attester-Proposer Separation
**Plain Summary:** Selling block-proposal rights ahead of time lets the strongest builder win every auction

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2408.03116)
- **Original Paper / Trial:** [Primary Paper (arXiv:2408.03116)](https://arxiv.org/abs/2408.03116)

- **Earlier Approaches & Context:** Prior analyses focused on multi-block concerns rather than the fundamental centralizing force at work. They did not model the two-stage strategic interaction between the execution auction and the just-in-time resale market, leaving the compounding advantage invisible.
- **What This Study Found:** In this study, the authors report that selling block-proposal rights ahead of time lets the strongest builder set a resale reserve above their own value. This compounding advantage allows the strongest builder to win every auction.
- **Tested Setting & Boundaries:** The analysis uses a finite two-builder auction game, extendable to three builders, with continuous value distributions. There is no asymptotic regime; the result holds for any hazard-rate-ordered pair of distributions.
- **Reading Within Scope:** These findings apply to attester-proposer separation settings where block-proposal rights can be sold ahead of time before execution auctions take place. The centralizing force identified is specific to the two-stage structure combining advance rights sales with resale markets.

---

<a id="arxiv-241007566"></a>
## Revisiting the Primitives of Transaction Fee Mechanism Design
**Plain Summary:** No canonical transaction fee mechanism satisfies all simplicity properties at once

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2410.07566)
- **Original Paper / Trial:** [Primary Paper (arXiv:2410.07566)](https://arxiv.org/abs/2410.07566)

- **Earlier Approaches & Context:** Prior work treated simplicity as a property of the mechanism itself rather than of a particular equilibrium strategy profile. This conflation obscured that the winner-pays-bid mechanism admits two distinct equilibria with different simplicity profiles, making it impossible to correctly classify collusion resistance without equilibrium-level analysis.
- **What This Study Found:** In this study, the authors report that transaction fee mechanisms must be tested against off-chain miner deviations and miner-user collusion, not just on-chain rules. They find that no canonical mechanism satisfies all three simplicity properties simultaneously.
- **Tested Setting & Boundaries:** The analysis uses a finite-user Bayesian auction setting with regular value distributions. A simplified unlimited-supply regime is used for the Eip-1559 analysis, with a monopoly reserve set at a specific quantile of the value distribution.
- **Reading Within Scope:** These findings apply to the design of transaction fee mechanisms in blockchain protocols operating under Bayesian auction conditions. They do not extend to settings outside the tested assumptions, such as non-regular distributions or different supply regimes.

---

<a id="arxiv-241012723"></a>
## Federated Learning and Free-riding in a Competitive Market
**Plain Summary:** Competitive firms still fully contribute data to federated learning despite rivalry

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2410.12723)
- **Original Paper / Trial:** [Primary Paper (arXiv:2410.12723)](https://arxiv.org/abs/2410.12723)

- **Earlier Approaches & Context:** Prior approaches used repeated-game punishment mechanisms to deter free-riding in federated learning, but these focused on non-competitive settings. They did not account for how free-riding interacts with product-market competition, leaving the downstream profit effects of helping a rival invisible.
- **What This Study Found:** In this study, the authors report that firms in a competitive market still fully contribute data to federated learning. They find that quality-driven profit gains outweigh the competitive damage of helping a rival.
- **Tested Setting & Boundaries:** The analysis considers a two-firm duopoly with finite data pools. The results hold for all parameter values satisfying the structural constraints, with no asymptotic or large-sample regime required.
- **Reading Within Scope:** These findings apply to competitive markets where firms with finite data pools participate in federated learning. They do not cover settings with more than two firms or with asymptotic large-sample assumptions.

---

<a id="arxiv-241014904"></a>
## Switchback Price Experiments with Forward-Looking Demand
**Plain Summary:** Forward-looking buyers bias two-price switchback experiments, requiring a third price

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2410.14904)
- **Original Paper / Trial:** [Primary Paper (arXiv:2410.14904)](https://arxiv.org/abs/2410.14904)

- **Earlier Approaches & Context:** Prior work on strategic behavior in experiments considered static equilibria with cross-sectional data, exploiting structural relationships between global treatment and control to reduce bias. These methods did not address the dynamic intertemporal interference that arises when buyers anticipate future prices.
- **What This Study Found:** In this study, the authors report that forward-looking buyers who strategically delay purchases multiplicatively bias naive demand-gradient estimators from two-price switchback experiments. They find that a third price point is necessary to cancel the distortion.
- **Tested Setting & Boundaries:** The analysis operates in a local differential regime with infinitesimal price perturbation and a short experiment horizon. It allows for stationary or time-varying demand and heterogeneous buyer patience.
- **Reading Within Scope:** These findings apply to price experimentation in markets where buyers can strategically time their purchases. They are derived under a local differential regime and may not extend to large price perturbations or long experiment horizons.

---

<a id="arxiv-241103026"></a>
## Robust Market Interventions
**Plain Summary:** Regulator can recover dominant demand directions from noisy data for welfare gains

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2411.03026)
- **Original Paper / Trial:** [Primary Paper (arXiv:2411.03026)](https://arxiv.org/abs/2411.03026)

- **Earlier Approaches & Context:** The naive plug-in approach substituted noisy estimates directly into the full-information optimal subsidy formula. Noise in every entry propagated through pass-through formulas into unpredictable welfare effects, and because the number of uncertain parameters grows quadratically with the number of products, there was no way to average away the noise.
- **What This Study Found:** In this study, the authors report that when demand complementarities concentrate into a few dominant eigenvectors of the Slutsky matrix, a regulator can recover those directions from noisy data. They find that interventions designed from these recovered directions robustly improve welfare.
- **Tested Setting & Boundaries:** The analysis considers a high-dimensional regime with many products where the number of pairwise interactions scales quadratically, making direct estimation infeasible. The problem lives in the gap between full-information optimum and noisy-data feasibility.
- **Reading Within Scope:** These findings apply to market regulation settings with many products where direct estimation of all pairwise interactions is infeasible. They rely on the structural assumption that demand complementarities concentrate into a few dominant directions.

---

<a id="arxiv-241206222"></a>
## Blotto on the Ballot: A Ballot Stuffing Blotto Game
**Plain Summary:** Ballot stuffing game yields pure attacker strategy and randomized defender inspection

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2412.06222)
- **Original Paper / Trial:** [Primary Paper (arXiv:2412.06222)](https://arxiv.org/abs/2412.06222)

- **Earlier Approaches & Context:** The standard water-filling solution worked when there were no inspectors but failed once inspectors were present. The defender's inspection created combinatorially many constraints in the attacker's optimization, one for each possible subset of inspectors, destroying the tractable structure.
- **What This Study Found:** In this study, the authors report that the attacker's optimal deployment is a pure strategy from a convex program partitioning stations into three sets. They find that the defender randomizes inspection probabilities inversely proportional to marginal stuffing.
- **Tested Setting & Boundaries:** The analysis considers a zero-sum game with finite stations, finite inspectors, and a finite continuous budget. The problem is exact for any finite parameters satisfying the condition that inspectors are fewer than stations, along with convex cost assumptions.
- **Reading Within Scope:** These findings apply to zero-sum ballot stuffing games with a finite number of stations and inspectors. They do not extend to settings with asymptotic regimes or to non-zero-sum strategic interactions.

---

<a id="arxiv-250106270"></a>
## Sectorial Exclusion Criteria in the Marxist Analysis of the Average Rate of Profit: The United States Case (1960-2020)

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2501.06270)
- **Original Paper / Trial:** [Primary Paper (arXiv:2501.06270)](https://arxiv.org/abs/2501.06270)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="arxiv-250216800"></a>
## The w-value: Market Implementation and gamma-Core Stability in Pollution-Control Games
**Plain Summary:** A new welfare allocation method achieves stable pollution-control outcomes via market mechanism

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2502.16800)
- **Original Paper / Trial:** [Primary Paper (arXiv:2502.16800)](https://arxiv.org/abs/2502.16800)

- **Earlier Approaches & Context:** Prior work assumed coalition behavior without mathematically establishing why members would accept collective decision-making. This left a foundational gap in the rationality premise that undermined the entire solution concept.
- **What This Study Found:** In this study, the authors report that the w-value decomposes cooperative pollution-control games into price-setting and permit-allocation sub-games. This decomposition yields a unique gamma-core-stable welfare allocation that can be implemented via a simple market mechanism.
- **Tested Setting & Boundaries:** The framework operates within finite-agent cooperative game theory with continuous emission strategies. It assumes smooth differentiable revenue and damage functions, and monetary transferability of welfare.
- **Reading Within Scope:** These findings apply to cooperative game-theoretic models of pollution control involving finite numbers of agents with continuous emission strategies. The results depend on assumptions of smooth differentiable functions and monetary transferability of welfare.

---

<a id="arxiv-250218984"></a>
## Cycles and collusion in congestion games under Q-learning
**Plain Summary:** Learning-rate delays between agents generate sustained cycles beating the Nash equilibrium

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2502.18984)
- **Original Paper / Trial:** [Primary Paper (arXiv:2502.18984)](https://arxiv.org/abs/2502.18984)

- **Earlier Approaches & Context:** Cycles observed in earlier congestion-game work were attributed to convergence to Markov equilibria rather than to learning-pattern delays. No framework connected learning-rate asymmetry between self-feedback and monitoring-feedback to cycle generation.
- **What This Study Found:** In this study, the authors report that a deliberate delay asymmetry between self-learning and monitoring-feedback rates in Q-learners generates sustained Edgeworth-like cycles. These cycles beat the Pareto-inferior Nash equilibrium in congestion games.
- **Tested Setting & Boundaries:** The setting involves a finite population of up to 100 agents in a repeated game with constant exploration. The analysis operates in the non-asymptotic regime where learning transients and cycle dynamics dominate over convergence guarantees.
- **Reading Within Scope:** These findings apply to finite-population repeated congestion games where agents use Q-learning with constant exploration. The results hold in the non-asymptotic regime and do not rely on convergence guarantees.

---

<a id="arxiv-250309981"></a>
## Accuracy of Discretely Sampled Stochastic Policies in Continuous-Time Reinforcement Learning
**Plain Summary:** Fine-grained sampling of stochastic policies recovers continuous-time dynamics with tight rates

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2503.09981)
- **Original Paper / Trial:** [Primary Paper (arXiv:2503.09981)](https://arxiv.org/abs/2503.09981)

- **Earlier Approaches & Context:** Prior work was limited to linear-quadratic problems with Gaussian policies where analysis could be simplified by comparing only the first and second moments. These moment-matching techniques exploit the special algebraic structure of linear-quadratic problems and do not extend to general stochastic policies.
- **What This Study Found:** In this study, the authors report that discretely sampling a stochastic policy at fine enough intervals recovers the aggregated dynamics that continuous-time reinforcement learning algorithms assume. The convergence rates are quantifiable and tight, with first-order weak error under smooth coefficients and half-order under high-probability or pathwise modes.
- **Tested Setting & Boundaries:** The analysis operates in a mesh refinement regime where the grid size approaches zero. Convergence rates are first-order in weak error under smooth coefficients and half-order under high-probability or pathwise modes.
- **Reading Within Scope:** These findings apply to continuous-time reinforcement learning settings where stochastic policies are discretely sampled. The convergence guarantees hold in the mesh refinement regime and depend on the smoothness of the underlying coefficients.

---

<a id="arxiv-250317387"></a>
## On Nash Equilibria in Play-Once and Terminal Deterministic Graphical Games
**Plain Summary:** Play-once graphical games always have a pure stationary Nash equilibrium guaranteed

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2503.17387)
- **Original Paper / Trial:** [Primary Paper (arXiv:2503.17387)](https://arxiv.org/abs/2503.17387)

- **Earlier Approaches & Context:** For games with more than two players, strategic interactions across multiple decision points per player create situations where no stationary strategy profile is stable. Explicit counterexamples exist for three and four players where players controlling multiple positions use off-path decisions to sustain non-equilibrium outcomes.
- **What This Study Found:** In this study, the authors report that play-once deterministic graphical games always have a pure stationary Nash equilibrium. The key reason is that each player's single decision point eliminates off-path threats that previously destabilized equilibria.
- **Tested Setting & Boundaries:** The results hold in a finite combinatorial regime on directed graphs with arbitrary finite numbers of players, positions, and terminals. There is no asymptotic or continuous parameter involved.
- **Reading Within Scope:** These findings apply to play-once deterministic graphical games on finite directed graphs with any finite number of players, positions, and terminals. The guarantee of a pure stationary Nash equilibrium holds specifically in the play-once setting where each player makes a single decision.

---

<a id="arxiv-251020606"></a>
## Strategic Costs of Perceived Bias in Fair Selection
**Plain Summary:** Perceived value differences alone can reproduce selection disparities through effort gaps

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2510.20606)
- **Original Paper / Trial:** [Primary Paper (arXiv:2510.20606)](https://arxiv.org/abs/2510.20606)

- **Earlier Approaches & Context:** Statistical discrimination models generate disparities through imperfect and group-dependent beliefs about identical underlying abilities. These models assume noisy institutional information, making it impossible to isolate perception-driven effort gaps from belief-driven discrimination.
- **What This Study Found:** In this study, the authors report that when groups differ in perceived post-selection value, rational effort gaps propagate backward through fair selection to reproduce disparities. The mechanism operates through strategic effort responses rather than through noisy or biased beliefs.
- **Tested Setting & Boundaries:** The analysis uses a large-population asymptotic regime with finite-population convergence guarantees. It examines a static single-stage contest with perfect institutional information, so all results hold without any informational noise.
- **Reading Within Scope:** These findings apply to fair selection settings where groups may hold different perceptions of post-selection value. The results hold in large-population contests with a single stage and full institutional transparency.

---

<a id="arxiv-251111157"></a>
## Peer Selection with Friends and Enemies
**Plain Summary:** Routing selection through impartial neighbors ensures truthful reporting and efficiency

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2511.11157)
- **Original Paper / Trial:** [Primary Paper (arXiv:2511.11157)](https://arxiv.org/abs/2511.11157)

- **Earlier Approaches & Context:** Earlier approximately efficient stochastic mechanisms assumed agents care only about their own selection probability. These mechanisms cannot handle lexicographic social preferences where agents also weigh whether friends or enemies are selected.
- **What This Study Found:** In this study, the authors report that routing all selection probability through agents' impartial neighbors—those with no stake in the outcome—makes truthful reporting a dominant strategy and guarantees efficiency. This design works even when agents hold social preferences over others' outcomes.
- **Tested Setting & Boundaries:** The mechanism is a finite-agent combinatorial design with social preferences. It holds for any number of agents at least two, with no asymptotic or large-market regime required.
- **Reading Within Scope:** These findings apply to peer selection settings where agents have social preferences about who else is chosen. The mechanism works in any finite group and does not require large-market assumptions.

---

<a id="arxiv-251119828"></a>
## Expectation-enforcing strategies for repeated games
**Plain Summary:** Simple reactive learning strategies achieve everything extra memory could in repeated games

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2511.19828)
- **Original Paper / Trial:** [Primary Paper (arXiv:2511.19828)](https://arxiv.org/abs/2511.19828)

- **Earlier Approaches & Context:** The standard method for discovering zero-determinant strategies relied on studying transition probabilities of memory-one strategies. This technique becomes prohibitive when dealing with strategies of broader cognitive complexity, including longer memory, richer action spaces, or non-affine constraints.
- **What This Study Found:** In this study, the authors report that any payoff relationship enforceable in a discounted repeated game can already be achieved by a simple two-point reactive learning strategy. Extra memory adds no additional power beyond what this simple strategy provides.
- **Tested Setting & Boundaries:** The analysis covers finite-action discounted repeated games with a discount factor in the open interval from zero to one. It allows arbitrary constraint functions and strategies of unbounded memory depth.
- **Reading Within Scope:** These findings apply to finite-action discounted repeated games where players may use strategies of any memory depth. The result holds for arbitrary constraint functions on payoffs.

---

<a id="arxiv-251219405"></a>
## Three Tiers and Thresholds: Incentives in Private Market Investing
**Plain Summary:** Three-tier contract with aligned recommendation-outcome pairs induces due diligence and honesty

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2512.19405)
- **Original Paper / Trial:** [Primary Paper (arXiv:2512.19405)](https://arxiv.org/abs/2512.19405)

- **Earlier Approaches & Context:** Prior elicitation work focused on maximizing forecast accuracy subject to a budget constraint rather than maximizing the principal's expected profit net of payments. This approach ignored the critical trade-off that higher accuracy increases expected commission payments and may reduce net profit.
- **What This Study Found:** In this study, the authors report that a three-tier contract paying only on aligned recommendation-outcome pairs suffices to induce costly due diligence and truthful reporting. Under symmetry and the monotone likelihood ratio property, this contract collapses to a simple threshold rule.
- **Tested Setting & Boundaries:** The sufficiency result for the three-tier contract holds for general distributions with finite return support and two states. The threshold simplification requires symmetric distributions satisfying the monotone likelihood ratio property.
- **Reading Within Scope:** These findings apply to private market investing settings where a principal contracts with an advisor who conducts due diligence. The three-tier contract works under general return distributions, while the simpler threshold form requires symmetry.

---

<a id="arxiv-260209490"></a>
## Robust Trust
**Plain Summary:** Optimal policy for consulting a potentially misaligned adviser is a trust-region clipping strategy

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2602.09490)
- **Original Paper / Trial:** [Primary Paper (arXiv:2602.09490)](https://arxiv.org/abs/2602.09490)

- **Earlier Approaches & Context:** Bayesian-persuasion models require commitment to a specific information structure, which does not fit the setting of an adversarial adviser whose behavior is unconstrained. Classical cheap-talk models assume a sender with a known persistent bias, which also fails to capture unconstrained adversarial behavior.
- **What This Study Found:** In this study, the authors report that the robustly optimal policy for an agent consulting a potentially misaligned adviser is always a trust-region strategy that clips extreme reports to a compact boundary set. In the binary-state case, this yields a sharp phase transition at one half.
- **Tested Setting & Boundaries:** The analysis uses a finite state space with a fixed prior distribution. Results sharpen under regularity conditions where each interior posterior has a unique optimal action.
- **Reading Within Scope:** These findings apply to settings where an agent must decide whether to trust a potentially misaligned adviser's reports. The robust policy holds over a finite state space and does not require knowing the adviser's exact bias.

---

<a id="arxiv-260212224"></a>
## Two-Sided Time-Independent Regret for Matching Markets with Limited Interviews
**Plain Summary:** Alternating commit phases achieve low regret in matching with limited interviews

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2602.12224)
- **Original Paper / Trial:** [Primary Paper (arXiv:2602.12224)](https://arxiv.org/abs/2602.12224)

- **Earlier Approaches & Context:** Under richer feedback that reveals hiring updates, agents can independently adapt their strategies because they observe exactly when firms change their matches. However, this feedback structure is unavailable in the vacancy-only setting, making independent adaptation impossible.
- **What This Study Found:** In this study, the authors report that alternating independent commit phases with synchronized distributed update phases, triggered by vacancy signals, achieves sublinear regret under vacancy-only feedback. The regret bound scales polynomially in the number of agents and firms, and inversely with the square of the minimum reducibility gap.
- **Tested Setting & Boundaries:** The tested setting involves finite agents and firms operating in reducible markets. The regret bound scales polynomially in the number of agents and firms, and inversely with the square of the minimum reducibility gap.
- **Reading Within Scope:** These findings apply to matching markets where agents and firms receive only vacancy-based feedback rather than full hiring updates. The results hold in finite markets with a reducibility structure.

---

<a id="arxiv-260416973"></a>
## Decomposition Envy-Freeness in Random Assignment
**Plain Summary:** Fair assignment matrices can decompose into lotteries with bounded envy probability

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2604.16973)
- **Original Paper / Trial:** [Primary Paper (arXiv:2604.16973)](https://arxiv.org/abs/2604.16973)

- **Earlier Approaches & Context:** The standard framework declared that two probability distributions over deterministic assignments yielding the same bistochastic matrix would not be distinguished. No one investigated whether a fair decomposition even exists for a given fair assignment matrix.
- **What This Study Found:** In this study, the authors report that a fair assignment matrix can decompose into deterministic lotteries where envy probability reaches two-thirds. However, a symmetric construction guarantees envy probability at most one-half for up to three agents or two preference types.
- **Tested Setting & Boundaries:** The tested setting covers finite random assignment problems with small agent counts of up to three agents or restricted preference diversity of at most two types. The general case of four or more agents with three or more preference types remains open.
- **Reading Within Scope:** These findings apply to random assignment problems with a small number of agents or limited preference diversity. The general case with larger numbers of agents and preference types has not yet been resolved.

---

<a id="arxiv-260522865"></a>
## Multi-Dimensional Matching in Market Design
**Plain Summary:** Single projection collapses multi-dimensional matching into near-linear-time sort

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2605.22865)
- **Original Paper / Trial:** [Primary Paper (arXiv:2605.22865)](https://arxiv.org/abs/2605.22865)

- **Earlier Approaches & Context:** A foundational impossibility result indicates no mechanism can simultaneously achieve exact efficiency, exact truthfulness, and exact symmetry with cardinal utilities. This forces any tractable mechanism to relax at least one property.
- **What This Study Found:** In this study, the authors report that a single projection collapses multi-dimensional matching into a one-dimensional sort solvable in near-linear time while approximately maximizing Nash Social Welfare. The approximation guarantee tightens as the ratio of the leading to the second singular value grows large.
- **Tested Setting & Boundaries:** The tested setting involves finite markets with agents and objects in a multi-dimensional feature space. The approximation guarantee tightens as the ratio of the leading to the second singular value grows large.
- **Reading Within Scope:** These findings apply to market design settings where agents and objects are characterized by multi-dimensional features. The quality of the approximation depends on how well-separated the dominant feature direction is.

---

<a id="arxiv-260531072"></a>
## Comparing Market Mechanism Efficiencies
**Plain Summary:** Opaque order books eliminate strategic timing games and improve welfare

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2605.31072)
- **Original Paper / Trial:** [Primary Paper (arXiv:2605.31072)](https://arxiv.org/abs/2605.31072)

- **Earlier Approaches & Context:** Earlier results on queue mechanisms applied to single-sided queues with no market-order escape valve, so forced waiting appeared beneficial. In a two-sided financial market, high-cost traders bypass the queue entirely via market orders, making forced waiting a pure welfare cost.
- **What This Study Found:** In this study, the authors report that making the order book opaque eliminates strategic timing games, reducing socially wasteful waiting costs. Dark pools dominate both lit exchanges and batch auctions on welfare under the tested conditions.
- **Tested Setting & Boundaries:** The tested setting involves moderate arrival rates, bounded valuation dispersion, and bounded reporting delay in the dark pool. This is a regime where adverse selection is present but not overwhelming and queue congestion is non-trivial.
- **Reading Within Scope:** These findings apply to two-sided financial markets with moderate order arrival rates and bounded valuation dispersion. The regime assumes adverse selection is present but not overwhelming.

---

<a id="arxiv-260627653"></a>
## Characterisation of reactive Nash equilibria in repeated additive games
**Plain Summary:** Reactive equilibria in repeated games characterized by purely linear conditions

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2606.27653)
- **Original Paper / Trial:** [Primary Paper (arXiv:2606.27653)](https://arxiv.org/abs/2606.27653)

- **Earlier Approaches & Context:** Verifying whether a strategy is a Nash equilibrium requires computing the self-payoff, which demands the stationary distribution of a transition matrix whose size scales combinatorially with the number of actions. This computation becomes intractable beyond two-action games.
- **What This Study Found:** In this study, the authors report that every symmetric reactive Nash equilibrium in repeated additive games is indexed by a non-empty action subset whose defining conditions are purely linear. This eliminates all matrix computations from the verification process.
- **Tested Setting & Boundaries:** The tested setting covers finite action sets of arbitrary size in infinitely repeated games with a discount factor approaching one. The characterisation is exact and non-asymptotic, holding for any finite action set.
- **Reading Within Scope:** These findings apply to infinitely repeated additive games with finite action sets of any size. The characterisation is exact rather than asymptotic, covering all finite action sets.

---

<a id="arxiv-260715452"></a>
## All Games Have Equilibria
**Plain Summary:** Every game has a Nash equilibrium under finitely additive mixed strategies

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2607.15452)
- **Original Paper / Trial:** [Primary Paper (arXiv:2607.15452)](https://arxiv.org/abs/2607.15452)

- **Earlier Approaches & Context:** Prior approaches relaxed compactness by imposing boundary conditions on utilities, but those conditions were themselves absolutely necessary, merely shifting the hard constraint. Restricting attention to games with well-behaved discontinuities also left many games uncovered.
- **What This Study Found:** In this study, the authors report that when mixed strategies are taken to be finitely additive probabilities defined on all subsets, every game possesses a Nash equilibrium. This holds regardless of how many players there are or how discontinuous the payoffs may be.
- **Tested Setting & Boundaries:** The result is tested in a fully general regime with no restrictions on player-set cardinality, action-set structure, or payoff continuity. It encompasses finite, countably infinite, and uncountably infinite games alike.
- **Reading Within Scope:** These findings apply to the broad domain of game theory, covering any strategic interaction regardless of the number of players or the structure of available actions. The result does not depend on continuity assumptions or compactness conditions that earlier frameworks required.

---

<a id="arxiv-260801515"></a>
## The Set of Correlated Equilibrium Payoffs for a Fixed Information Structure Need Not Be Closed
**Plain Summary:** Correlated-equilibrium payoff sets can fail to be closed under fixed information

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2608.01515)
- **Original Paper / Trial:** [Primary Paper (arXiv:2608.01515)](https://arxiv.org/abs/2608.01515)

- **Earlier Approaches & Context:** Prior positive closedness results applied only to structures where correlation is generated by a product of independent devices assigned to coalitions, a strictly narrower class. Those frameworks did not account for structures where players observe separate correlated sources of information.
- **What This Study Found:** In this study, the authors report that in a fixed information structure, achievable correlated-equilibrium payoffs can approach a boundary that no strategy profile actually attains, so the set is not closed. This phenomenon is specific to the fixed-information formulation.
- **Tested Setting & Boundaries:** The result is demonstrated in finite games with general information structures that may be non-partitional and non-atomic. The phenomenon does not arise in the canonical mediator formulation or in partitional structures.
- **Reading Within Scope:** These findings apply to the domain of game theory, specifically to formulations where players' information structures are fixed rather than mediated. The non-closedness phenomenon is confined to the fixed-information setting and does not extend to the standard mediator-based approach.

---

<a id="arxiv-260905318"></a>
## Optimal Rates for Agentic Networked Information Aggregation
**Plain Summary:** Optimal error rates for networked agents passing predictions along a path

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2609.05318)
- **Original Paper / Trial:** [Primary Paper (arXiv:2609.05318)](https://arxiv.org/abs/2609.05318)

- **Earlier Approaches & Context:** The original pigeonhole argument bounded the total error drop over the entire path by a constant, depending only on coefficient norm and feature second moment. Pigeonhole then found a block with a small drop, but the resulting bound was loose.
- **What This Study Found:** In this study, the authors report that in a networked linear-regression pipeline where each agent sees only a subset of features and passes its prediction forward, the excess mean squared error on a covered path of depth D is constant for D below a threshold. For depths at or above that threshold, the error decays polynomially.
- **Tested Setting & Boundaries:** The analysis is asymptotic in path depth relative to coverage, with two regimes identified. The lower-bound construction for the polynomial-decay regime requires the feature distribution to depend on depth.
- **Reading Within Scope:** These findings apply to distributed statistical learning settings where agents are arranged in a network and each observes only a partial set of features. The results characterize the fundamental limits of information aggregation in such sequential pipelines.

---

<a id="arxiv-260910759"></a>
## Where Should Society Draw the Line? A Social Choice Approach to Collective Consent
**Plain Summary:** Three blocking principles yield a defensible set of collectively consented options

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2609.10759)
- **Original Paper / Trial:** [Primary Paper (arXiv:2609.10759)](https://arxiv.org/abs/2609.10759)

- **Earlier Approaches & Context:** Applying Moulin's unmodified proportional veto core directly to the consent setting produces degenerate outcomes where almost all candidates are approved by almost all voters, yet the only chosen candidate receives near-unanimous approval. Satisfying a single blocking principle in isolation was insufficient.
- **What This Study Found:** In this study, the authors report that society can derive a defensible set of collectively consented options by enforcing three independent blocking principles: sufficient support, minority protection, and dominance by more favorable options. Each principle is implemented by a canonical solution concept.
- **Tested Setting & Boundaries:** The framework is tested with finite electorates, continuous utility functions, and well-behaved convex candidate spaces. No asymptotic or large-sample regime is assumed.
- **Reading Within Scope:** These findings apply to social-choice and collective-decision-making settings where a society needs to identify options that command broad consent. The framework operates under finite-population assumptions without requiring large-sample approximations.

---

<a id="arxiv-261121262"></a>
## Strategic Repayment and Latent Fragility in Financial Networks: Why Banks Delay Payments They Can Make
**Plain Summary:** Banks rationally withhold payments they can afford, creating self-reinforcing fragility

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2611.21262)
- **Original Paper / Trial:** [Primary Paper (arXiv:2611.21262)](https://arxiv.org/abs/2611.21262)

- **Earlier Approaches & Context:** The proportional-clearing framework treats repayment as purely mechanical, with each bank paying as much as resources allow, so it cannot capture deliberate strategic withholding. Payment-timing incentive models and precautionary reserve models existed separately but were not connected.
- **What This Study Found:** In this study, the authors report that a bank can rationally withhold cash it can afford to pay because missed incoming receipts raise its precautionary reserve target. This creates a self-reinforcing cycle where reduced outgoing payments cause further missed receipts and even higher reserve targets.
- **Tested Setting & Boundaries:** The analysis uses finite interbank networks with fixed bilateral liabilities and opening cash. The regime spans from subcritical conditions with a unique equilibrium to supercritical conditions where multiple equilibria arise.
- **Reading Within Scope:** These findings apply to the domain of interbank financial networks where banks hold bilateral payment obligations. The results show that latent fragility can emerge even when individual banks hold sufficient cash, depending on network structure and propagation conditions.

---

<a id="arxiv-261200556"></a>
## Computing Fair and Efficient Indivisible Chore Allocations with Bounded Surplus
**Plain Summary:** Fair chore-splitting method works efficiently when chores barely outnumber people

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=ARXIV-2612.00556)
- **Original Paper / Trial:** [Primary Paper (arXiv:2612.00556)](https://arxiv.org/abs/2612.00556)

- **Earlier Approaches & Context:** Prior positive results for fair chore allocation were limited to highly restricted instances such as bivalued chore instances, three agents, or at most two disutility functions. The general additive-chores case with an arbitrary number of agents and chores remained completely unresolved.
- **What This Study Found:** In this study, the authors report a polynomial-time method that enumerates heavy-agent core subsets and solves a minimum-cost matching problem. This approach yields allocations satisfying both weighted-envy-freeness up to one chore and fractional Pareto-optimality.
- **Tested Setting & Boundaries:** The method operates in a regime where the number of chores exceeds the number of agents by at most a fixed constant, with both quantities part of the input. The surplus between chores and agents is bounded by this constant, keeping the problem tractable.
- **Reading Within Scope:** These findings apply to indivisible chore-division problems where the number of tasks is close to the number of participants. The polynomial-time guarantee holds specifically within the bounded-surplus regime described by the authors.

---

<a id="pmc-10907317"></a>
## A Turing test of whether AI chatbots are behaviorally similar to humans
**Plain Summary:** AI chatbot matches human behavior in economic games across large sample

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-10907317)
- **Original Paper / Trial:** [Primary Paper (PMC10907317)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10907317/)

- **Earlier Approaches & Context:** Existing assessments of artificial intelligence focused on whether it could produce human-looking language or pass academic tests. These language-based benchmarks cannot capture behavioral tendencies like trust, reciprocity, or risk-aversion that are central to strategic interactions.
- **What This Study Found:** In this study, the authors report that Chatgpt-4's choices in classic economic games are statistically indistinguishable from random humans across 108,000 subjects. The chatbot passed a formal behavioral Turing test, with 30 repetitions per role providing within-subject estimates against human between-subject variation.
- **Tested Setting & Boundaries:** The study used a large-sample regime with tens of thousands of human subjects per game, enabling distributional comparisons at fine granularity. The chatbot's 30 repetitions per role allowed within-subject estimates to be compared against between-subject human variation.
- **Reading Within Scope:** These findings apply to the domain of strategic economic decision-making in classic laboratory-style games. The behavioral similarity demonstrated here pertains to choices in structured economic interactions rather than all forms of human behavior.

---

<a id="pmc-10990119"></a>
## Policies, projections, and the social cost of carbon: Results from the DICE-2023 model

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-10990119)
- **Original Paper / Trial:** [Primary Paper (PMC10990119)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10990119/)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="pmc-11446829"></a>
## Climate damage projections beyond annual temperature
**Plain Summary:** Temperature extremes raise marginal climate damage estimates beyond prior figures

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-11446829)
- **Original Paper / Trial:** [Primary Paper (PMC11446829)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11446829/)

- **Earlier Approaches & Context:** When the temperature dose-response function was estimated controlling only for annual precipitation, the temperature coefficient absorbed effects that actually belonged to temperature variability and other omitted indicators. This made the marginal gross-domestic-product impact of a 1 degree Celsius temperature rise appear smaller than it truly is.
- **What This Study Found:** In this study, the authors report that controlling for temperature variability and extremes in the dose-response function reveals that the marginal gross-domestic-product impact of a 1 degree Celsius temperature rise is more than 0.5 percentage points higher than previously estimated. The analysis uses subnational panel regressions with administrative level 1 spatial units.
- **Tested Setting & Boundaries:** The study uses a subnational panel regression regime with administrative level 1 spatial units and historical observational data calibrated against Era5 reanalysis. Forward projections are made under three warming pathways up to 3 degrees Celsius and beyond.
- **Reading Within Scope:** These findings apply to subnational economic impact estimates of climate warming. The dose-response results are relevant to projections under various shared socioeconomic pathways at regional scales.

---

<a id="pmc-12408384"></a>
## A prudent planetary limit for geologic carbon storage
**Plain Summary:** Precautionary spatial exclusions shrink carbon storage potential dramatically

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-12408384)
- **Original Paper / Trial:** [Primary Paper (PMC12408384)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12408384/)

- **Earlier Approaches & Context:** Prior estimates focused exclusively on physical pore volume and seal integrity of sedimentary basins. They ignored the full suite of risk factors such as seismic reactivation, groundwater contamination near population centers, biodiversity protections, and unresolved transboundary legal status.
- **What This Study Found:** In this study, the authors report that stacking precautionary spatial exclusion layers on the global sedimentary-basin map collapses the technically vast 11,800 gigatonnes of carbon dioxide storage potential to a prudent planetary limit of about 1,460 gigatonnes. The analysis operates at a planetary scale across multiple basins.
- **Tested Setting & Boundaries:** The analysis is a static spatial assessment at decadal-to-centennial time horizons across multiple sedimentary basins worldwide. It does not include dynamic injection-rate or flow-simulation modeling.
- **Reading Within Scope:** These findings apply to planetary-scale assessments of geologic carbon sequestration capacity. The prudent limit reflects spatial risk exclusions rather than dynamic injection or flow considerations.

---

<a id="pmc-12930514"></a>
## A conceptual health economic modelling framework to assess the cost-effectiveness of molecular target–driven treatment regimens in oncology
**Plain Summary:** Modular survival model enables cost-effectiveness assessment across tumour types sharing a biomarker

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-12930514)
- **Original Paper / Trial:** [Primary Paper (PMC12930514)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12930514/)

- **Earlier Approaches & Context:** A single pooled overall survival and progression-free survival curve implicitly assumes homogeneity in treatment effect, disease trajectory, and healthcare resource use across all cancer sites. That assumption rarely holds when standard of care, prognosis, and post-progression pathways vary substantially between tumour types.
- **What This Study Found:** In this study, the authors report a modular partitioned survival model with epidemiological weighting of costs and quality-adjusted life years, enabling pooled yet disaggregable cost-effectiveness assessment across tumour types sharing a biomarker. The framework avoids incremental cost-effectiveness ratios and instead weights costs and quality-adjusted life years by epidemiological parameters.
- **Tested Setting & Boundaries:** The tested setting is multi-site oncology health economic evaluation under limited and heterogeneous evidence, where individual subgroup sample sizes are small and long-term outcome data are sparse. The biomarker-positive population spans multiple tumour types with varying prognosis.
- **Reading Within Scope:** These findings apply to oncology health economic evaluations where a biomarker-positive population spans multiple tumour types and evidence is heterogeneous across subgroups. The modular framework is designed for settings where individual subgroup data are limited.

---

<a id="pmc-2741335"></a>
## Gaussian Predictive Process Models for Large Spatial Data Sets
**Plain Summary:** Knot-based projection reduces spatial Gaussian process computation while preserving interpolation accuracy

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-2741335)
- **Original Paper / Trial:** [Primary Paper (PMC2741335)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2741335/)

- **Earlier Approaches & Context:** Markov random field methods replace the random-field model entirely, losing the flexibility of the original continuous spatial process specification. Gaussian kernel convolution approaches can only represent Gaussian processes with Gaussian covariance functions, limiting the class of stationary processes they can handle.
- **What This Study Found:** In this study, the authors report a predictive process that projects a full spatial Gaussian process onto a smaller set of knots via conditional expectation, reducing every matrix operation from cubic to a function of the number of knots. The method preserves exact interpolation at knot locations.
- **Tested Setting & Boundaries:** The tested setting involves large spatial data sets with observations in the thousands to hundreds of thousands, using a number of knots much smaller than the full data set. The approach operates under a hierarchical Bayesian model requiring repeated likelihood evaluations inside Markov chain Monte Carlo sampling.
- **Reading Within Scope:** These findings apply to large spatial data sets where the number of observations is very large relative to the number of knots used. The method is suited to hierarchical Bayesian models that require repeated likelihood evaluations.

---

<a id="pmc-2865163"></a>
## Who Benefits Most from College? Evidence for Negative Selection in Heterogeneous Economic Returns to Higher Education
**Plain Summary:** People least likely to attend college benefit most from completing higher education

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-2865163)
- **Original Paper / Trial:** [Primary Paper (PMC2865163)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2865163/)

- **Earlier Approaches & Context:** Standard ordinary least squares regression of earnings on college completion assumes a homogeneous treatment effect. Once treatment-effect heterogeneity is allowed, the ordinary least squares estimate becomes a weighted average of individual effects with no clear sign on the bias, making it impossible to determine whether the estimate is upward or downward biased.
- **What This Study Found:** In this study, the authors report evidence for negative selection in heterogeneous economic returns to higher education, finding that people least likely to attend college benefit the most from completing college. For these individuals, the economic incentive dominates the decision and the labor-market penalty without a degree is greatest.
- **Tested Setting & Boundaries:** The tested setting uses observational panel data with rich but finite covariates from moderate-to-large cohorts, including the National Longitudinal Survey of Youth and the Wisconsin Longitudinal Study. Multiple life-course earnings windows are examined, and direct conditioning on all covariates is infeasible due to dimensionality.
- **Reading Within Scope:** These findings apply to understanding heterogeneous economic returns to higher education in populations where college attendance decisions vary by background. The results speak to settings where direct conditioning on all covariates is infeasible due to dimensionality.

---

<a id="pmc-2888178"></a>
## Specification and estimation of spatial autoregressive models with autoregressive and heteroskedastic disturbances
**Plain Summary:** Generalized method-of-moments estimator handles heteroskedastic disturbances in spatial autoregressive models

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-2888178)
- **Original Paper / Trial:** [Primary Paper (PMC2888178)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2888178/)

- **Earlier Approaches & Context:** The original generalized method-of-moments estimator was derived only under homoskedastic innovations, and restricting the spatial parameter to the conventional interval can force the spatial weights matrix to be row-normalized to guarantee invertibility. That rescaling procedure has no corresponding adjustment of the spatial parameter and can lead to a misspecified model.
- **What This Study Found:** In this study, the authors report a generalized method-of-moments estimator for the spatial disturbance parameter in spatial autoregressive models with autoregressive and heteroskedastic disturbances. This estimator remains consistent and asymptotically normal even when innovations are heteroskedastic, which prior estimators could not achieve.
- **Tested Setting & Boundaries:** The tested setting involves a large cross-sectional sample with fixed-order spatial lags and no time dimension. Heteroskedastic innovations are permitted, and the spatial disturbance parameter is not restricted to the conventional interval.
- **Reading Within Scope:** These findings apply to cross-sectional spatial autoregressive models with autoregressive and heteroskedastic disturbances. The estimator is designed for large samples without a time dimension.

---

<a id="pmc-3220807"></a>
## Development and preliminary testing of the new five-level version of EQ-5D (EQ-5D-5L)
**Plain Summary:** Anchoring new severity labels at scale centiles expands three-level health instrument to five levels

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-3220807)
- **Original Paper / Trial:** [Primary Paper (PMC3220807)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3220807/)

- **Earlier Approaches & Context:** Simply inserting additional severity words risked producing semantically ambiguous, culturally inconsistent, or psychometrically poorly distributed gradations. There was no quantitative method to map candidate labels onto a severity continuum, leaving selection subjective.
- **What This Study Found:** In this study, the authors report anchoring new severity labels at the 25th, 50th, and 75th centiles of a visual analog scale, expanding a three-level health instrument to five levels while preserving its validated five-dimension architecture. The new version is called the five-level version of the Euroqol five-dimension instrument.
- **Tested Setting & Boundaries:** The tested setting is a small-sample psychometric regime with response scaling samples of 40 participants in the United Kingdom and 37 in Spain, plus focus groups of 67 total participants. There was over-representation of higher education levels relative to general population benchmarks.
- **Reading Within Scope:** These findings apply to the development and preliminary testing of a five-level version of a three-level health status instrument. The evidence base is limited by small sample sizes and over-representation of higher education levels.

---

<a id="pmc-3366552"></a>
## Introduction to Multifractal Detrended Fluctuation Analysis in Matlab
**Plain Summary:** Multifractal analysis separates signal types that look identical by global measures

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-3366552)
- **Original Paper / Trial:** [Primary Paper (PMC3366552)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3366552/)

- **Earlier Approaches & Context:** Root-mean-square captures only the average amplitude of fluctuation and is sensitive solely to differences in magnitude, not to differences in the organization of variation across time. White noise, monofractal, and multifractal series with identical root-mean-square equal to 1 are completely indistinguishable by this measure alone.
- **What This Study Found:** In this study, the authors report that computing local fluctuation root-mean-square within detrended segments at multiple scales and weighting those values by different q-order statistical moments can separate monofractal from multifractal signals. This approach reveals structural differences that share the same global root-mean-square and Hurst exponent.
- **Tested Setting & Boundaries:** The method was tested on finite-length discrete time series, typically 8000 samples, analyzed across multiple scales from roughly 16 to 1024 samples per segment. The approach assumes the power-law scaling regime where scale-invariant fractal structure holds.
- **Reading Within Scope:** These findings apply to the analysis of finite-length discrete time series in the power-law scaling regime where scale-invariant structure holds. They are relevant for distinguishing signal types in settings where global summary statistics alone are insufficient.

---

<a id="pmc-3635219"></a>
## Quantifying Trading Behavior in Financial Markets Using Google Trends
**Plain Summary:** Google search spikes for finance terms predict market drops and contrarian profits

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-3635219)
- **Original Paper / Trial:** [Primary Paper (PMC3635219)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3635219/)

- **Earlier Approaches & Context:** Google Trends search volume changed slightly over time due to Google's extraction procedure, making raw data too noisy to define a clean trading rule. Without first averaging over multiple independent data requests to stabilize the signal, the raw series could not support a reliable strategy.
- **What This Study Found:** In this study, the authors report that Google search volumes for finance-related terms spike before stock market drops. A contrarian trading rule based on those stabilized search-volume spikes nearly doubled returns compared to a buy-and-hold strategy.
- **Tested Setting & Boundaries:** The analysis used weekly-frequency U.S. equity market data from January 2004 to February 2011. This period covered the global financial crisis and its aftermath, a regime with high volatility and strong investor sentiment swings.
- **Reading Within Scope:** These findings apply to weekly-frequency U.S. equity market data during periods of high volatility and strong investor sentiment swings. The results are tied to the specific regime covering the global financial crisis and its aftermath.

---

<a id="pmc-3740999"></a>
## Inequality in Landownership, the Emergence of Human-Capital Promoting Institutions, and the Great Divergence
**Plain Summary:** Landownership inequality blocked education-promoting institutions and drove divergence

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-3740999)
- **Original Paper / Trial:** [Primary Paper (PMC3740999)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3740999/)

- **Earlier Approaches & Context:** Geography was treated as the root cause of divergence, but it could not pinpoint the specific political-economic mechanism by which the structure of asset ownership determined whether growth-enhancing education policies would be adopted. The causal channel linking geography to institutional outcomes remained unidentifiable.
- **What This Study Found:** In this study, the authors report that inequality in landownership blocks human-capital-promoting institutions because concentrated landowners' private returns fall when education raises industrial wages. This dynamic amplified their political power to veto efficient education taxation, contributing to the Great Divergence.
- **Tested Setting & Boundaries:** The analysis used an overlapping-generations general equilibrium model with two sectors and three groups. Comparative statics were conducted in land concentration and land share, calibrated to early-20th-century U.S. state-level data during the high-school movement.
- **Reading Within Scope:** These findings apply to settings with overlapping generations, multiple sectors, and distinct social groups where landownership concentration shapes political power. The calibration draws on early-20th-century U.S. state-level data during the high-school movement.

---

<a id="pmc-3849639"></a>
## BitCoin meets Google Trends and Wikipedia: Quantifying the relationship between phenomena of the Internet era
**Plain Summary:** Splitting search interest reveals bidirectional feedback between attention and Bitcoin prices

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-3849639)
- **Original Paper / Trial:** [Primary Paper (PMC3849639)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3849639/)

- **Earlier Approaches & Context:** Standard economic pricing models require macroeconomic fundamentals such as gross domestic product, interest rates, or inflation, none of which exist for a currency detached from any real economy. This made it impossible to anchor Bitcoin's price through standard valuation frameworks.
- **What This Study Found:** In this study, the authors report that splitting search interest by whether prices are above or below their moving average reveals a bidirectional feedback loop between attention and Bitcoin prices. This feedback relationship is invisible when the data is left undecomposed.
- **Tested Setting & Boundaries:** The analysis covered a single speculative market episode from May 2011 to June 2013, using daily and weekly frequency data. Results are regime-specific to a highly speculative, fundamentally unanchored digital currency market.
- **Reading Within Scope:** These findings apply to highly speculative, fundamentally unanchored digital currency markets during the specific episode studied. They should not be generalized to currencies backed by real economic fundamentals.

---

<a id="pmc-4373154"></a>
## Does Hospital Competition Save Lives? Evidence from the English NHS Patient Choice Reforms
**Plain Summary:** Hospital competition under fixed prices saves lives where geography permits choice

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-4373154)
- **Original Paper / Trial:** [Primary Paper (PMC4373154)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4373154/)

- **Earlier Approaches & Context:** Measures of market structure based on actual patient flows could be correlated with unobserved hospital quality. Measures based on geographic counts could be spuriously correlated with urban population density, making it impossible to separate whether competition caused quality improvements.
- **What This Study Found:** In this study, the authors report that hospital competition under fixed prices saves lives, but only where geography actually permits patients to choose among multiple providers. The analysis used a continuous treatment intensity measure rather than a simple binary assignment.
- **Tested Setting & Boundaries:** The analysis used a panel of English National Health Service hospital markets observed quarterly from 2002 to 2008, with a structural break at mid-2006. It employed a continuous competition index rather than binary assignment, with market-level aggregation and general-practice-level clustering.
- **Reading Within Scope:** These findings apply to English National Health Service hospital markets where patient choice reforms were in effect. The results depend on geography permitting patients to choose among multiple providers and may not generalize to systems without fixed prices or patient choice.

---

<a id="pmc-4398561"></a>
## What Are the Main Drivers of the Bitcoin Price? Evidence from Wavelet Coherence Analysis
**Plain Summary:** Bitcoin price drivers shift over time and frequency, not fixed

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-4398561)
- **Original Paper / Trial:** [Primary Paper (PMC4398561)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4398561/)

- **Earlier Approaches & Context:** Standard Pearson or Spearman correlation over the full sample period produces a single static number that conflates fundamentally different regimes. Relationships between Bitcoin price and candidate drivers flip direction over time, so a single average correlation is misleading.
- **What This Study Found:** In this study, the authors report that speculative search interest and Chinese market contagion are dominant drivers of Bitcoin price at specific time-frequency scales. Fundamental variables like transaction usage play a secondary role compared to these speculative and contagion channels.
- **Tested Setting & Boundaries:** The analysis used a finite daily sample from September 2011 to February 2014, covering approximately 900 observations. Multi-scale resolution was applied, examining periods from roughly 2-day to 128-day cycles, with non-stationary and regime-shifting financial time series.
- **Reading Within Scope:** These findings apply to the Bitcoin market during the specific period studied, using wavelet coherence to detect time-varying relationships. The dominance of speculative and contagion channels over fundamental usage metrics is a feature of this particular sample and analytical framework.

---

<a id="pmc-4692283"></a>
## The Environment and Directed Technical Change
**Plain Summary:** Temporary clean-research subsidies can permanently redirect innovation away from dirty technology

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-4692283)
- **Original Paper / Trial:** [Primary Paper (PMC4692283)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4692283/)

- **Earlier Approaches & Context:** The Nordhaus answer assumed modest gradual interventions suffice but lacked a model of directed technical change to explain why different policy prescriptions arise. The Stern answer called for permanent extensive intervention but could not identify the structural conditions determining when such intervention is needed.
- **What This Study Found:** In this study, the authors report that a temporary burst of clean-research subsidies can permanently redirect innovation away from dirty technologies and avert environmental disaster. This outcome holds only when clean and dirty inputs are sufficiently substitutable, with a critical regime boundary at a specific substitutability threshold.
- **Tested Setting & Boundaries:** The model operates in an endogenous growth regime with continuous innovation, using continuous time with exponential productivity growth and linear environmental dynamics. The critical regime boundary is defined by a specific substitutability threshold between clean and dirty inputs.
- **Reading Within Scope:** These findings apply to settings with endogenous growth and continuous innovation where directed technical change is possible. The result depends critically on the degree of substitutability between clean and dirty inputs, and does not hold universally across all economic structures.

---

<a id="pmc-4781395"></a>
## Methods for the estimation of the National Institute for Health and Care Excellence cost-effectiveness threshold
**Plain Summary:** Empirical method estimates the cost-effectiveness threshold by measuring displaced health care

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-4781395)
- **Original Paper / Trial:** [Primary Paper (PMC4781395)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4781395/)

- **Earlier Approaches & Context:** The National Institute for Health and Care Excellence needed an empirical estimate of the threshold rather than relying on theoretical willingness-to-pay values. Arbitrary conventions do not capture the actual health lost when resources are displaced to fund new technologies.
- **What This Study Found:** In this study, the authors report that the cost-effectiveness threshold equals the opportunity cost of displaced health care, measured empirically by regressing mortality on spending across Primary Care Trusts. This approach grounds the threshold in observable health outcomes rather than hypothetical valuations.
- **Tested Setting & Boundaries:** The analysis used a cross-sectional panel of English Primary Care Trusts with moderate sample size, operating under a fixed-budget regime with single-wave expenditure-outcome data. The method relies on cross-area variation in spending and health outcomes within a constrained budget setting.
- **Reading Within Scope:** These findings apply to health technology assessment within fixed-budget public health systems like the United Kingdom's National Health Service. The empirical approach to threshold estimation is relevant wherever opportunity costs of displaced care can be measured across comparable regions.

---

<a id="pmc-5243120"></a>
## Sources of Geographic Variation in Health Care: Evidence From Patient Migration*
**Plain Summary:** Patient migration shows about half of geographic utilization variation is supply-driven

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-5243120)
- **Original Paper / Trial:** [Primary Paper (PMC5243120)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5243120/)

- **Earlier Approaches & Context:** Regression of utilization on patient observables such as demographics, diagnosed conditions, and survey measures left unobservable patient characteristics completely unaccounted for. Preferences for aggressive care and unmeasured health severity were missed, so the estimated demand-side share was biased downward and the residual was wrongly attributed to supply.
- **What This Study Found:** In this study, the authors report that when patients move from a high-utilization city to a low-utilization city, their utilization drops by roughly half the gap. This finding indicates that about half of the geographic variation in health care utilization is supply-driven and about half is demand-driven.
- **Tested Setting & Boundaries:** The analysis used large-sample cross-sectional variation across United States regions with panel data on individual Medicare beneficiaries observed over a decade. Geographic price adjustments were used to convert spending into quantity measures, and the sample tracked individual movers across regions.
- **Reading Within Scope:** These findings apply to understanding geographic variation in health care utilization within the United States Medicare population. The migration-based approach identifies supply versus demand contributions in settings where patients relocate across regions with different utilization patterns.

---

<a id="pmc-5445941"></a>
## Optimal Financial Knowledge and Wealth Inequality
**Plain Summary:** Financial knowledge investment creates a self-reinforcing loop amplifying wealth inequality

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-5445941)
- **Original Paper / Trial:** [Primary Paper (PMC5445941)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5445941/)

- **Earlier Approaches & Context:** Adding portfolio choice among fully informed rational agents generates variation in portfolio composition but still does not produce wealth inequality on the order of what is observed. All agents face the same return distribution and the model lacks a mechanism to generate return differences endogenously.
- **What This Study Found:** In this study, the authors report that financial knowledge is an endogenous investment whose returns are complementary with the need to save. This complementarity creates a self-reinforcing loop that amplifies wealth inequality across education groups.
- **Tested Setting & Boundaries:** The model uses a stochastic general-equilibrium-free partial equilibrium life-cycle regime with 40 asset grid points and 25 knowledge grid points. It is calibrated to United States household data in 2004 Survey of Consumer Finances dollars, with a relative risk aversion parameter of 1.6.
- **Reading Within Scope:** These findings apply to understanding wealth inequality across education groups in settings where financial knowledge is an endogenous household investment. The self-reinforcing mechanism is relevant to economies where returns to financial literacy interact with saving behavior.

---

<a id="pmc-5954069"></a>
## German Value Set for the EQ-5D-5L
**Plain Summary:** New German method fills all 3,125 health-state values without logical contradictions

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-5954069)
- **Original Paper / Trial:** [Primary Paper (PMC5954069)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5954069/)

- **Earlier Approaches & Context:** The first wave of international health-state valuation studies using the standard protocol suffered from interviewer non-compliance and respondent inconsistencies. Earlier protocol versions failed to address these data quality issues, making it harder to extract reliable preference signals.
- **What This Study Found:** In this study, the authors report a method that multiplies censored time trade-off and discrete choice experiment likelihood functions while relaxing per-parameter variance constraints. This approach resolves logical inconsistencies and yields a complete, coherent value set for all 3,125 health states.
- **Tested Setting & Boundaries:** The study used 1,158 representative interviews, of which 1,075 remained after exclusions. The five-dimension, five-level ordinal structure produced 20 free parameters in a medium-dimensional estimation task with heteroskedasticity.
- **Reading Within Scope:** These findings apply to health-state valuation in Germany using the five-level health survey instrument. The resulting value set is relevant for economic evaluations of health interventions within the German context.

---

<a id="pmc-6141045"></a>
## Preference for the Workplace, Investment in Human Capital, and Gender*
**Plain Summary:** Experiment isolates workplace preferences for gender balance and investment among young adults

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-6141045)
- **Original Paper / Trial:** [Primary Paper (PMC6141045)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6141045/)

- **Earlier Approaches & Context:** The set of observed job characteristics is incomplete, with unobserved attributes correlated with observed ones. This means the estimated preference for any single attribute is biased by compensating-differential links to unmeasured features.
- **What This Study Found:** In this study, the authors report experimentally manipulating job attributes in hypothetical scenarios to isolate worker-side preferences from the equilibrium mess of real labor markets. This design allows cleaner identification of how individuals value specific workplace characteristics.
- **Tested Setting & Boundaries:** The sample consists of 247 college-age individuals at a single university, all at the 93rd Sat percentile. Estimates are specific to an early-career life cycle stage and a high-ability population at one point in time.
- **Reading Within Scope:** These findings apply to understanding early-career preferences among high-ability college students. Generalization to broader populations or later career stages would require caution given the specific sample.

---

<a id="pmc-6525504"></a>
## Global warming has increased global economic inequality
**Plain Summary:** Human-caused warming has raised between-country economic inequality by roughly a quarter

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-6525504)
- **Original Paper / Trial:** [Primary Paper (PMC6525504)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6525504/)

- **Earlier Approaches & Context:** Prior quantification of historical climate impacts was restricted to specific economic sectors and outcomes or to global gross domestic product aggregates. These approaches cannot reveal the full distributional accounting of who gained and who lost from anthropogenic warming across countries.
- **What This Study Found:** In this study, the authors report that anthropogenic warming has very likely increased between-country economic inequality by roughly 25 percent over the past half century. The harm falls disproportionately on hotter, poorer nations.
- **Tested Setting & Boundaries:** The analysis uses country-level panel data spanning 1961 to 2010, covering 50 years. It combines 21 climate models crossed with 1,000 bootstrap response functions, yielding over 20,000 realizations per country in a historical rather than future-projection regime.
- **Reading Within Scope:** These findings apply to understanding historical economic inequality between countries in the context of human-caused warming. The results describe past and present effects rather than future projections.

---

<a id="pmc-6680214"></a>
## Valuing health-related quality of life: An EQ-5D-5L value set for England
**Plain Summary:** Hybrid model combining two methods produces complete English health-state values for 3,125 states

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-6680214)
- **Original Paper / Trial:** [Primary Paper (PMC6680214)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6680214/)

- **Earlier Approaches & Context:** Time trade-off data suffered from ceiling effects at 1, floor effects at negative 1, and clustering at round numbers such as 0, 0.5, and 1. There was also heterogeneity in how participants used the scale, particularly disagreement about what worse than dead means.
- **What This Study Found:** In this study, the authors report a hybrid Bayesian model fusing time trade-off and discrete choice experiment data from 996 English respondents. This produces a complete, coherent value set for all 3,125 health states in the five-level instrument.
- **Tested Setting & Boundaries:** The study used 912 usable respondents generating 9,120 time trade-off observations and 196 discrete choice experiment choice pairs per respondent. The combinatorial space of 3,125 states is far larger than the 243 states in the predecessor instrument.
- **Reading Within Scope:** These findings apply to health-state valuation in England using the five-level health survey instrument. The value set supports economic evaluations of health interventions within the English healthcare context.

---

<a id="pmc-6697221"></a>
## Committed emissions from existing energy infrastructure jeopardize 1.5 °C climate target
**Plain Summary:** Existing fossil fuel infrastructure alone would exhaust the remaining carbon budget

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-6697221)
- **Original Paper / Trial:** [Primary Paper (PMC6697221)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6697221/)

- **Earlier Approaches & Context:** Prior studies covered only subsets of fossil infrastructure, such as power plants alone, or used data that predated the massive infrastructure expansion in China, India, and elsewhere. This left a nearly decade-long gap with no comprehensive sector-complete accounting.
- **What This Study Found:** In this study, the authors report that existing fossil fuel infrastructure will emit approximately 658 gigatonnes of carbon dioxide over its lifetime. This exceeds the carbon budget of 420 to 580 gigatonnes consistent with limiting warming to 1.5 degrees Celsius.
- **Tested Setting & Boundaries:** The analysis uses a global aggregate over multi-decadal horizons from 2019 to roughly 2060 and beyond. It employs a bottom-up engineering accounting approach with unit-level granularity summed to planetary totals.
- **Reading Within Scope:** These findings apply to the global stock of existing fossil fuel infrastructure and its lifetime emissions. The results are relevant for understanding the scale of infrastructure already committed in the context of climate targets.

---

<a id="pmc-7244450"></a>
## Searching for safe-haven assets during the COVID-19 pandemic
**Plain Summary:** Sequential detector identifies safe-haven assets in real time during market crashes

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-7244450)
- **Original Paper / Trial:** [Primary Paper (PMC7244450)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7244450/)

- **Earlier Approaches & Context:** Conventional quantile-regression change-point tests require large samples to achieve valid asymptotic calibration. The pandemic testing window offered only about four months of data, rendering these methods impotent for real-time detection. Additionally, the Dcc-volatility clustering model correlation approach measures only average full-distribution correlations and cannot capture asymmetric tail responses.
- **What This Study Found:** In this study, the authors report that a safe-haven asset keeps its left-tail return distribution stable when the equity market's tail breaks. They develop a small-sample sequential detector that can identify that stability in real time.
- **Tested Setting & Boundaries:** The sequential detector's Brownian-motion limit is applied to roughly 80–100 daily observations. This is a small-sample asymptotic regime where standard large-sample change-point theory breaks down.
- **Reading Within Scope:** These findings apply to real-time identification of safe-haven assets during acute equity market stress. The method is designed for short observation windows where traditional large-sample asymptotics are unavailable.

---

<a id="pmc-7346841"></a>
## How many jobs can be done at home?

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-7346841)
- **Original Paper / Trial:** [Primary Paper (PMC7346841)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7346841/)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="pmc-7467874"></a>
## COVID-19 and stock market volatility: An industry level analysis
**Plain Summary:** Pandemic news drives stock volatility more than traditional indicators, with asymmetric effects

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-7467874)
- **Original Paper / Trial:** [Primary Paper (PMC7467874)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7467874/)

- **Earlier Approaches & Context:** Prior research on pandemics like Sars and Ebola had examined stock market performance, but few studies established a direct link between the pandemic and financial market volatility at the industry level. No prior work had cleanly separated the information channel of pandemic news from traditional economic drivers.
- **What This Study Found:** In this study, the authors report that daily volatility changes in U.S. stock markets are driven more by pandemic news, specifically deaths and recoveries, than by traditional economic indicators. They find that negative news is approximately twice as impactful as positive news.
- **Tested Setting & Boundaries:** The analysis uses short-sample daily-frequency financial econometrics during an acute regime shift from January through April 2020. It employs a two-year rolling window for risk estimation and a two-regime Markov Switching structure for break identification.
- **Reading Within Scope:** These findings apply to U.S. stock market volatility during acute pandemic episodes. The asymmetric news effect and dominance of pandemic-specific information channels are identified at the industry level during a short, intense regime shift.

---

<a id="pmc-9605864"></a>
## Comprehensive evidence implies a higher social cost of CO2
**Plain Summary:** Comprehensive uncertainty propagation yields mean social cost of carbon at $185 per ton

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=PMC-9605864)
- **Original Paper / Trial:** [Primary Paper (PMC9605864)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9605864/)

- **Earlier Approaches & Context:** Previous integrated assessment models like Dice used deterministic point estimates rather than probabilistic uncertainty. This failed to propagate compounding uncertainties across socioeconomic, climate, and damage components, which collapsed the true uncertainty range into a single misleadingly precise value. Socioeconomic scenarios without associated probabilities also limited the ability to weight outcomes.
- **What This Study Found:** In this study, the authors report that propagating compounding uncertainties through socioeconomic, climate, damage, and discounting modules via Monte Carlo sampling yields a mean social cost of carbon dioxide of $185 per ton. This is triple the prior $51 estimate.
- **Tested Setting & Boundaries:** The analysis operates over a multi-century horizon from 2020 to 2300 with global coverage across multiple regions. It functions in a regime of deep uncertainty where socioeconomic, climate sensitivity, and damage parameters are jointly uncertain and interrelated.
- **Reading Within Scope:** These findings apply to global estimates of the social cost of carbon dioxide emissions over multi-century horizons. The uncertainty-propagation framework is relevant wherever interrelated socioeconomic, climate, and damage parameters must be jointly assessed.

---

<a id="tension-arxiv-261116817"></a>
## Automatic Threshold Selection Leaves Finite-Degree Bias in Network Power-Law Fits
**Plain Summary:** Automatic threshold selection in power-law fits retains systematic bias at finite sample sizes

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=TENSION-ARXIV-2611.16817)
- **Original Paper / Trial:** [Primary Paper (arXiv:2611.16817)](https://arxiv.org/abs/2611.16817)

- **Earlier Approaches & Context:** The standard assumption holds that automatic minimum-distance threshold selection using the Hill estimator and Kolmogorov-smirnov minimization yields a clean, unbiased power-law exponent. The procedure looks like it should converge to the true exponent as sample size grows.
- **What This Study Found:** In this study, the authors report that at the selected rank, integer spacing and finite-degree departures from a Pareto tail are the same order as sampling fluctuations. The exponent estimate retains a systematic shift on the scale used for confidence intervals, so the procedure converges to a biased target whose bias lives on the same order as the statistical noise.
- **Tested Setting & Boundaries:** The finding concerns the standard automatic threshold selection procedure combining the Hill estimator with Kolmogorov-smirnov minimization. The bias arises because integer spacing and finite-degree departures from a Pareto tail are the same order as sampling fluctuations at the selected rank.
- **Reading Within Scope:** These findings apply to network power-law fitting procedures that rely on automatic minimum-distance threshold selection. The systematic bias is relevant whenever confidence intervals are constructed from exponents estimated via this standard procedure.

---

<a id="tension-arxiv-261119957"></a>
## On the richness of metamaterials generated by recursive cell division
**Plain Summary:** Six different cell-division rules produce identical network-level structural invariants

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=TENSION-ARXIV-2611.19957)
- **Original Paper / Trial:** [Primary Paper (arXiv:2611.19957)](https://arxiv.org/abs/2611.19957)

- **Earlier Approaches & Context:** Six recursive cell-division rules were designed to differ in which cell is cut, where the cut occurs, and at what angle. These variations were expected to produce qualitatively distinct metamaterial families with identifiable structural signatures.
- **What This Study Found:** In this study, the authors report that three network-level invariants — the dual-graph degree law, the mean degree, and the age law of ligaments hit by new ones — are identical across every rule tested. This means these invariants cannot be used to distinguish between the materials produced by different division rules.
- **Tested Setting & Boundaries:** The tested sample consisted of six recursive cell-division rules, each differing in which cell is cut, where, and at what angle. The boundaries of the finding are that the three invariants examined — dual-graph degree law, mean degree, and the age law of ligaments hit by new ones — show no variation across these rules.
- **Reading Within Scope:** These findings apply to the design of metamaterials generated through recursive cell-division processes. They indicate that certain commonly examined network-level invariants may not serve as useful distinguishing features for such materials.

---

<a id="tension-arxiv-261137625"></a>
## Distinguishability and community recovery in the weight-dependent random connection model
**Plain Summary:** Community recovery achieved without observing individual node ages or connection profiles

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=TENSION-ARXIV-2611.37625)
- **Original Paper / Trial:** [Primary Paper (arXiv:2611.37625)](https://arxiv.org/abs/2611.37625)

- **Earlier Approaches & Context:** Standard community detection theory assumes light-tailed degree distributions, such as Poisson or sub-Gaussian forms. It also requires observing node-level features like ages or connection profiles to identify communities.
- **What This Study Found:** In this study, the authors report that weight-dependent random connection models produce power-law degree distributions and clique formation characteristic of real social networks. They achieve both distinguishability and strong community recovery without observing individual ages or knowing connection profiles, using an agnostic reconstruction procedure that requires neither ages, nor profiles, nor model parameters, apart from the dimension itself.
- **Tested Setting & Boundaries:** The tested setting involves weight-dependent random connection models, which generate power-law degree distributions and clique structures. The agnostic reconstruction procedure operates without individual node ages, connection profiles, or model parameters, requiring only the dimension of the space.
- **Reading Within Scope:** These findings apply to community detection in networks that exhibit power-law degree distributions and clique formation, such as real social networks. The approach is relevant wherever node-level features are unavailable or impractical to observe.

---

<a id="tension-arxiv-261138984"></a>
## A bend point analysis tool for the adequate truncation of city rank-size distributions
**Plain Summary:** City rank-size distributions show composite structure that single-law fitting obscures

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=TENSION-ARXIV-2611.38984)
- **Original Paper / Trial:** [Primary Paper (arXiv:2611.38984)](https://arxiv.org/abs/2611.38984)

- **Earlier Approaches & Context:** City rank-size distributions are often fitted with a single clean power law across all city sizes. This standard single-distribution approach obscures the composite structure that actually exists in the data.
- **What This Study Found:** In this study, the authors report that city rank-size distributions do not conform to a single clean power law across all city sizes. Instead, they exhibit a composite structure where the upper tail follows a Pareto regime — linear in the power-law sense — while the lower bulk follows a lognormal regime.
- **Tested Setting & Boundaries:** The tested setting involves city rank-size distributions and their conformance to power-law or other single-distribution forms. The boundaries of the finding are that the composite structure — Pareto upper tail and lognormal lower bulk — is obscured by standard single-distribution fitting methods.
- **Reading Within Scope:** These findings apply to the analysis of city rank-size distributions and the choice of statistical fitting methods. They are relevant to researchers and planners who model the distribution of city sizes.

---

<a id="tension-arxiv-261207353"></a>
## Interevent time distributions of team communication in online games
**Plain Summary:** Inter-event times in team game communication are heavy-tailed but not power law

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=TENSION-ARXIV-2612.07353)
- **Original Paper / Trial:** [Primary Paper (arXiv:2612.07353)](https://arxiv.org/abs/2612.07353)

- **Earlier Approaches & Context:** The exponential distribution is the standard renewal-process assumption for inter-event times. It fails by a wide margin in every game mode tested for team communication in online games.
- **What This Study Found:** In this study, the authors report that even the best single fitted distribution — the lognormal — is outperformed by a two-regime model. The full inter-event-time distribution is heavy-tailed but not a power law, meaning no single memoryless or scale-free generative mechanism can account for it.
- **Tested Setting & Boundaries:** The tested sample covers inter-event time distributions of team communication across every game mode examined in online games. The boundaries of the finding are that the distribution is heavy-tailed but not power law, and no single memoryless or scale-free generative mechanism can fully account for it.
- **Reading Within Scope:** These findings apply to the study of inter-event time distributions in team communication within online games. They suggest that modeling such communication patterns requires multi-regime approaches rather than single-distribution assumptions.

---

<a id="w1499120838"></a>
## The rise and fall of regional inequalities
**Plain Summary:** Regional inequality follows a hump-shaped path as trade costs decline over time

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1499120838)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1499120838)](https://openalex.org/W1499120838)

- **Earlier Approaches & Context:** Each earlier model relied on very special and sometimes opposite assumptions, such as full migration only or input-output linkages only. This made the literature a collection of disconnected special cases where it was unclear what each case contributed or how they related to each other.
- **What This Study Found:** In this study, the authors report that regional inequality follows a hump-shaped path over trade liberalisation. Industry agglomerates at intermediate trade costs and then disperses again when labour cannot migrate.
- **Tested Setting & Boundaries:** The tested setting is a two-region, two-sector general equilibrium model with a continuous trade-cost parameter ranging from just above one to infinity. Closed-form thresholds exist only when a specific condition holds, requiring the Jacobian to have real eigenvalues of opposite sign at the symmetry point.
- **Reading Within Scope:** These findings apply to a two-region, two-sector general equilibrium setting with continuous trade-cost variation. The hump-shaped path of regional inequality is demonstrated under the assumption that labour cannot migrate across regions.

---

<a id="w1519348320"></a>
## Clusters and entrepreneurship
**Plain Summary:** Regional clusters of related industries boost start-up growth beyond convergence effects

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1519348320)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1519348320)](https://openalex.org/W1519348320)

- **Earlier Approaches & Context:** No consistent, unbiased methodology existed for grouping industries into meaningful cluster definitions that capture technology, skills, demand, and other real-world linkages. This made it impossible to distinguish genuine complementarities from spurious co-location.
- **What This Study Found:** In this study, the authors report that regional clusters of related industries boost start-up growth even after controlling for convergence. The agglomeration effects are distinct from and additive to mean-reversion forces.
- **Tested Setting & Boundaries:** The authors used a large-N panel regime covering 179 economic areas across multiple four-digit Standard Industrial Classification industries over the period 1991 to 2005. They applied 4-year averaging windows to reduce measurement noise.
- **Reading Within Scope:** These findings apply to regional economic analysis of how clusters of related industries influence start-up activity. The results are grounded in panel data spanning 179 economic areas and multiple industry classifications.

---

<a id="w1533907815"></a>
## Testing for Localization Using Micro-Geographic Data
**Plain Summary:** New method tests whether industry establishments cluster more tightly than random chance

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1533907815)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1533907815)](https://openalex.org/W1533907815)

- **Earlier Approaches & Context:** Unevenness in location patterns conflates true localisation with random concentration. For example, 75 percent of US vacuum-cleaner employees work in just four plants, but this extreme unevenness need not indicate meaningful clustering beyond what chance produces.
- **What This Study Found:** In this study, the authors report a method that tests whether an industry's establishments cluster more tightly than random chance. The approach compares continuous-space distance distributions against a counterfactual rather than merely measuring unevenness.
- **Tested Setting & Boundaries:** The method operates in a finite-sample regime with large numbers of establishments, up to tens of thousands per industry, in continuous two-dimensional space. Distances range from 0 to 180 kilometres, and significance is assessed at the 5 percent level.
- **Reading Within Scope:** These findings apply to economic geography and the measurement of industry localisation using micro-geographic data. The method is designed for settings with large numbers of establishments in continuous space.

---

<a id="w1536044362"></a>
## Term structure evidence on interest rate smoothing and monetary policy inertia
**Plain Summary:** Apparent interest rate smoothing reflects persistent shocks, not genuine central bank inertia

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1536044362)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1536044362)](https://openalex.org/W1536044362)

- **Earlier Approaches & Context:** The estimated partial adjustment rule with a coefficient of 0.73 and the serially correlated shock rule with a coefficient of 0.92 produce nearly identical fits on the same data. Their p-values of 0.14 and 0.18 mean neither hypothesis can be rejected, so the identification deadlock persists.
- **What This Study Found:** In this study, the authors report that apparent quarterly interest rate smoothing in estimated policy rules reflects persistent serially correlated shocks, not genuine central bank inertia. Term structure evidence helps break the identification deadlock between the two hypotheses.
- **Tested Setting & Boundaries:** The analysis uses US quarterly data from 1987 to 1999 within a New Keynesian framework with forward-looking agents. Parameters governing the model's term structure implications are central to distinguishing the two explanations.
- **Reading Within Scope:** These findings apply to monetary policy analysis and the estimation of central bank interest rate rules. The results are grounded in US quarterly data and a New Keynesian modelling framework.

---

<a id="w1547628901"></a>
## Economic geography and international inequality
**Plain Summary:** Geographic access to markets explains over 70 percent of cross-country income variation

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1547628901)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1547628901)](https://openalex.org/W1547628901)

- **Earlier Approaches & Context:** Transport costs narrowly defined as pure freight and insurance costs understate the true magnitude of barriers to trade. They omit other costs of transacting at a distance, such as information acquisition and monitoring costs.
- **What This Study Found:** In this study, the authors report that over 70 percent of cross-country income variation is explained by geographic access to markets and input suppliers. This result is robust to institutional controls.
- **Tested Setting & Boundaries:** The analysis uses a cross-sectional regime across 101 countries with bilateral trade data. It operates in a partial-equilibrium setting where factor-market feedbacks are not solved in full general equilibrium.
- **Reading Within Scope:** These findings apply to international economics and the study of how geographic factors shape cross-country income differences. The results are based on cross-sectional data across 101 countries in a partial-equilibrium framework.

---

<a id="w1562701093"></a>
## Uncertainty shocks are aggregate demand shocks
**Plain Summary:** Uncertainty shocks raise unemployment and lower inflation through aggregate demand channel

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1562701093)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1562701093)](https://openalex.org/W1562701093)

- **Earlier Approaches & Context:** Standard real business cycle models with spot labour markets could not produce contractionary effects from uncertainty because they lacked the friction that makes firms delay hiring when the future is uncertain. Models with search frictions but flexible prices and no nominal rigidities also failed to capture the full contractionary impact.
- **What This Study Found:** In this study, the authors report that uncertainty shocks raise unemployment and lower inflation simultaneously. This shows they propagate through an aggregate demand channel, not just supply-side frictions.
- **Tested Setting & Boundaries:** The analysis uses post-Great Recession US macroeconomic data covering 2008 to 2009 and the recovery period. The model operates in a steady-state neighbourhood solved to third order, with calibrated labour market parameters targeting 6.4 percent unemployment and a 0.7 job-filling rate.
- **Reading Within Scope:** These findings apply to macroeconomic modelling of uncertainty shocks and their effects on labour markets and inflation. The results are grounded in post-Great Recession US data and a third-order approximation framework.

---

<a id="w1597049462"></a>
## Default Risk and Income Fluctuations in Emerging Economies
**Plain Summary:** Sovereign default rises in recessions because incomplete markets raise borrowing costs

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1597049462)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1597049462)](https://openalex.org/W1597049462)

- **Earlier Approaches & Context:** Under complete contingent-asset markets, default never arises in equilibrium, so default premia are never observed. Furthermore, default incentives are higher in booms when output is high, which contradicts the empirical fact that spreads rise during recessions.
- **What This Study Found:** In this study, the authors report that incomplete asset markets generate default in equilibrium because a risk-averse borrower faces rising interest rates during recessions when income falls. Default arises as an equilibrium outcome rather than a voluntary breach of a participation constraint.
- **Tested Setting & Boundaries:** The model is calibrated to Argentine data from 1983 to 2001, with income shock autocorrelation of 0.945, a 3% default probability, 5.53% average debt service to gross domestic product, and 1.75 trade balance volatility. The setting is a small open economy with persistent income shocks.
- **Reading Within Scope:** These findings apply to small open economies that face persistent income fluctuations and operate in incomplete international asset markets. The model explains why sovereign borrowing costs tend to rise during downturns.

---

<a id="w1879687480"></a>
## Trade Induced Technical Change? The Impact of Chinese Imports on Innovation, IT and Productivity
**Plain Summary:** Chinese import competition boosted European firm innovation through within-firm upgrading

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1879687480)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1879687480)](https://openalex.org/W1879687480)

- **Earlier Approaches & Context:** Prior studies of Southern trade on Northern innovation lacked a credible external instrument to separate causation from correlation. This left endogeneity between trade exposure and innovation unaddressed in the existing evidence.
- **What This Study Found:** In this study, the authors report that Chinese import competition increased the absolute volume of innovation within affected European firms. Within-firm upgrading was roughly equal to between-firm reallocation toward more advanced firms.
- **Tested Setting & Boundaries:** The analysis uses a cross-country European manufacturing panel from 2000 to 2007 at four-digit industry granularity. A five-year differencing regime with firm fixed effects is applied to isolate causal effects.
- **Reading Within Scope:** These findings apply to European manufacturing firms exposed to rising import competition from China during the 2000s. The results speak to how trade shocks can stimulate innovation within existing firms, not only through reallocation across firms.

---

<a id="w1937315645"></a>
## Broadband Infrastructure and Economic Growth
**Plain Summary:** Broadband adoption causally raises per-capita growth by up to 1.5 percentage points

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1937315645)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1937315645)](https://openalex.org/W1937315645)

- **Earlier Approaches & Context:** Röller and Waverman analyzed voice telecommunications infrastructure but could not address the distinct growth effects of modern high-speed internet. Fernald showed that road infrastructure investment can only explain one-off, unrepeatable shifts in growth.
- **What This Study Found:** In this study, the authors report that a 10 percentage-point rise in broadband penetration causally raises annual per-capita gross domestic product growth by 0.9 to 1.5 percentage points. This effect is identified using infrastructure instruments.
- **Tested Setting & Boundaries:** The analysis covers a cross-country panel of 20 to 25 Organisation for Economic Co-operation and Development countries over 1996 to 2007, a period of rapid broadband emergence following the dot-com era. Broadband is still in its adoption growth phase and has not yet saturated in these economies.
- **Reading Within Scope:** These findings apply to Organisation for Economic Co-operation and Development countries during the early adoption phase of broadband technology. The causal estimates may not extend to economies where broadband has already reached saturation.

---

<a id="w1965776348"></a>
## Fiscal Policy in a Depressed Economy
**Plain Summary:** Expansionary fiscal policy becomes self-financing when hysteresis is present at zero bound

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1965776348)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1965776348)](https://openalex.org/W1965776348)

- **Earlier Approaches & Context:** Structural estimates of fiscal multipliers from normal-times data were derived from periods when the zero lower bound was not binding and monetary policy actively offset fiscal expansion. These approaches yielded reduced-form multipliers near zero. Generalizing those normal-times estimates to depressed economies misses the distinct regime.
- **What This Study Found:** In this study, the authors report that in a depressed economy at the zero lower bound, even modest hysteresis means expansionary fiscal policy is self-financing. The boost to future tax revenue from higher potential output exceeds the cost of amortizing the additional debt.
- **Tested Setting & Boundaries:** The analysis assumes a zero lower bound regime with large negative output gaps, historically low real interest rates, and depressed aggregate demand. This is distinct from a normal-times regime where monetary policy actively offsets fiscal stimulus.
- **Reading Within Scope:** These findings apply to economies operating at the zero lower bound with depressed aggregate demand and large negative output gaps. They do not generalize to normal-times conditions where monetary policy is unconstrained.

---

<a id="w1966268097"></a>
## Expected stock returns and volatility
**Plain Summary:** Stock risk premiums rise when volatility is predictable over time

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1966268097)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1966268097)](https://openalex.org/W1966268097)

- **Earlier Approaches & Context:** Merton (1980) used contemporaneous rather than ex ante measures of volatility, so his volatility measures mixed both the predictable component and the unexpected change in volatility into a single regressor. He also never tested whether the key parameter rho equals zero, leaving the ex ante relation unexamined.
- **What This Study Found:** In this study, the authors report that expected stock market risk premiums rise with predictable volatility. They confirm this indirectly by finding a reliably negative relation between unexpected returns and unexpected volatility changes.
- **Tested Setting & Boundaries:** The analysis uses monthly and daily U.S. equity return data from 1928 to 1984, covering approximately 57 years and about 684 monthly observations. Subperiod splits at 1953 and 1962 were used to test parameter stability.
- **Reading Within Scope:** These findings apply to U.S. equity markets over the long run, drawing on data from 1928 to 1984. The results speak to the relationship between expected stock returns and volatility within that historical setting.

---

<a id="w1972309850"></a>
## The origin of bursts and heavy tails in human dynamics
**Plain Summary:** Priority queuing explains bursty, heavy-tailed patterns in human activity timing

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1972309850)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1972309850)](https://openalex.org/W1972309850)

- **Earlier Approaches & Context:** Earlier models treated human actions as memoryless events governed by constant external rates, following a Poisson process. That assumption implied exponentially distributed gaps between actions, which could not capture the bursts and long silences observed in email, web browsing, and financial transactions.
- **What This Study Found:** In this study, the authors report that human activity timing follows a decision-based priority queuing process. Low-priority tasks wait disproportionately long, and this mechanism generates the bursty, heavy-tailed inter-event time distributions seen empirically.
- **Tested Setting & Boundaries:** The analysis operates in a steady-state queuing regime with stochastic task arrivals. The deterministic selection limit, where the exponent approaches infinity, is the critical regime where the power-law distribution emerges.
- **Reading Within Scope:** These findings apply to settings where individuals manage multiple competing tasks and must decide which to address next. The priority queuing mechanism offers an explanation for timing patterns in everyday human activity without requiring external explanations.

---

<a id="w1976140283"></a>
## Optimal monetary policy with staggered wage and price contracts
**Plain Summary:** Staggered wage and price contracts create a three-way policy tradeoff

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1976140283)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1976140283)](https://openalex.org/W1976140283)

- **Earlier Approaches & Context:** Earlier dynamic general equilibrium models assumed staggered price setting but completely flexible wages. Under those assumptions, any real-wage distortion could be eliminated instantly, making strict price inflation targeting appear always optimal and leaving no genuine policy tradeoff.
- **What This Study Found:** In this study, the authors report that when both wages and prices are set under staggered nominal contracts, monetary policy faces a three-way variance tradeoff among output, prices, and wages. The central bank cannot reach the Pareto optimum under such conditions.
- **Tested Setting & Boundaries:** The analysis uses a calibrated dynamic general equilibrium model with small deviations from steady state. Calvo contract durations are approximately four quarters for both wages and prices, with near-log utility and standard markup parameters.
- **Reading Within Scope:** These findings apply to economies where both wages and prices are set under staggered nominal contracts of moderate duration. The results challenge the view that a single targeting rule is always sufficient when wage rigidity coexists with price rigidity.

---

<a id="w1981936924"></a>
## Finance and Misallocation: Evidence from Plant-Level Data
**Plain Summary:** Borrowing constraints push capital toward low-productivity firms, causing large losses

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1981936924)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1981936924)](https://openalex.org/W1981936924)

- **Earlier Approaches & Context:** Existing macro models with financial frictions assumed representative firms or lacked plant-level heterogeneity in productivity and collateral. That made them unable to match the observed dispersion in capital's average product across producers within the same industry.
- **What This Study Found:** In this study, the authors report that borrowing constraints push capital toward low-productivity incumbents instead of high-productivity entrants. This misallocation creates large measurable aggregate total-factor-productivity losses.
- **Tested Setting & Boundaries:** The analysis uses large-sample cross-sections of plant-level observations within industries, with heterogeneous productivity and collateral. The datasets range from approximately 700,000 observations in Korea to about 2 million plant-year observations in China.
- **Reading Within Scope:** These findings apply to settings with heterogeneous firms facing borrowing constraints and collateral differences within industries. The results highlight how financial frictions can shape capital allocation and aggregate productivity in developing and advanced economies alike.

---

<a id="w1991009982"></a>
## Returns to Scale in U.S. Production: Estimates and Implications
**Plain Summary:** Apparent increasing returns at aggregate levels are mostly reallocation artifacts

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1991009982)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1991009982)](https://openalex.org/W1991009982)

- **Earlier Approaches & Context:** Earlier work interpreted procyclical productivity as evidence of increasing returns and imperfect competition. That interpretation conflated a composition effect with a technology effect, since constant returns at the firm level combined with reallocation of inputs across heterogeneous firms can produce the same observed pattern.
- **What This Study Found:** In this study, the authors report that apparent returns to scale at aggregate levels are largely artifacts of input reallocation across heterogeneous firms, not true increasing returns. Estimates vary substantially with the level of aggregation.
- **Tested Setting & Boundaries:** The analysis uses two-digit U.S. industry-level data with substantial cross-firm heterogeneity. Estimates vary with the level of aggregation, placing the problem in a multi-scale regime where micro-to-macro aggregation bias dominates.
- **Reading Within Scope:** These findings apply to settings where firms within the same industry differ substantially in productivity and input choices. The results caution against reading aggregate productivity trends as direct evidence of returns-to-scale changes at the firm level.

---

<a id="w1998800754"></a>
## Clusters and knowledge: local buzz, global pipelines and the process of knowledge creation
**Plain Summary:** Successful clusters combine local buzz with deliberate global pipelines

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W1998800754)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W1998800754)](https://openalex.org/W1998800754)

- **Earlier Approaches & Context:** Some scholars emphasised localised learning and agglomeration factors but neglected extra-local influences entirely. Clusters were described as self-reinforcing local ecosystems with no account of how they systematically connect to distant knowledge sources.
- **What This Study Found:** In this study, the authors report that successful clusters combine high local buzz—passive co-location knowledge—with deliberate global pipelines to distant sources. Firms relying on only one channel lack the advantages available to those using both.
- **Tested Setting & Boundaries:** The analysis focuses on contemporary advanced-economy clusters such as Silicon Valley and industrial districts. Codified knowledge travels frictionlessly, but tacit knowledge still benefits from co-location and social embeddedness.
- **Reading Within Scope:** These findings apply to contemporary clusters in advanced economies where tacit knowledge still requires face-to-face interaction. The framework distinguishes settings where passive local exposure is sufficient from those requiring active global connections.

---

<a id="w2013963437"></a>
## Convergence Across States and Regions
**Plain Summary:** Poorer states and regions grow faster but income gaps close very slowly

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2013963437)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2013963437)](https://openalex.org/W2013963437)

- **Earlier Approaches & Context:** Earlier cross-country growth regressions did not control for differences in steady-state values across economies due to technology, preferences, and natural resources. Without those controls, the convergence coefficient was confounded and could not be cleanly identified from the regression.
- **What This Study Found:** In this study, the authors report that poorer U.S. states and European regions do grow faster than richer ones, consistent with neoclassical convergence. However, the convergence rate is only about 2 percent per year, so income gaps between poor and rich regions close very slowly.
- **Tested Setting & Boundaries:** The analysis uses large cross-sectional samples of 47 to 73 regions, with extended time panels of over 100 years for U.S. states and over 40 years for European regions. The setting assumes a long-run neoclassical growth regime where diminishing returns dominate and technology is exogenous.
- **Reading Within Scope:** These findings apply to long-run neoclassical growth settings across U.S. states and European regions where diminishing returns are the dominant force. The slow convergence rate suggests that regional income gaps persist for very long periods under these conditions.

---

<a id="w2025823513"></a>
## The quest for prosperity without inflation
**Plain Summary:** Activist monetary policy looks successful only under unrealistic information assumptions

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2025823513)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2025823513)](https://openalex.org/W2025823513)

- **Earlier Approaches & Context:** Prior evaluations of activist policy rules assumed policymakers could observe the true current values of inflation and the output gap. These evaluations ignored that both measures carry considerable noise and that potential output is unobservable and must be estimated in real time with systematic one-sided errors.
- **What This Study Found:** In this study, the authors report that the apparent success of activist monetary policy rules is illusory because it depends on unrealistic informational assumptions. When policymakers face the same noisy real-time data they actually faced, activist rules produce worse outcomes than simpler alternatives.
- **Tested Setting & Boundaries:** The analysis uses quarterly U.S. macroeconomic data from 1960 to 1993, with real-time data vintages available from 1965 to 1993. Simulations use historical values up to the fourth quarter of 1965 as initial conditions.
- **Reading Within Scope:** These findings apply to U.S. monetary policy settings where policymakers must rely on noisy, real-time data rather than final revised figures. The results highlight the gap between idealized policy evaluations and what is achievable with realistic information constraints.

---

<a id="w2034301206"></a>
## What To Do (and Not to Do) with Time-Series Cross-Section Data
**Plain Summary:** Standard errors from a classic panel method are wildly too small

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2034301206)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2034301206)](https://openalex.org/W2034301206)

- **Earlier Approaches & Context:** The Parks feasible generalized least squares method estimated each unit's serial correlation from an autoregression based on only a limited number of time observations. Such estimates are known to be biased downward, and when combined with trending data, the resulting standard errors can misestimate variability substantially.
- **What This Study Found:** In this study, the authors report that Parks feasible generalized least squares standard errors for time-series cross-section data are wildly too small. Replacing them with panel-corrected standard errors while keeping ordinary least squares point estimates fixes the problem.
- **Tested Setting & Boundaries:** The analysis operates in a finite-sample time-series cross-section regime with moderate cross-sectional units (10 to over 20) and moderate time periods (10 to over 40). In this setting, asymptotic efficiency guarantees for feasible generalized least squares do not translate into reliable finite-sample inference.
- **Reading Within Scope:** These findings apply to time-series cross-section data settings with moderate numbers of units and time periods, which is common in political science and economics research. The results caution against relying on feasible generalized least squares standard errors in such finite-sample contexts.

---

<a id="w2052902050"></a>
## Do Rural Banks Matter? Evidence from the Indian Social Banking Experiment
**Plain Summary:** Opening rural bank branches in India reduced rural poverty measurably

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2052902050)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2052902050)](https://openalex.org/W2052902050)

- **Earlier Approaches & Context:** Previous literature relied on theoretical arguments about the link between finance and growth but lacked rigorous causal evidence. There was no clear exogenous shock to branch placement, leaving the poverty impact of the social banking program unidentified.
- **What This Study Found:** In this study, the authors report that opening one additional rural bank branch per 100,000 persons cuts India's rural head-count poverty ratio by 4 percentage points. The mandated rural banking expansion had a measurable causal effect on reducing poverty.
- **Tested Setting & Boundaries:** The analysis uses an Indian state-level panel from 1961 to 2001, with a natural experiment window from 1977 to 1990 defined by the one-to-four license rule. Cross-state variation in initial financial development is combined with within-state time variation around policy regime shifts.
- **Reading Within Scope:** These findings apply to rural India during the period of mandated social banking expansion. The causal identification relies on the policy-driven variation in branch placement, so the results speak to settings where rural banking access was shaped by regulatory mandates.

---

<a id="w2059215693"></a>
## Is the Phillips Curve Alive and Well after All? Inflation Expectations and the Missing Disinflation
**Plain Summary:** Household inflation expectations explain the missing disinflation of the recession

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2059215693)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2059215693)](https://openalex.org/W2059215693)

- **Earlier Approaches & Context:** Counterfactual simulations using post-1985 slope estimates raised average inflation by approximately 1 percent, leaving most of the missing disinflation unexplained. Wage Phillips curves also showed no missing wage disinflation during the Great Recession, ruling out the wage channel as an explanation.
- **What This Study Found:** In this study, the authors report that the missing disinflation of the Great Recession vanishes when household inflation expectations replace professional forecasters as the proxy for firms' expectations in the Phillips curve. This substitution resolves the apparent anomaly.
- **Tested Setting & Boundaries:** The analysis covers post-Great Recession U.S. and advanced-economy data, approximately 2009 to 2011, a period of severe economic slack with historically high unemployment yet unexpectedly stable inflation. The Phillips curve framework is applied to this specific episode of persistent inflation stability despite deep recession.
- **Reading Within Scope:** These findings apply to advanced economies experiencing periods of severe economic slack where inflation remains unexpectedly stable. The results suggest that the choice of whose inflation expectations to use matters greatly for understanding Phillips curve behavior.

---

<a id="w2060772697"></a>
## National innovation systems, capabilities and economic development
**Plain Summary:** Four national capabilities explain most of the variation in economic development across countries

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2060772697)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2060772697)](https://openalex.org/W2060772697)

- **Earlier Approaches & Context:** Earlier frameworks relied on the concept of "social capability," which bundled together technical competence, organizational management, financial markets, and business incentives under one vaguely defined umbrella. Researchers expressed pessimism about whether adequate measurement was even possible, making it impossible to isolate which sub-dimensions actually drove development.
- **What This Study Found:** In this study, the authors report that factor analysis on 25 indicators across 115 countries reveals four distinct capabilities: innovation system, governance, political system, and openness. Together, these four capabilities jointly explain 74% of the variance in economic development across countries.
- **Tested Setting & Boundaries:** The analysis uses a cross-national panel of 115 countries observed over the period from 1992 to 2004, with three-year averaging applied to reduce temporal noise. The sample is large relative to the indicator count, with 115 countries far exceeding the 25 indicators, which supports stable factor extraction.
- **Reading Within Scope:** These findings apply to cross-national comparisons of economic development using factor-analytic methods on broad indicator sets. The four-capability framework is grounded in a large international sample and may not capture country-specific institutional nuances outside the tested scope.

---

<a id="w2067087368"></a>
## RCP4.5: a pathway for stabilization of radiative forcing by 2100
**Plain Summary:** A single global carbon price can stabilize total radiative forcing at 4.5 watts per square meter

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2067087368)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2067087368)](https://openalex.org/W2067087368)

- **Earlier Approaches & Context:** Earlier scenarios, such as the Ccsp 4.7 watts per square meter marker scenario and Emf 22 scenarios, focused on Kyoto-gas forcing rather than total radiative forcing. These approaches excluded contributions of short-lived species like sulfate aerosols, tropospheric ozone, and halocarbons, meaning they could not guarantee stabilization of the full radiative forcing budget.
- **What This Study Found:** In this study, the authors report that a single global carbon price applied across all 14 regions simultaneously drives radiative forcing to stabilize at 4.5 watts per square meter by 2100. This outcome is achieved through cost-minimizing market dynamics rather than region-specific regulatory targets.
- **Tested Setting & Boundaries:** The tested setting covers a century-scale global emissions pathway from 2010 to 2100 under a moderate stabilization target of 4.5 watts per square meter. The model uses 15-year discrete time steps, exogenous demographic and productivity drivers, and endogenous technology and fuel-mix responses to the price signal.
- **Reading Within Scope:** These findings apply to long-term global emissions modeling under a moderate stabilization target. The results depend on the assumption that a uniform carbon price can be implemented across all regions and that technology and fuel-mix responses are endogenous to the price signal.

---

<a id="w2067314032"></a>
## Human Capital and Regional Development *
**Plain Summary:** Average years of schooling is the strongest predictor of regional income within countries

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2067314032)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2067314032)](https://openalex.org/W2067314032)

- **Earlier Approaches & Context:** Earlier firm-level production function estimates did not control for talent sorting, where talented entrepreneurs and workers select into more productive firms. This contamination of estimates required instrumental variable methods to address endogenous input adjustment and productivity differences among firms.
- **What This Study Found:** In this study, the authors report that average years of schooling is the single most powerful predictor of regional income within countries, far outweighing geography, institutions, and culture. This finding holds across a large cross-national dataset with both regional and firm-level evidence.
- **Tested Setting & Boundaries:** The analysis draws on a cross-sectional panel of 1569 sub-national regions across 110 countries, supplemented by firm-level data from 6314 establishments in 20 countries. The structural estimation regime uses country fixed effects to absorb national-level heterogeneity.
- **Reading Within Scope:** These findings apply to cross-national analyses of regional income differences and the role of human capital in sub-national development. The results are grounded in a large multi-country dataset with both regional and firm-level observations.

---

<a id="w2074184944"></a>
## The general equilibrium effects of fiscal policy: Estimates for the Euro area
**Plain Summary:** Fiscal policy composition and hand-to-mouth consumers drive euro-area outcomes more than spending levels

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2074184944)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2074184944)](https://openalex.org/W2074184944)

- **Earlier Approaches & Context:** Prior New Keynesian models focused essentially on lump-sum taxes, ignoring the distortionary tax rates on labor income, capital income, and consumption that actually drive euro-area fiscal policy. Other models treated government consumption as a single undifferentiated aggregate, missing the composition effects that matter in practice.
- **What This Study Found:** In this study, the authors report that fiscal policy effects in the euro area are dominated by the composition of spending and taxation interacting with the share of hand-to-mouth consumers, not by aggregate spending levels alone. Fiscal innovations exhibit high persistence, estimated around 0.96.
- **Tested Setting & Boundaries:** The analysis uses quarterly frequency data for the euro-area aggregate economy over a sample period beginning in 1970. The model is linearized around a stochastic steady state, with fiscal innovations exhibiting high persistence estimated around 0.96.
- **Reading Within Scope:** These findings apply to the euro-area aggregate economy and the modeling of distortionary fiscal policy at quarterly frequency. The results depend on the linearization around a stochastic steady state and the specific euro-area institutional context.

---

<a id="w2083902262"></a>
## Dynamic correlation between stock market and oil prices: The case of oil-importing and oil-exporting countries
**Plain Summary:** Stock-oil correlation depends on the origin of the price shock, not import or export status

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2083902262)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2083902262)](https://openalex.org/W2083902262)

- **Earlier Approaches & Context:** The Ccc-volatility clustering model model assumed the correlation between oil and stock returns was fixed over time, an assumption repeatedly rejected in applied contexts where correlations clearly fluctuate with market conditions. Symmetric Dcc-volatility clustering model models with normal innovations imposed restrictive assumptions that could not capture asymmetric or time-varying dynamics.
- **What This Study Found:** In this study, the authors report that the stock-oil correlation sign and magnitude depend on the origin of the oil price shock, not on whether a country imports or exports oil. The analysis covers six countries and spans a period that includes multiple structural breaks and crisis episodes.
- **Tested Setting & Boundaries:** The analysis uses monthly frequency data in a six-country bivariate system, covering the sample period from 1987 to 2009. This period encompasses multiple structural breaks and crisis episodes, which the model accounts for in estimating dynamic correlations.
- **Reading Within Scope:** These findings apply to dynamic stock-oil correlation analysis in oil-importing and oil-exporting countries over periods that include structural breaks. The six-country bivariate framework and monthly frequency define the scope of the empirical results.

---

<a id="w2086967887"></a>
## Indivisible labor, lotteries and equilibrium
**Plain Summary:** Indivisible labor at the individual level creates lotteries in equilibrium allocations

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2086967887)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2086967887)](https://openalex.org/W2086967887)

- **Earlier Approaches & Context:** Standard general equilibrium theory assumed convex consumption sets, which guaranteed identical agents receive identical allocations. When consumption sets are non-convex due to indivisible labor, this logic breaks and identical agents can end up with different bundles.
- **What This Study Found:** In this study, the authors report that indivisible labor at the individual level produces strong aggregate consequences. Optimal allocations involve lotteries over employment and consumption rather than deterministic assignments.
- **Tested Setting & Boundaries:** The analysis uses a static deterministic general equilibrium with a continuum of identical agents. An extension to stochastic environments shows the lottery approach reduces computation from 2M markets to a single representative-agent problem per state.
- **Reading Within Scope:** These findings apply to general equilibrium models where labor supply is indivisible at the individual level. The lottery-based approach offers a tractable method for stochastic extensions of such models.

---

<a id="w2093972087"></a>
## What Does Monetary Policy Do?
**Plain Summary:** Monetary policy should be modeled as a stochastic reaction function, not an exogenous variable

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2093972087)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2093972087)](https://openalex.org/W2093972087)

- **Earlier Approaches & Context:** Searching for a single predetermined policy variable stably related to economic activity requires stringent conditions. Policy choices must evolve autonomously, independent of economic conditions, which even harsh critics of monetary authorities would not maintain.
- **What This Study Found:** In this study, the authors report that monetary policy must be modeled as a stochastic behavioral reaction function estimated jointly with the economy. They use a finite-sample linear vector autoregression fit to historical macroeconomic data within a single policy regime.
- **Tested Setting & Boundaries:** The analysis fits a finite-sample linear vector autoregression to historical macroeconomic data within a single policy regime. Extrapolation to hyperinflation or radically different fiscal environments is explicitly excluded from the findings.
- **Reading Within Scope:** These findings apply to macroeconomic analysis within a stable policy regime using historical data. They do not extend to hyperinflationary settings or fundamentally different fiscal environments.

---

<a id="w2096136442"></a>
## Habit Formation: A Resolution of the Equity Premium Puzzle
**Plain Summary:** Habit formation in consumption resolves the implausibly high risk aversion needed for equity premium

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2096136442)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2096136442)](https://openalex.org/W2096136442)

- **Earlier Approaches & Context:** Time-separable utility forces the product of the intertemporal elasticity of substitution and the relative risk aversion coefficient to equal exactly one. This compels a relative risk aversion of about 10.2, making it impossible to simultaneously match the observed equity premium and riskless rate.
- **What This Study Found:** In this study, the authors report that habit persistence in consumption preferences decouples risk aversion from the intertemporal elasticity of substitution. This resolves the implausibly high risk-aversion coefficient needed to explain the equity premium.
- **Tested Setting & Boundaries:** The analysis uses annual United States macroeconomic data from 1889 to 1978, covering 90 years. It employs a continuous-time neoclassical growth framework with rational expectations and a single representative agent.
- **Reading Within Scope:** These findings apply to neoclassical growth models with a single representative agent and rational expectations. The habit-formation framework addresses the equity premium puzzle within this specific modeling context.

---

<a id="w2097790641"></a>
## Is Learning by Exporting Important? Micro-Dynamic Evidence from Colombia, Mexico, and Morocco
**Plain Summary:** Exporters are more efficient due to self-selection, not because exporting improves productivity

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2097790641)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2097790641)](https://openalex.org/W2097790641)

- **Earlier Approaches & Context:** Firms that become exporters exhibit cost declines before they enter the market, so selection effects create the illusion that becoming an exporter actually retards productivity growth. Sunk start-up costs imply that reductions in marginal cost may follow entry for reasons unrelated to learning.
- **What This Study Found:** In this study, the authors report that exporters are more efficient because efficient firms self-select into exporting, not because exporting makes firms more efficient. Medium-frequency firm-level panel data from developing economies supports this conclusion.
- **Tested Setting & Boundaries:** The analysis uses medium-frequency firm-level panel data spanning 5 to 10 year windows from Colombia, Mexico, and Morocco in the 1980s and 1990s. These developing economies have moderate numbers of plants per industry and limited within-firm time variation.
- **Reading Within Scope:** These findings apply to developing economies with firm-level panel data covering medium-frequency windows. The self-selection result is specific to settings where moderate numbers of plants per industry allow identification of within-firm dynamics.

---

<a id="w2101547937"></a>
## Effect of trends on detrended fluctuation analysis

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2101547937)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2101547937)](https://openalex.org/W2101547937)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2103297114"></a>
## Effect of nonstationarities on detrended fluctuation analysis
**Plain Summary:** Nonstationarities in signals create misleading crossover scales in fluctuation analysis curves

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2103297114)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2103297114)](https://openalex.org/W2103297114)

- **Earlier Approaches & Context:** Detrended fluctuation analysis was designed for stationary signals, and real data frequently violate stationarity assumptions. Without knowing how each nonstationarity type alters the scaling exponent, researchers could not distinguish genuine correlation changes from artifacts.
- **What This Study Found:** In this study, the authors report that nonstationarities such as cutting, spiking, and varying local variance decompose the fluctuation analysis curve into correlated and random-jump components with distinct exponents. These components produce crossover scales that can mislead interpretation of the true correlation structure.
- **Tested Setting & Boundaries:** The analysis uses finite-length discrete signals examined across multiple box sizes in detrended fluctuation analysis. Crossover behavior spans small scales where the correlated component dominates, intermediate scales where the random-jump component dominates, and large scales where the correlated component re-emerges.
- **Reading Within Scope:** These findings apply to any setting where detrended fluctuation analysis is applied to signals that may contain nonstationarities such as abrupt shifts, spikes, or changing local variance. Researchers working with real-world time series should account for these distortions when interpreting scaling exponents.

---

<a id="w2109718988"></a>
## Margin-based Asset Pricing and Deviations from the Law of One Price
**Plain Summary:** Margin constraints change required returns beyond what standard risk models predict

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2109718988)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2109718988)](https://openalex.org/W2109718988)

- **Earlier Approaches & Context:** Ad hoc liquidity and volatility frictions documented empirical patterns of liquidity spirals but did not provide a general-equilibrium model where margin constraints generated testable pricing formulas. Limited arbitrage models treated price deviations as exogenous rather than deriving them from funding constraints.
- **What This Study Found:** In this study, the authors report that when margin constraints bind, securities' required returns depend on their margin requirements and not just their systematic risk. In normal times the margin parameter approaches zero and margin effects vanish, recovering the standard capital asset pricing model.
- **Tested Setting & Boundaries:** The model operates in a dynamic general-equilibrium regime where margin constraints bind during periods of funding stress. The framework assumes that in normal times the margin parameter approaches zero, at which point standard pricing results are recovered.
- **Reading Within Scope:** These findings apply to asset markets where margin constraints can bind during periods of funding stress, altering the relationship between risk and required returns. The model predicts specific conditions under which deviations from the law of one price should appear and disappear.

---

<a id="w2111404192"></a>
## General Education, Vocational Education, and Labor-Market Outcomes over the Lifecycle
**Plain Summary:** Vocational education boosts youth employment but the advantage reverses with age

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2111404192)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2111404192)](https://openalex.org/W2111404192)

- **Earlier Approaches & Context:** People selecting into vocational versus general education differ systematically on unobservables, so cross-sectional comparisons confound education-type effects with ability selection and cohort effects. This made causal identification of education-type effects impossible from simple comparisons alone.
- **What This Study Found:** In this study, the authors report that vocational education boosts youth employment but the advantage reverses with age because vocational skills become obsolete faster. This creates a life-cycle trade-off between early employment gains and later earnings losses for vocational-track workers.
- **Tested Setting & Boundaries:** The analysis uses cross-sectional micro data from 18 countries covering adults aged 16 to 65. The study exploits within-country variation in age cohorts and education types to identify lifecycle patterns.
- **Reading Within Scope:** These findings apply to labor markets across the 18 countries studied, where workers choose between vocational and general education pathways. The lifecycle trade-off is relevant for policy discussions about education investment and workforce training across different age groups.

---

<a id="w2112938220"></a>
## Disentangling the Channels of the 2007–09 Recession
**Plain Summary:** The 2007–09 recession reflected larger-than-usual shocks on familiar macro factors

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2112938220)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2112938220)](https://openalex.org/W2112938220)

- **Earlier Approaches & Context:** Vector autoregressions with 200 variables suffer from parameter proliferation, making them impractical for the large dataset required to identify the underlying shocks driving comovements across the macro economy. Naive dynamic factor models without pre-crisis calibration and formal break tests risk misidentifying structural changes.
- **What This Study Found:** In this study, the authors report that the 2007–09 recession was driven by larger-than-usual shocks on familiar macro factors, not by any new economic mechanism. Cross-sectional averaging across a large panel drives consistent factor estimation, and a clean temporal split at the fourth quarter of 2007 enables out-of-sample forecasting.
- **Tested Setting & Boundaries:** The analysis uses a large panel of approximately 200 series over roughly 200 quarters, where cross-sectional averaging supports consistent factor estimation. The out-of-sample forecasting regime uses a clean temporal split at the fourth quarter of 2007.
- **Reading Within Scope:** These findings apply to macroeconomic analysis of recessions using large-panel factor models. The conclusion that the recession reflected familiar mechanisms amplified in magnitude, rather than novel structural breaks, is specific to the factors and time period studied.

---

<a id="w2113107692"></a>
## Carry Trades and Global Foreign Exchange Volatility
**Plain Summary:** Currency carry trade returns reflect compensation for global exchange rate volatility risk

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2113107692)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2113107692)](https://openalex.org/W2113107692)

- **Earlier Approaches & Context:** Transaction costs were argued to be prohibitively important for carry trades, but the authors cannot confirm this explanation as a pervasive driver of the return pattern. Skewness was also proposed as a pervasive proxy for risk in currency markets, yet the authors find that global foreign exchange volatility provides a more central explanation.
- **What This Study Found:** In this study, the authors report that high-interest-rate currencies lose value when global foreign exchange volatility spikes unexpectedly, while low-interest-rate currencies profit during such episodes. This pattern explains carry trade returns as compensation for bearing global volatility risk rather than as a free lunch.
- **Tested Setting & Boundaries:** The authors use a panel of 48 currencies at monthly frequency, covering the period from November 1983 to August 2009. The sample spans multiple carry trade episodes, including those around 1986, 1992, 1997 and 1998, and 2006, as well as the global financial crisis.
- **Reading Within Scope:** These findings apply to international currency markets where investors borrow in low-interest-rate currencies and evaluate higher-interest-rate ones. The relationship between global foreign exchange volatility and carry trade returns holds across the tested period and currency panel.

---

<a id="w2114907228"></a>
## Indivisible labor and the business cycle
**Plain Summary:** Random labor supply generates large employment swings matching business cycle data

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2114907228)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2114907228)](https://openalex.org/W2114907228)

- **Earlier Approaches & Context:** Divisible-labor real-business-cycle models, as in Kydland and Prescott (1982) and Lucas (1977), assumed labor was continuously divisible across workers. This tied the aggregate elasticity of substitution between leisure across periods to the individual's elasticity, which could not be made large enough to generate hours variability exceeding productivity variability by the factor observed in U.S. data.
- **What This Study Found:** In this study, the authors report that replacing each worker's hours choice with a probability of working makes aggregate leisure linear, yielding infinite intertemporal substitution. This produces large employment-driven hours fluctuations that can match observed business cycle variability.
- **Tested Setting & Boundaries:** The authors tested the model using quarterly U.S. post-war macroeconomic data. The calibrated stochastic growth model used parameters from Kydland and Prescott (1982), with steady-state hours set at 0.53 and technology persistence at 0.95.
- **Reading Within Scope:** These findings apply to macroeconomic models of the business cycle that seek to explain labor input fluctuations. The indivisible-labor framework is relevant for any setting where employment and hours decisions are modeled at the individual worker level.

---

<a id="w2116047968"></a>
## The Empirics of Growth: An Update

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2116047968)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2116047968)](https://openalex.org/W2116047968)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2118248224"></a>
## Explaining Fixed Effects: Random Effects Modeling of Time-Series Cross-Sectional and Panel Data
**Plain Summary:** Within-between random effects model recovers fixed effects results with added flexibility

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2118248224)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2118248224)](https://openalex.org/W2118248224)

- **Earlier Approaches & Context:** Naive random effects assumed that covariates were uncorrelated with entity-specific effects, which routinely failed because time-varying covariates contained an entity-specific component correlated with the error term. This heterogeneity bias drove researchers away from random effects entirely. Plümper and Troeger's (2007) fixed effects vector decomposition could not extend to three or more levels.
- **What This Study Found:** In this study, the authors report that a properly specified within-between random effects model recovers everything fixed effects achieves plus higher-level inference and time-invariant effects. The approach decomposes covariates into within and between components to address the correlation problem.
- **Tested Setting & Boundaries:** The method was tested on finite panels with moderate numbers of entities and time periods, both balanced and unbalanced. Monte Carlo simulations with known data-generating-process parameters validated performance across varying degrees of covariate-residual correlation.
- **Reading Within Scope:** These findings apply to panel data analysis in economics and social sciences where researchers face moderate numbers of entities and time periods. The within-between random effects approach is relevant whenever fixed effects have been treated as the default estimation strategy.

---

<a id="w2123627601"></a>
## RCP2.6: exploring the possibility to keep global mean temperature increase below 2°C
**Plain Summary:** Limiting warming to two degrees requires immediate rapid emission cuts and negative emissions

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2123627601)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2123627601)](https://openalex.org/W2123627601)

- **Earlier Approaches & Context:** Prior stabilization-focused scenarios from the Intergovernmental Panel on Climate Change Fourth Assessment Report targeted radiative forcing levels but lacked integration across energy, land use, and climate systems. This made it impossible to capture feedbacks such as bioenergy land-use competition, climate impacts on agriculture, or long-term energy system inertia.
- **What This Study Found:** In this study, the authors report that limiting warming to 2 degrees Celsius is technically feasible only with immediate, rapid global emission cuts and negative emissions later this century. The analysis integrates energy system transitions, land-use change, and climate feedbacks under a single radiative forcing constraint.
- **Tested Setting & Boundaries:** The tested setting covers a century-scale global aggregate regime from 2000 to 2100 with decadal time steps. The model spans energy system transitions, land-use change, and climate feedbacks under a single radiative forcing constraint.
- **Reading Within Scope:** These findings apply to global aggregate climate policy analysis over century-scale time horizons. The integrated assessment framework is relevant for understanding the emission pathways required to meet long-term temperature targets.

---

<a id="w2123931028"></a>
## A Macroeconomic Model with a Financial Sector
**Plain Summary:** Financial agency frictions driven by expert net worth shape risk premia and allocation

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2123931028)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2123931028)](https://openalex.org/W2123931028)

- **Earlier Approaches & Context:** The contracting problem with continuous-time moral hazard was notoriously intractable because the expert's incentive constraint involved a first-order condition linking equity stake to the marginal benefit of diversion. Embedding this into a general-equilibrium macro model with aggregate shocks added further complexity that prior approaches could not resolve.
- **What This Study Found:** In this study, the authors report that agency frictions tighten when an expert's net worth falls, making aggregate net worth distribution the key state variable driving risk premia and capital allocation. The model operates in continuous-time general equilibrium with aggregate shocks.
- **Tested Setting & Boundaries:** The analysis operates in continuous-time general equilibrium with aggregate shocks. The expert's net worth share is a one-dimensional diffusion, or two-dimensional with intermediaries, and boundary behavior near zero determines whether the economy can converge.
- **Reading Within Scope:** These findings apply to macroeconomic models that incorporate financial sector agency frictions. The framework is relevant for understanding how net worth distribution affects risk premia and capital allocation in general equilibrium settings.

---

<a id="w2132482742"></a>
## Oil, Nontax Revenue, and the Redistributional Foundations of Regime Stability
**Plain Summary:** Governments use any non-tax revenue to buy political stability through redistribution

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2132482742)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2132482742)](https://openalex.org/W2132482742)

- **Earlier Approaches & Context:** Oil revenue received special attention because it is externally obtained and flows through state-owned enterprises, leading scholars to theorize about rentier states and oil's unique corrupting influence. This source-specific framing prevented recognition that oil's political effects are part of a broader pattern applicable to any non-tax revenue.
- **What This Study Found:** In this study, the authors report that governments use any revenue source that avoids taxing citizens—oil, foreign aid, or borrowing—to buy political stability through regime-appropriate redistributive strategies. The political consequences depend on the regime type, not on the specific revenue source.
- **Tested Setting & Boundaries:** The analysis uses a cross-sectional time-series panel of all countries with available data from the International Monetary Fund and Polity IV, spanning multiple decades with varying regime types and revenue compositions. The framework assumes governments act strategically to maintain power regardless of which non-tax revenue source they rely on.
- **Reading Within Scope:** These findings apply to cross-national governance settings where governments draw on non-tax revenue sources such as natural resource income, foreign aid, or borrowing. The framework speaks to how regime type shapes the redistributive strategies governments use to maintain political stability.

---

<a id="w2133073622"></a>
## Measuring the Effects of Monetary Policy: A Factor-Augmented Vector Autoregressive (FAVAR) Approach
**Plain Summary:** Adding latent factors from many series removes bias in monetary policy impact estimates

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2133073622)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2133073622)](https://openalex.org/W2133073622)

- **Earlier Approaches & Context:** Even Bayesian approaches that impose priors to accommodate more variables reach at most twenty variables, still far short of the hundreds of series central banks actually monitor. The assumption that monetary policy does not respond to variables outside the basic model left substantial omitted-variable bias unresolved.
- **What This Study Found:** In this study, the authors report that augmenting a small vector autoregression with latent factors extracted from a large panel of 120 macroeconomic series simultaneously removes omitted-variable bias in policy shocks and expands impulse-response coverage. The method uses dimension-reduction via factor extraction before estimation.
- **Tested Setting & Boundaries:** The approach operates in a finite-sample regime where the number of series can exceed the number of time periods, requiring dimension-reduction via factor extraction before model estimation. The method assumes that a manageable number of latent factors can capture the co-movement among the large set of macroeconomic variables.
- **Reading Within Scope:** These findings apply to macroeconomic settings where central banks and researchers need to measure the effects of monetary policy using large datasets. The method is relevant whenever the number of available macroeconomic series exceeds the number of observable time periods.

---

<a id="w2133207356"></a>
## The Effect of Financial Development on Convergence: Theory and Evidence
**Plain Summary:** Financial development must cross a threshold for poorer countries to catch up

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2133207356)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2133207356)](https://openalex.org/W2133207356)

- **Earlier Approaches & Context:** Prior growth models analyzed the effects of financial intermediation in Ak-style frameworks that made no distinction between investing in technology and investing in physical or human capital. Because of this, they could not capture the specific mechanism by which credit constraints interact with a country's distance from the technology frontier.
- **What This Study Found:** In this study, the authors report that a country's ability to converge to the world technology frontier depends on whether its financial development exceeds a critical threshold. Credit constraints bind harder the further behind the frontier a country falls, creating a nonlinear relationship between financial development and convergence.
- **Tested Setting & Boundaries:** The authors tested their theory using a multicountry cross-section spanning 71 countries over the period from 1960 to 1995. Countries in the sample ranged from near-frontier to extremely distant from the world technology frontier, with heterogeneous levels of financial development.
- **Reading Within Scope:** These findings apply to cross-country comparisons of economic growth and convergence, where nations differ widely in financial development and distance from the technology frontier. The threshold mechanism is relevant for understanding why some countries with similar starting points grow at very different rates.

---

<a id="w2134222252"></a>
## Job protection legislation and productivity growth in OECD countries
**Plain Summary:** Job protection legislation slows productivity growth mainly in layoff-intensive industries

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2134222252)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2134222252)](https://openalex.org/W2134222252)

- **Earlier Approaches & Context:** Employment protection legislation is bundled with every other country-level institution and policy—tax systems, product market regulation, wage bargaining structures, macroeconomic conditions—and all of these are unobserved or poorly measured. Any aggregate regression therefore attributes to employment protection whatever effect these confounded factors produce.
- **What This Study Found:** In this study, the authors report that employment protection legislation depresses productivity growth specifically in industries where firms would otherwise rely on layoffs to adjust their workforce, not uniformly across the economy. The effect varies across industries within the same country.
- **Tested Setting & Boundaries:** The analysis uses a cross-country, cross-industry panel of Organization for Economic Co-operation and Development countries, with samples of 11 and 16 countries over multi-year periods. Industry-level total factor productivity data come from the non-agricultural business sector, excluding financial intermediation.
- **Reading Within Scope:** These findings apply to Organization for Economic Co-operation and Development countries and their non-agricultural business sectors. The industry-level approach is relevant for understanding how employment protection legislation affects productivity differently across sectors within the same economy.

---

<a id="w2135282243"></a>
## Universal and Nonuniversal Properties of Cross Correlations in Financial Time Series
**Plain Summary:** Most of the stock cross-correlation matrix is random noise, not real signal

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2135282243)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2135282243)](https://openalex.org/W2135282243)

- **Earlier Approaches & Context:** There is no known algorithm to calculate the interaction strength between two companies, and every pair should interact either directly or indirectly. This made it impossible to tell whether a measured correlation reflected genuine economic linkage or was pure noise arising from finite data.
- **What This Study Found:** In this study, the authors report that most of the 1000-by-1000 stock cross-correlation matrix is random-matrix noise, with only a few largest eigenvalues carrying genuine market signal. The analysis operates in a finite-dimensional random matrix regime where the ratio of observations to dimensions is approximately 6.448.
- **Tested Setting & Boundaries:** The analysis uses a finite-dimensional random matrix regime with 1000 stocks and a ratio of observations to dimensions of approximately 6.448. Infinite-dimensional random matrix theory predictions require finite-size corrections to apply accurately in this setting.
- **Reading Within Scope:** These findings apply to large-scale financial market analysis involving cross-correlations among many stocks. The random matrix framework is relevant whenever researchers or practitioners need to distinguish genuine co-movement from statistical noise in high-dimensional financial data.

---

<a id="w2138540172"></a>
## The Fine Structure of Asset Returns: An Empirical Investigation
**Plain Summary:** Pure jump processes with infinite activity can fully replace diffusion in asset-return modeling

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2138540172)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2138540172)](https://openalex.org/W2138540172)

- **Earlier Approaches & Context:** Pure diffusion models, such as the Black-scholes framework and Merton's 1973 extension, imposed pathwise continuity on return paths. This directly contradicted observed return distributions exhibiting fat tails and excess kurtosis, leaving them unable to capture the empirical fine structure of asset returns.
- **What This Study Found:** In this study, the authors report that pure jump processes belonging to the Cgmy class — which have infinite activity but finite variation — can fully replace diffusion components in modeling asset returns at fine time scales. The authors demonstrate that these processes account for the empirical fine structure without requiring a separate continuous component.
- **Tested Setting & Boundaries:** The authors tested this using fine time-scale return data for equity indices, individual stocks, and gold. Option prices across moneyness levels were used for risk-neutral parameter estimation, and the analysis was bounded to daily and sub-daily return horizons.
- **Reading Within Scope:** These findings apply to the modeling of asset returns at fine time scales, including daily and sub-daily horizons. The results pertain to equity indices, individual stocks, and gold return data, as well as option pricing contexts where risk-neutral parameters are estimated.

---

<a id="w2144031751"></a>
## Real-Time Measurement of Business Conditions
**Plain Summary:** Single latent daily factor from mixed-frequency data enables real-time business cycle measurement

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2144031751)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2144031751)](https://openalex.org/W2144031751)

- **Earlier Approaches & Context:** Big-data dynamic factor models applied to mixed-frequency data did not address the mixed-frequency filtering problem. Boivin and Ng (2006) showed that simply adding more variables does not necessarily improve factor extraction quality.
- **What This Study Found:** In this study, the authors report that a single latent daily factor extracted via Kalman filtering of mixed-frequency stock and flow data gives real-time business cycle measurement without temporal-aggregation bias. The approach operates in a large-sample time-series regime with approximately 16,000+ daily observations and 93 state variables.
- **Tested Setting & Boundaries:** The method was tested in a large-sample time-series regime with approximately 16,000+ daily observations, 93 state variables, and mixed-frequency data spanning daily to quarterly horizons. The approach assumes a single latent factor structure and relies on Kalman filtering to reconcile the different sampling frequencies.
- **Reading Within Scope:** These findings apply to real-time measurement of business conditions using mixed-frequency macroeconomic and financial data. The method is suited to large-sample time-series settings where daily, weekly, and quarterly data must be combined without temporal-aggregation bias.

---

<a id="w2145038697"></a>
## The Productivity Advantages of Large Cities: Distinguishing Agglomeration From Firm Selection
**Plain Summary:** Firm selection and agglomeration leave distinct fingerprints across the productivity distribution

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2145038697)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2145038697)](https://openalex.org/W2145038697)

- **Earlier Approaches & Context:** Pure agglomeration-economy models could explain higher average productivity in large cities but could not rule out firm selection as an alternative or complementary explanation. Both mechanisms produce the same mean-level prediction, making them indistinguishable using averages alone.
- **What This Study Found:** In this study, the authors report that firm selection and agglomeration economies leave distinct fingerprints on different parts of the productivity distribution, enabling their separate identification via quantile comparison. The analysis used cross-sectional firm-level data from France covering 153,130 firms between 1994 and 2002.
- **Tested Setting & Boundaries:** The authors used cross-sectional firm-level data within a single country (France, 1994–2002, covering 153,130 firms). City size varied by population or employment density, and productivity was estimated via production-function residuals, bounding the analysis to within-country variation.
- **Reading Within Scope:** These findings apply to the study of productivity differences across cities within a single country. The method of quantile comparison is relevant wherever agglomeration economies and firm selection may jointly influence firm-level productivity distributions.

---

<a id="w2145277461"></a>
## Are Choice Experiments Incentive Compatible? A Test with Quality Differentiated Beef Steaks
**Plain Summary:** Hypothetical choice experiments overstate total willingness-to-pay but preserve marginal valuations

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2145277461)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2145277461)](https://openalex.org/W2145277461)

- **Earlier Approaches & Context:** The Random Parameters Logit jointly tests equality of taste parameters and scale, so a rejection cannot isolate whether the difference stems from a genuine preference shift or from different error-variance structures across treatments. Within-subject designs comparing real and hypothetical choices by the same individuals risk that participation in one treatment alters behavior in the other.
- **What This Study Found:** In this study, the authors report that hypothetical choice experiments overstate total willingness-to-pay by roughly 1.2 times but preserve marginal valuations for quality attributes, making them reliable for relative comparisons. The test used a between-subjects design with 67 real-payment subjects and 37 hypothetical subjects choosing among quality-differentiated beef steaks.
- **Tested Setting & Boundaries:** The study operated in a finite-sample regime with 67 real-payment subjects and 37 hypothetical subjects, choosing among quality-differentiated beef steaks as a single private good category. Statistical power is limited for detecting small marginal willingness-to-pay differences given the sample sizes.
- **Reading Within Scope:** These findings apply to choice experiments involving private goods where researchers compare hypothetical and real payment settings. The results are most relevant for studies assessing whether hypothetical elicitation methods can reliably capture relative quality-attribute valuations.

---

<a id="w2148440443"></a>
## The behavioralist as tax collector: Using natural field experiments to enhance tax compliance
**Plain Summary:** Adding a social-norm sentence to tax reminder letters accelerated overdue payments

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2148440443)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2148440443)](https://openalex.org/W2148440443)

- **Earlier Approaches & Context:** Prior field experiments on tax compliance focused on the initial declare-or-evade decision rather than post-declaration payment timing. These experiments concluded that message framing did not shift compliance behavior, likely because the behavioral lever they tested was misaligned with the actual decision point.
- **What This Study Found:** In this study, the authors report that adding a single social-norm sentence to a routine tax reminder letter accelerated overdue payments among over 200,000 UK taxpayers by 5.1 percentage points. The experiments used large natural field samples exceeding 100,000 per experiment with moderate baseline payment rates around 40 percent.
- **Tested Setting & Boundaries:** The study used large-sample natural field experiments with over 100,000 participants per experiment and binary payment outcomes. Observation windows ranged from 23 to 70 days, where treatment effects are detectable but may decay over longer horizons.
- **Reading Within Scope:** These findings apply to tax compliance contexts where taxpayers have already declared but have not yet paid. The results are relevant to government revenue agencies designing reminder communications for overdue payments at scale.

---

<a id="w2149530077"></a>
## Understanding the Effects of Government Spending on Consumption
**Plain Summary:** Adding hand-to-mouth consumers to sticky-price models explains post-spending consumption rises

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2149530077)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2149530077)](https://openalex.org/W2149530077)

- **Earlier Approaches & Context:** In the textbook new Keynesian model, all consumers are forward-looking Ricardian agents who smooth consumption through capital markets. Even with sticky prices, the Euler equation ties consumption to expected future real interest rates rather than to current employment or wages, so the model cannot generate the observed consumption response.
- **What This Study Found:** In this study, the authors report that adding a fraction of hand-to-mouth consumers—those who spend their entire current income—to a sticky-price dynamic stochastic general equilibrium model allows consumption to rise after government spending shocks. This result matches the empirical data.
- **Tested Setting & Boundaries:** The analysis uses post-war U.S. quarterly data and examines moderate government spending shocks. The tested regime places the model between pure real business cycle assumptions (flexible prices, balanced budgets) and pure Is-lm assumptions (no micro-foundations), with sticky prices and deficit financing both active.
- **Reading Within Scope:** These findings apply to macroeconomic models of fiscal policy in advanced economies where a meaningful share of consumers live paycheck to paycheck. The results are relevant for understanding how government spending affects aggregate consumption in settings with sticky prices and deficit-financed spending.

---

<a id="w2152110580"></a>
## The Effects of Quantitative Easing on Interest Rates: Channels and Implications for Policy
**Plain Summary:** Quantitative easing works through multiple channels affecting different asset classes differently

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2152110580)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2152110580)](https://openalex.org/W2152110580)

- **Earlier Approaches & Context:** Focusing solely on Treasury rates as the policy target and transmission mechanism meant that effects on less safe assets could not be observed. Mortgage-backed security purchases in the first round of quantitative easing were crucial for lowering mortgage-backed security yields and corporate credit risk, effects invisible from Treasury rates alone.
- **What This Study Found:** In this study, the authors report that quantitative easing operates through multiple distinct channels, each affecting different asset classes depending on which assets the central bank purchases. The identified channels include signaling, duration risk, liquidity, safety, default risk, prepayment risk, and inflation.
- **Tested Setting & Boundaries:** The analysis uses a short-window event-study regime with two-day announcement windows during large-scale unconventional monetary policy operations. The setting involves a zero-lower-bound environment with multiple simultaneous asset purchase programs.
- **Reading Within Scope:** These findings apply to central banks operating in environments where conventional interest rate policy has reached its effective lower bound. The multi-channel framework is relevant for understanding how large-scale asset purchases transmit across different segments of credit and bond markets.

---

<a id="w2158530592"></a>
## The Time for Austerity: Estimating the Average Treatment Effect of Fiscal Policy
**Plain Summary:** Correcting selection bias reveals austerity is far more contractionary than naive estimates suggest

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2158530592)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2158530592)](https://openalex.org/W2158530592)

- **Earlier Approaches & Context:** The standard local projections approach with ordinary least squares regressed future gross domestic product changes on changes in the cyclically-adjusted primary balance. This produced a positive multiplier suggesting austerity was expansionary, a result driven entirely by boom periods and confounded by the endogenous selection of consolidation episodes.
- **What This Study Found:** In this study, the authors report that correcting for the systematic differences between countries that consolidate and those that does reveals austerity is far more damaging than naive estimates suggest. The average treatment effect of fiscal consolidation on output is substantially more contractionary once selection bias is addressed.
- **Tested Setting & Boundaries:** The analysis uses observational time-series macroeconomic data across countries and years, with finite samples and no randomized assignment. The method operates in a setting where treatment is predictable from observables, with an area under the curve of approximately 0.82, meaning naive estimators are biased by confounding.
- **Reading Within Scope:** These findings apply to cross-country macroeconomic analyses of fiscal consolidation episodes. The method addresses a general challenge in observational fiscal policy research where the decision to consolidate is itself correlated with economic conditions.

---

<a id="w2163287725"></a>
## New Evidence on the Interest Rate Effects of Budget Deficits and Debt
**Plain Summary:** Forward-looking fiscal projections isolate the causal effect of deficits on interest rates

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2163287725)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2163287725)](https://openalex.org/W2163287725)

- **Earlier Approaches & Context:** Regressing interest rates on contemporaneous actual deficit and debt data left researchers unable to isolate the causal direction from deficits to rates. Deficits, debt, and interest rates are all simultaneously determined by the business cycle, monetary policy, and other macroeconomic forces.
- **What This Study Found:** In this study, the authors report that using forward-looking fiscal projections—specifically Congressional Budget Office and Office of Management and Budget projection vintages—as the regressor cleanly separates the causal effect of fiscal policy on interest rates. This approach avoids the confounding influence of the business cycle and monetary policy.
- **Tested Setting & Boundaries:** The analysis uses U.S. post-war quarterly data with overlapping Congressional Budget Office and Office of Management and Budget projection vintages. Sample robustness is checked for the period after 1987, covering the Volcker era, in a regime where automatic stabilizers and monetary easing are active simultaneously.
- **Reading Within Scope:** These findings apply to the study of fiscal policy effects in advanced economies with transparent, forward-looking budget projection institutions. The method is relevant for any setting where automatic stabilizers and monetary policy responses operate alongside fiscal changes.

---

<a id="w2163504005"></a>
## A risk-factor model foundation for ratings-based bank capital rules
**Plain Summary:** Ratings-based bank capital charges are portfolio-invariant only under a single-factor regime

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2163504005)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2163504005)](https://openalex.org/W2163504005)

- **Earlier Approaches & Context:** Direct application of portfolio credit models such as Creditmetrics, Creditrisk+, and Creditportfolioview to derive fixed ratings-based capital charges inherently produced interdependent charges. Correlations across obligors arise from common systematic risk factors, making the marginal capital contribution of any single instrument depend on which other instruments share the portfolio.
- **What This Study Found:** In this study, the authors report that ratings-based capital charges become portfolio-invariant if and only if a single systematic factor drives all correlations and no single exposure dominates the portfolio. This provides a risk-factor model foundation for understanding when ratings-based rules can serve as reliable capital standards.
- **Tested Setting & Boundaries:** The analysis operates in an asymptotic regime where the number of exposures approaches infinity, with finite granularity corrections of order beta divided by n for realistic finite portfolios. The results hold under a single-factor regime with conditional independence among obligors.
- **Reading Within Scope:** These findings apply to the design of ratings-based bank capital regulation, particularly in contexts where portfolio credit risk is driven predominantly by a single systematic factor. The results clarify the conditions under which simplified capital rules can approximate full portfolio risk models.

---

<a id="w2166516851"></a>
## Social Image and the 50-50 Norm: A Theoretical and Experimental Analysis of Audience Effects
**Plain Summary:** Image concerns, not pure fairness, drive the equal-split norm in giving games

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2166516851)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2166516851)](https://openalex.org/W2166516851)

- **Earlier Approaches & Context:** Pure altruism and fairness-preference models, such as those by Fehr and Schmidt (1999) and Bolton and Ockenfels (2000), relied on differentiable utility functions. These models could only reconcile with the observed equal-split norm by assuming the utility function was fortuitously kinked at equal division, or that the distribution of preferences contained gaps and atoms, or that dictators were boundedly rational—none of which were theoretically satisfying or predictive.
- **What This Study Found:** In this study, the authors report that the equal-split norm in the dictator game is driven by people's desire to be perceived as fair, rather than by intrinsic fairness alone. The results hold under a finite type space with a continuous distribution, without requiring any asymptotic regime.
- **Tested Setting & Boundaries:** The analysis uses a finite type space with a continuous distribution and does not rely on any asymptotic regime. The results hold for any population distribution satisfying the sufficient-fairness condition where the threshold exceeds a specified baseline value.
- **Reading Within Scope:** These findings apply to economic settings involving strategic giving or allocation decisions where individuals are aware of an audience. The results speak to how social image concerns shape behavior in situations where people's choices may be observed by others.

---

<a id="w2167683892"></a>
## Urban Growth and Transportation
**Plain Summary:** Road building drives city population growth more than simple regressions suggest

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2167683892)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2167683892)](https://openalex.org/W2167683892)

- **Earlier Approaches & Context:** Naive ordinary least squares regression of population growth on road stock across cities suffers from simultaneous causation, because cities build roads because they expect to grow and they grow partly because they have roads. This yields an elasticity of only 0.042 to 0.052 instead of the true causal effect.
- **What This Study Found:** In this study, the authors report that a 10% increase in a city's road stock causally drives about a 2% population increase over 20 years. Naive regression captures less than a quarter of this effect due to endogeneity bias.
- **Tested Setting & Boundaries:** The analysis uses a medium-run 20-year cross-city panel regime across 275 US Metropolitan Statistical Areas. Agglomeration forces and commuting-cost adjustments operate, but long-run equilibrium has not yet been reached.
- **Reading Within Scope:** These findings apply to medium-run urban growth dynamics within the United States, where road infrastructure and population interact over roughly 20-year horizons. They speak to transportation planning in growing metropolitan regions rather than long-run steady-state outcomes.

---

<a id="w2168503902"></a>
## Weak and strong cross‐section dependence and estimation of large panels
**Plain Summary:** A clean way to separate weak and strong cross-section dependence in large panels

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2168503902)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2168503902)](https://openalex.org/W2168503902)

- **Earlier Approaches & Context:** Without a stationarity-free definition that cleanly separates a finite number of strong factors from an infinite number of weak factors, researchers could not extend common correlated effects estimators to infinite-factor settings. This blocked theoretical justification for panel regression under mixed factor structures.
- **What This Study Found:** In this study, the authors report that cross-section dependence splits cleanly into weak and strong by checking whether granular weighted averages converge to zero in quadratic mean as the number of cross-sectional units grows. This classification does not require stationarity.
- **Tested Setting & Boundaries:** The framework uses large cross-sectional asymptotics with the time dimension fixed or growing slowly. The classification is pointwise in time, making it applicable to both stationary and non-stationary processes.
- **Reading Within Scope:** These findings apply to large-panel econometric settings where cross-sectional units may be interdependent through unobserved common factors. The classification is relevant for choosing appropriate estimation methods in macroeconomic and financial panel data.

---

<a id="w2168605160"></a>
## Increasing Returns and Long-Run Growth
**Plain Summary:** Knowledge spillovers can sustain long-run growth in a competitive model

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2168605160)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2168605160)](https://openalex.org/W2168605160)

- **Earlier Approaches & Context:** Frank Knight objected that increasing returns external to the firm were vacuous without a concrete mechanism specifying how they arise and how they feed into a well-defined equilibrium. This left no operational model to test or build upon. Earlier models with increasing returns to scale still assumed diminishing marginal product of the key input.
- **What This Study Found:** In this study, the authors report that knowledge as a production input has increasing marginal productivity, so a competitive-equilibrium model with externalities can generate sustained, even accelerating, long-run growth without exogenous technological change. The model was published in 1986.
- **Tested Setting & Boundaries:** The model operates in continuous-time infinite-horizon dynamic optimization with globally convex aggregate production. It applies to a regime where knowledge-driven increasing returns dominate, relevant to long-run secular growth rather than short-run fluctuations.
- **Reading Within Scope:** These findings apply to long-run economic growth theory where knowledge accumulation and spillovers are central. They are relevant for understanding sustained growth in competitive markets with externalities, not for explaining short-run business cycles.

---

<a id="w2169107902"></a>
## LAG Length Selection and the Construction of Unit Root Tests with Good Size and Power
**Plain Summary:** Standard lag selection rules fail for unit root tests with persistent errors

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2169107902)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2169107902)](https://openalex.org/W2169107902)

- **Earlier Approaches & Context:** The standard augmented Dickey-fuller test suffers severe size distortions regardless of sample size when the moving-average root is near −0.8, with rejection rates reaching 100%. No lag length yields acceptable size for the generalized least squares version of the test even at 250 observations.
- **What This Study Found:** In this study, the authors report that standard information criteria underfit unit root tests with negatively autocorrelated errors because their linear lag penalty misses the true nonlinear bias cost. They propose a corrected lag selection procedure that accounts for this nonlinear structure.
- **Tested Setting & Boundaries:** The analysis operates in a finite-sample regime with sample sizes between 100 and 250 observations. It uses a local-to-unity asymptotic framework where the lag order scales with the square root of the sample size and the moving-average root approaches −1 at a rate of 1 over the sample size.
- **Reading Within Scope:** These findings apply to applied time-series work where unit root tests are conducted on samples of moderate length and errors may exhibit strong negative autocorrelation. They are relevant for macroeconomic and financial data where near-unit-root behavior is common.

---

<a id="w2169471158"></a>
## Scaling of the distribution of fluctuations of financial market indices
**Plain Summary:** Stock market return fluctuations follow a power law with exponent near three

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2169471158)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2169471158)](https://openalex.org/W2169471158)

- **Earlier Approaches & Context:** The Lévy stable distribution model, introduced by Mandelbrot, requires a tail exponent below 2, which implies infinite variance. That model also demands exact distributional stability under summation, but observed return distributions converge to a Gaussian shape at large time scales, which is incompatible with true stability.
- **What This Study Found:** In this study, the authors report that the return distributions of the Standard & Poor's 500 index follow a power law with an exponent of approximately 3 at short time scales. Because this exponent exceeds 2, the distributions fall outside the domain of stable laws, and the authors identify long-range volatility correlations as the mechanism behind the observed scaling.
- **Tested Setting & Boundaries:** The analysis covers daily return data spanning 1926 to 1996, drawn from three separate databases. Short time scales of up to 4 days show the power-law regime, while at time scales of 4 days or more the distributions cross over toward Gaussian convergence.
- **Reading Within Scope:** These findings apply to the scaling behavior of stock market index return distributions, specifically the Standard & Poor's 500, at daily and sub-daily time horizons. The results speak to the statistical structure of financial market fluctuations rather than to any particular trading strategy or policy.

---

<a id="w2171357716"></a>
## Stabilizing greenhouse gas concentrations at low levels: an assessment of reduction strategies and costs

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2171357716)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2171357716)](https://openalex.org/W2171357716)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2185580901"></a>
## Monetary Policy and the Redistribution Channel
**Plain Summary:** Rate cuts redistribute wealth from creditors to debtors, amplifying demand

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2185580901)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2185580901)](https://openalex.org/W2185580901)

- **Earlier Approaches & Context:** Representative-agent New Keynesian models assume a single agent, which hides all balance-sheet heterogeneity. As a result, these models cannot explain why rate cuts have different effects on debtors versus creditors, nor why the aggregate response depends on the distribution of assets and liabilities across households.
- **What This Study Found:** In this study, the authors report that expansionary monetary shocks that lower real interest rates redistribute wealth from creditors to debtors. This redistribution amplifies aggregate demand beyond what standard substitution effects alone would predict, providing a channel that heterogeneous-agent models capture but representative-agent models miss.
- **Tested Setting & Boundaries:** The analysis considers small transitory perturbations around a steady state in a representative or heterogeneous-agent New Keynesian framework with separable preferences. The results hold within this local, linearized setting and do not extend to large or persistent policy regime changes.
- **Reading Within Scope:** These findings apply to the transmission of monetary policy in models that account for heterogeneous balance sheets across households. They speak to how interest rate changes affect aggregate demand through wealth redistribution between debtors and creditors, within a New Keynesian framework.

---

<a id="w2188313221"></a>
## Decomposing Wage Distributions Using Recentered Influence Function Regressions
**Plain Summary:** A simple regression method decomposes any distributional statistic across groups

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2188313221)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2188313221)](https://openalex.org/W2188313221)

- **Earlier Approaches & Context:** The standard Oaxaca-blinder decomposition relies on a linear conditional expectation assumption, which yields consistent estimates only for means. For non-linear functionals like quantiles or the Gini coefficient, the conditional expectation is not linear in covariates, producing inconsistent estimates.
- **What This Study Found:** In this study, the authors report that by treating the Recentered Influence Function as the regression dependent variable, standard linear decomposition techniques can be applied to any non-linear distributional statistic. This allows researchers to use familiar regression tools to decompose quantiles, inequality measures, and other complex features of wage distributions.
- **Tested Setting & Boundaries:** The method is tested in a finite-sample cross-sectional decomposition setting with two groups. The asymptotic validity of the resulting regression coefficients holds under standard regularity conditions on the density and covariate distributions.
- **Reading Within Scope:** These findings apply to empirical wage decomposition analysis, where researchers need to compare non-linear distributional features such as quantiles or inequality measures across groups. The method is relevant wherever standard linear decomposition assumptions break down.

---

<a id="w2207093475"></a>
## Trade Liberalization and Labor Market Dynamics
**Plain Summary:** Trade liberalization drives large labor reallocation shaped by mobility costs and skills

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2207093475)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2207093475)](https://openalex.org/W2207093475)

- **Earlier Approaches & Context:** Earlier models abstracted from worker self-selection into sectors based on unobservable wage components, leaving a key source of worker heterogeneity unmodeled. Other approaches assumed short-run adjustment speeds that did not reflect the real frictions governing how quickly workers move between sectors.
- **What This Study Found:** In this study, the authors report that trade liberalization produces large labor reallocation, but the speed and welfare consequences are governed by heterogeneous mobility costs and imperfect skill transferability rather than by aggregate factor endowments. Workers do not move costlessly between sectors, and the skills they carry do not transfer perfectly.
- **Tested Setting & Boundaries:** The analysis uses Brazil's formal labor market from 1995 to 2005, a period of significant trade liberalization. The data draw on a matched employer-employee census with 1,000 individuals sampled per cohort and skill level, capturing detailed worker transitions across sectors.
- **Reading Within Scope:** These findings apply to labor market dynamics in developing economies undergoing trade liberalization, particularly where formal sector data on worker transitions are available. The results highlight the role of individual-level frictions rather than aggregate endowments in shaping adjustment to open trade.

---

<a id="w2243162768"></a>
## Debt and growth: New evidence for the euro area

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2243162768)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2243162768)](https://openalex.org/W2243162768)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2253894436"></a>
## Monetary Policy According to HANK

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2253894436)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2253894436)](https://openalex.org/W2253894436)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2256159506"></a>
## Imported Inputs and Productivity

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2256159506)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2256159506)](https://openalex.org/W2256159506)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2308240053"></a>
## New provincial CO2 emission inventories in China based on apparent energy consumption data and updated emission factors

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2308240053)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2308240053)](https://openalex.org/W2308240053)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2600886898"></a>
## Does deposit insurance increase banking system stability? An empirical investigation

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2600886898)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2600886898)](https://openalex.org/W2600886898)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2605537144"></a>
## The Transmission of Monetary Policy Shocks

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2605537144)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2605537144)](https://openalex.org/W2605537144)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2694190980"></a>
## Volatility estimation for Bitcoin: A comparison of GARCH models

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2694190980)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2694190980)](https://openalex.org/W2694190980)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2740288336"></a>
## Does Bitcoin hedge global uncertainty? Evidence from wavelet-based quantile-in-quantile regressions

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2740288336)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2740288336)](https://openalex.org/W2740288336)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2750722266"></a>
## Are Ideas Getting Harder to Find?

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2750722266)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2750722266)](https://openalex.org/W2750722266)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2766062770"></a>
## Interest Rate Pass-Through: Mortgage Rates, Household Consumption, and Voluntary Deleveraging

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2766062770)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2766062770)](https://openalex.org/W2766062770)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2781604507"></a>
## Structural Change in a Multisector Model of Growth

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2781604507)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2781604507)](https://openalex.org/W2781604507)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2788667447"></a>
## The Determinants of Credit Default Swap Premia

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2788667447)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2788667447)](https://openalex.org/W2788667447)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2887416572"></a>
## Anticompetitive Effects of Common Ownership

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2887416572)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2887416572)](https://openalex.org/W2887416572)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2889654885"></a>
## On Theories Explaining the Success of the Gravity Equation

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2889654885)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2889654885)](https://openalex.org/W2889654885)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2890811553"></a>
## How to Compete: The Impact of Workplace Practices and Information Technology on Productivity

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2890811553)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2890811553)](https://openalex.org/W2890811553)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w2964383261"></a>
## The Rise of Market Power and the Macroeconomic Implications*

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W2964383261)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W2964383261)](https://openalex.org/W2964383261)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3017452399"></a>
## Refined Measures of Dynamic Connectedness based on Time-Varying Parameter Vector Autoregressions

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3017452399)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3017452399)](https://openalex.org/W3017452399)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3023230042"></a>
## The Economics of Density: Evidence From the Berlin Wall

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3023230042)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3023230042)](https://openalex.org/W3023230042)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3111554765"></a>
## Optimal Sticky Prices under Rational Inattention

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3111554765)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3111554765)](https://openalex.org/W3111554765)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3121179614"></a>
## Does corporate governance matter in competitive industries?

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3121179614)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3121179614)](https://openalex.org/W3121179614)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3121333276"></a>
## Measuring skill in the mutual fund industry

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3121333276)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3121333276)](https://openalex.org/W3121333276)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3121401171"></a>
## Illiquidity and stock returns: cross-section and time-series effects

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3121401171)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3121401171)](https://openalex.org/W3121401171)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3121504762"></a>
## Why are foreign firms listed in the U.S. worth more?

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3121504762)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3121504762)](https://openalex.org/W3121504762)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3121584992"></a>
## Political uncertainty and investment: Causal evidence from U.S. gubernatorial elections

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3121584992)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3121584992)](https://openalex.org/W3121584992)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3121807858"></a>
## Bank competition and stability: Cross-country heterogeneity

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3121807858)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3121807858)](https://openalex.org/W3121807858)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3121847382"></a>
## Intangible capital and the investment-q relation

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3121847382)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3121847382)](https://openalex.org/W3121847382)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3121886650"></a>
## Pricing the term structure with linear regressions

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3121886650)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3121886650)](https://openalex.org/W3121886650)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3121912031"></a>
## Outreach and Efficiency of Microfinance Institutions

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3121912031)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3121912031)](https://openalex.org/W3121912031)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3122199124"></a>
## Using Experimental Economics to Measure Social Capital and Predict Financial Decisions

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3122199124)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3122199124)](https://openalex.org/W3122199124)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3122247972"></a>
## Housing Market Spillovers: Evidence from an Estimated DSGE Model

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3122247972)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3122247972)](https://openalex.org/W3122247972)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3122460317"></a>
## Oil price shocks and real GDP growth: empirical evidence for some OECD countries

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3122460317)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3122460317)](https://openalex.org/W3122460317)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3122471154"></a>
## Inequality and Unemployment in a Global Economy

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3122471154)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3122471154)](https://openalex.org/W3122471154)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3122665146"></a>
## Capital flows, push versus pull factors and the global financial crisis

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3122665146)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3122665146)](https://openalex.org/W3122665146)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3123190515"></a>
## Understanding Social Preferences with Simple Tests

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3123190515)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3123190515)](https://openalex.org/W3123190515)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3123548262"></a>
## Natural catastrophe insurance: How should the government intervene?

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3123548262)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3123548262)](https://openalex.org/W3123548262)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3123568397"></a>
## The Political Resource Curse

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3123568397)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3123568397)](https://openalex.org/W3123568397)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3123780046"></a>
## Macroprudential Policy, Countercyclical Bank Capital Buffers, and Credit Supply: Evidence from the Spanish Dynamic Provisioning Experiments

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3123780046)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3123780046)](https://openalex.org/W3123780046)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3123807625"></a>
## Social Preferences, Beliefs, and the Dynamics of Free Riding in Public Goods Experiments

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3123807625)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3123807625)](https://openalex.org/W3123807625)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3123834602"></a>
## Global, local, and contagious investor sentiment

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3123834602)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3123834602)](https://openalex.org/W3123834602)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3123957507"></a>
## Resurrecting the (C)CAPM: A Cross‐Sectional Test When Risk Premia Are Time‐Varying

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3123957507)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3123957507)](https://openalex.org/W3123957507)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3124008157"></a>
## Innovation and spillovers in regions: Evidence from European patent data

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3124008157)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3124008157)](https://openalex.org/W3124008157)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3124097536"></a>
## An area-wide model for the euro area

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3124097536)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3124097536)](https://openalex.org/W3124097536)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3124914874"></a>
## Testing for Indeterminacy: An Application to U.S. Monetary Policy

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3124914874)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3124914874)](https://openalex.org/W3124914874)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3125133634"></a>
## From Physical to Human Capital Accumulation: Inequality and the Process of Development

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3125133634)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3125133634)](https://openalex.org/W3125133634)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3125147766"></a>
## Finance and the sources of growth

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3125147766)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3125147766)](https://openalex.org/W3125147766)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3125250209"></a>
## Negative equity and foreclosure: Theory and evidence

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3125250209)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3125250209)](https://openalex.org/W3125250209)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3125604427"></a>
## Does innovation stimulate employment? A firm-level analysis using comparable micro-data from four European countries

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3125604427)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3125604427)](https://openalex.org/W3125604427)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3125971667"></a>
## Integration versus Outsourcing in Industry Equilibrium

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3125971667)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3125971667)](https://openalex.org/W3125971667)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w3125984145"></a>
## Arbitrage Asymmetry and the Idiosyncratic Volatility Puzzle

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W3125984145)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W3125984145)](https://openalex.org/W3125984145)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w4224990248"></a>
## Artificial Intelligence and Jobs: Evidence from Online Vacancies

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W4224990248)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W4224990248)](https://openalex.org/W4224990248)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w4391428419"></a>
## Sustainability limits needed for CO 2 removal

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W4391428419)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W4391428419)](https://openalex.org/W4391428419)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w7171361808"></a>
## Can LLMs Replace Economic Choice Prediction Labs? The Case of Language-based Persuasion Games

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W7171361808)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W7171361808)](https://openalex.org/W7171361808)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w8131331"></a>
## WTO Accession and Performance of Chinese Manufacturing Firms

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W8131331)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W8131331)](https://openalex.org/W8131331)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---

<a id="w935381980"></a>
## Decoupling global environmental pressure and economic growth: scenarios for energy use, materials use and carbon emissions

- **Interactive Visual Card:** [View on Clover Atlas](https://cloverframework.com/atlas/?story=W935381980)
- **Original Paper / Trial:** [Primary Paper (OpenAlex:W935381980)](https://openalex.org/W935381980)

- **Published Research Study:** Open the original research paper link below to inspect the authors' primary methods, data, and findings.

---
