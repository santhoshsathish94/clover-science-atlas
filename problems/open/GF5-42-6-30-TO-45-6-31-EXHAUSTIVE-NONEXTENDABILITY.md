# Exhaustive Proof in `PG(5, 5)`: 3-Step Non-Extendability of Optimal `DG1 [42, 6, 30]_5` to `[45, 6, 31]_5`

- **Target Open Gap:** On `codetables.de` and the University of Bayreuth `GF(5)` bounds table, `[45, 6]_5` has open minimum-distance gap **`lb = 30 .. ub = 32`**, where `lb = 30` is obtained passively from Daskalov & Gulliver's optimal degree-2 quasi-cyclic **`[42, 6, 30]_5`** code (`DG1`, `lb = ub = 30`) without gaining distance across columns `43..45`.
- **Question Tested:** Can `DG1 [42, 6, 30]_5` be extended by *any* 3-column multiset $\{c_1, c_2, c_3\} \subseteq \mathrm{PG}(5, 5)$ (out of all $inom{3906 + 3 - 1}{3} = inom{3908}{3} = \mathbf{9,939,829,956}$ multisets) to a **`[45, 6, 31]_5`** code?

---

## 1. Exact Combinatorial Count & Automorphism Completeness (`1,419,249,006` Tuples Covering All `9,939,829,956` Multisets)
- Generic floating-point MIP (`scipy.optimize.milp` / `HiGHS`) stalled `> 220` seconds on the `1,218 × 3,906` (`80%` dense) zero-incidence matrix.
- Encoding each of the `3,906` points of $\mathrm{PG}(5, 5)$ as a `20 × uint64_t` zero-incidence bitmask on the `1,218` weight-30 messages $S_{30}$ (`projective spectrum {30: 1218, 35: 2562, 40: 126}`):
  - The verified order-`21` cyclic-shift automorphism $	au$ satisfies $	au(S_{30}) = S_{30}$ and partitions all `3,906` points into **`186` exact orbits** ($186 	imes 21 = 3,906$).
  - For any 3-multiset $\{a, b, c\} \subseteq \mathrm{PG}(5, 5)$, there exists $t \in \{0 \dots 20\}$ such that $	au^t(a) = c_1$ lies in our `186` orbit representatives, mapping $\{a, b, c\}$ to $\{c_1, 	au^t(b), 	au^t(c)\}$ with identical uncovered count $|S_{30} \cap \mathrm{Null}(\cdot)|$.
  - **`tools/prove_42_to_45_exhaustive.cpp`** enumerates all `186` representatives $c_1$ paired with all $inom{3906 + 2 - 1}{2} = inom{3907}{2} = \mathbf{7,630,371}$ unordered pairs $0 \le c_2 \le c_3 < 3906$ — evaluating exactly **$186 	imes 7,630,371 = \mathbf{1,419,249,006}$ tuples** (covering 100% of all `9,939,829,956` 3-column multisets, with overlaps only when multiple elements fall in different $	au$-images of the rep set).

---

## 2. Exact Result (`1.01 Seconds` on 28 Cores) & Prior-Art Context
- **Global Minimum Uncovered Weight-30 Codewords = `7`** (computed exhaustively by `tools/prove_42_to_45_exhaustive.cpp`, with the minimizing triple `(1, 0, 281)` independently verified in exact `GF(5)` arithmetic; a second independent implementation is noted as required before external theorem claims).
- **Geometric Statement in $\mathrm{PG}(5, 5)$:** Every 2-plane $\Pi \cong \mathrm{PG}(2, 5)$ (`31` points) in $\mathrm{PG}(5, 5)$ intersects $S_{30}$ in **at least `7` points**, proving `DG1 [42, 6, 30]_5` cannot be 3-step extended to `[45, 6, 31]_5` (and confirming our earlier stochastic outlier search had already hit the exact global floor `7`).
- **Prior-Art & Scope Note:** Extendability of $q$-divisible Griesmer codes via projective minihypers has a rich literature (**Hill & Lizak 1995; Ward 1998; Maruta 2001/2008; Landjev & Rousseva**). Here $d = 30 \equiv 0 \pmod 5$ ($\gcd(d, q) = 5 
e 1$), so Hill–Lizak 1-step extendability does not apply; whether the $\ge 7$ plane-intersection bound on `DG1` already follows analytically from published minihyper characterizations was not exhaustively checked and is noted as a possible computational verification of known minihyper structure. Crucially, this result rules out extensions of `DG1 [42, 6, 30]_5` only — it does **not** rule out an unrelated `[45, 6, 31]_5` code, so the published `codetables.de` gap (`30..32`) remains open.
