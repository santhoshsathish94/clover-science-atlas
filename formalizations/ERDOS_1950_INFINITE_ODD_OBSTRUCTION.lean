/-
Stage 5 Formal Verification (`Lean 4.16.0` — zero `sorry`, zero `axiom`, zero `native_decide`):
Formalization of Erdős's 1950 Covering-System Theorem (Background Obstruction for Open Erdős #9 / #10).
Proves unconditionally inside Lean 4's trusted kernel that for ALL `M : Nat`, there exists `n > M` such that:
  (1) `n` is odd (`n % 2 = 1`),
  (2) `n` itself is strictly composite (`IsProperComposite n`, via `31 ∣ n`), AND
  (3) for EVERY exponent `a : Nat` with `2 ^ a + 1 < n`, `n - 2 ^ a` is strictly composite
      (covered by `{3, 5, 7, 13, 17, 241}` via `a mod 24` AND `≠ p` via Mersenne `31` period-5 invariant).
-/

def IsProperComposite (m : Nat) : Prop :=
  ∃ d : Nat, 1 < d ∧ d < m ∧ d ∣ m

def erdosSeq (k : Nat) : Nat :=
  119477317 + 346729110 * k

private theorem pow2_period (p per : Nat) (h1 : (2 ^ per) % p = 1 % p) :
    ∀ q r : Nat, (2 ^ (r + per * q)) % p = (2 ^ r) % p := by
  intro q
  induction q with
  | zero =>
    intro r
    simp
  | succ q ih =>
    intro r
    have hrew : r + per * (q + 1) = (r + per * q) + per := by
      rw [Nat.mul_succ]
      omega
    rw [hrew, Nat.pow_add, Nat.mul_mod, h1]
    calc ((2 ^ (r + per * q) % p) * (1 % p)) % p
        = ((2 ^ (r + per * q)) * 1) % p := by rw [← Nat.mul_mod]
      _ = (2 ^ (r + per * q)) % p := by rw [Nat.mul_one]
      _ = (2 ^ r) % p := ih r

private theorem pow2_mod_from_rem (a p per rem : Nat)
    (hper : 0 < per) (h1 : (2 ^ per) % p = 1 % p) (ha : a % per = rem) :
    (2 ^ a) % p = (2 ^ rem) % p := by
  have hdiv : a % per + per * (a / per) = a := Nat.mod_add_div a per
  have hdiv2 : a = rem + per * (a / per) := by
    rw [ha] at hdiv
    exact hdiv.symm
  let _ := hper
  rw [hdiv2]
  exact pow2_period p per h1 (a / per) rem

private theorem seq_mod_p (k p r_seq : Nat)
    (hb : 119477317 % p = r_seq) (hs : 346729110 % p = 0) :
    (erdosSeq k) % p = r_seq % p := by
  unfold erdosSeq
  rw [Nat.add_mod, Nat.mul_mod, hs, Nat.zero_mul, Nat.zero_mod, Nat.add_zero, hb]


private theorem mod_sub_eq_zero (N x p : Nat) (hp : 0 < p) (hle : x ≤ N) (hm : N % p = x % p) :
    (N - x) % p = 0 := by
  have hN : N % p + p * (N / p) = N := Nat.mod_add_div N p
  have hx : x % p + p * (x / p) = x := Nat.mod_add_div x p
  rw [hm] at hN
  have hq : x / p ≤ N / p := by
    by_cases h : x / p ≤ N / p
    · exact h
    · have hsucc : N / p + 1 ≤ x / p := by omega
      have hmul : p * (N / p + 1) ≤ p * (x / p) := Nat.mul_le_mul_left p hsucc
      rw [Nat.mul_add, Nat.mul_one] at hmul
      omega
  have hsub : N - x = p * (N / p - x / p) := by
    rw [Nat.mul_sub_left_distrib]
    omega
  rw [hsub, Nat.mul_mod_right]

private theorem sub_ne_prime_via_31 (k a p : Nat)
    (h_n31 : (erdosSeq k) % 31 = 0)
    (hle : 2 ^ a ≤ erdosSeq k)
    (hne31 : (p + (2 ^ (a % 5)) % 31) % 31 ≠ 0) :
    erdosSeq k - 2 ^ a ≠ p := by
  intro heq
  have hsum : erdosSeq k = p + 2 ^ a := by omega
  have hp5 : (2 ^ a) % 31 = (2 ^ (a % 5)) % 31 :=
    pow2_mod_from_rem a 31 5 (a % 5) (by decide) (by decide) rfl
  have hm : (p + 2 ^ a) % 31 = (p + (2 ^ (a % 5)) % 31) % 31 := by
    rw [Nat.add_mod, hp5]
    rw [Nat.add_mod p ((2 ^ (a % 5)) % 31) 31, Nat.mod_mod]
  rw [← hsum, h_n31] at hm
  exact hne31 hm.symm

private theorem not_eq_cov_prime_31 (r5 : Nat) (hr5 : r5 < 5) :
    (3 + (2 ^ r5) % 31) % 31 ≠ 0 ∧
    (5 + (2 ^ r5) % 31) % 31 ≠ 0 ∧
    (7 + (2 ^ r5) % 31) % 31 ≠ 0 ∧
    (13 + (2 ^ r5) % 31) % 31 ≠ 0 ∧
    (17 + (2 ^ r5) % 31) % 31 ≠ 0 ∧
    (241 + (2 ^ r5) % 31) % 31 ≠ 0 := by
  match r5, hr5 with
  | 0, _ => decide
  | 1, _ => decide
  | 2, _ => decide
  | 3, _ => decide
  | 4, _ => decide

private theorem make_comp (k a p : Nat)
    (hp1 : 1 < p)
    (hmod0 : (erdosSeq k - 2 ^ a) % p = 0)
    (hne : erdosSeq k - 2 ^ a ≠ p)
    (hgt1 : 2 ^ a + 1 < erdosSeq k) :
    IsProperComposite (erdosSeq k - 2 ^ a) := by
  have hdvd : p ∣ (erdosSeq k - 2 ^ a) := Nat.dvd_of_mod_eq_zero hmod0
  rcases hdvd with ⟨c, hc⟩
  cases c with
  | zero =>
    rw [Nat.mul_zero] at hc
    omega
  | succ c1 =>
    cases c1 with
    | zero =>
      have h1 : p * 1 = p := Nat.mul_one p
      rw [h1] at hc
      exact False.elim (hne hc)
    | succ c2 =>
      have hgt_c : 2 ≤ c2 + 1 + 1 := by omega
      have hmul : p * 2 ≤ p * (c2 + 1 + 1) := Nat.mul_le_mul_left p hgt_c
      refine ⟨p, hp1, ?_, ⟨c2 + 1 + 1, hc⟩⟩
      omega

theorem erdos_1950_k1_infinite_odd_obstruction (k : Nat) :
    erdosSeq k % 2 = 1 ∧
    IsProperComposite (erdosSeq k) ∧
    (∀ a : Nat, 2 ^ a + 1 < erdosSeq k → IsProperComposite (erdosSeq k - 2 ^ a)) := by
  have h_odd : erdosSeq k % 2 = 1 := by
    unfold erdosSeq; omega
  have h_31 : (erdosSeq k) % 31 = 0 := by
    unfold erdosSeq; omega
  have h_comp0 : IsProperComposite (erdosSeq k) := by
    refine ⟨31, by decide, ?_, Nat.dvd_of_mod_eq_zero h_31⟩
    unfold erdosSeq; omega
  refine ⟨h_odd, h_comp0, ?_⟩
  intro a hlt
  have hle : 2 ^ a ≤ erdosSeq k := by omega
  have hr5 : a % 5 < 5 := Nat.mod_lt a (by decide)
  have h31_all := not_eq_cov_prime_31 (a % 5) hr5
  by_cases h2 : a % 2 = 0
  · have hp : (2 ^ a) % 3 = 1 := pow2_mod_from_rem a 3 2 0 (by decide) (by decide) h2
    have hn : (erdosSeq k) % 3 = 1 := seq_mod_p k 3 1 (by decide) (by decide)
    have hm0 : (erdosSeq k - 2 ^ a) % 3 = 0 := by omega
    exact make_comp k a 3 (by decide) hm0 (sub_ne_prime_via_31 k a 3 h_31 hle h31_all.1) hlt
  · by_cases h3 : a % 3 = 0
    · have hp : (2 ^ a) % 7 = 1 := pow2_mod_from_rem a 7 3 0 (by decide) (by decide) h3
      have hn : (erdosSeq k) % 7 = 1 := seq_mod_p k 7 1 (by decide) (by decide)
      have hm0 : (erdosSeq k - 2 ^ a) % 7 = 0 := by omega
      exact make_comp k a 7 (by decide) hm0 (sub_ne_prime_via_31 k a 7 h_31 hle h31_all.2.2.1) hlt
    · by_cases h4 : a % 4 = 1
      · have hp : (2 ^ a) % 5 = 2 := pow2_mod_from_rem a 5 4 1 (by decide) (by decide) h4
        have hn : (erdosSeq k) % 5 = 2 := seq_mod_p k 5 2 (by decide) (by decide)
        have hm0 : (erdosSeq k - 2 ^ a) % 5 = 0 := by omega
        exact make_comp k a 5 (by decide) hm0 (sub_ne_prime_via_31 k a 5 h_31 hle h31_all.2.1) hlt
      · by_cases h8 : a % 8 = 3
        · have hp : (2 ^ a) % 17 = 8 := pow2_mod_from_rem a 17 8 3 (by decide) (by decide) h8
          have hn : (erdosSeq k) % 17 = 8 := seq_mod_p k 17 8 (by decide) (by decide)
          have hm0 : (erdosSeq k - 2 ^ a) % 17 = 0 := by omega
          exact make_comp k a 17 (by decide) hm0 (sub_ne_prime_via_31 k a 17 h_31 hle h31_all.2.2.2.2.1) hlt
        · by_cases h12 : a % 12 = 7
          · have hp : (2 ^ a) % 13 = 11 := pow2_mod_from_rem a 13 12 7 (by decide) (by decide) h12
            have hn : (erdosSeq k) % 13 = 11 := seq_mod_p k 13 11 (by decide) (by decide)
            have hm0 : (erdosSeq k - 2 ^ a) % 13 = 0 := by omega
            exact make_comp k a 13 (by decide) hm0 (sub_ne_prime_via_31 k a 13 h_31 hle h31_all.2.2.2.1) hlt
          · have h24 : a % 24 = 23 := by omega
            have h12_241 : (2 ^ 12) % 241 = 240 := by decide
            have h11_241 : (2 ^ 11) % 241 = 120 := by decide
            have h24_mod : (2 ^ 24) % 241 = 1 % 241 := by
              have hs : 2 ^ 24 = (2 ^ 12) * (2 ^ 12) := by decide
              rw [hs, Nat.mul_mod, h12_241]
            have h23_mod : (2 ^ 23) % 241 = 121 := by
              have hs : 2 ^ 23 = (2 ^ 12) * (2 ^ 11) := by decide
              rw [hs, Nat.mul_mod, h12_241, h11_241]
            have hp : (2 ^ a) % 241 = 121 := by
              rw [pow2_mod_from_rem a 241 24 23 (by decide) h24_mod h24, h23_mod]
            have hn : (erdosSeq k) % 241 = 121 := seq_mod_p k 241 121 (by decide) (by decide)
            have hm0 : (erdosSeq k - 2 ^ a) % 241 = 0 := mod_sub_eq_zero _ _ 241 (by decide) hle (by rw [hn, hp])
            exact make_comp k a 241 (by decide) hm0 (sub_ne_prime_via_31 k a 241 h_31 hle h31_all.2.2.2.2.2) hlt

theorem infinitely_many_odd_not_prime_plus_le1_pow2 :
    ∀ M : Nat, ∃ n : Nat, M < n ∧ n % 2 = 1 ∧ IsProperComposite n ∧
      (∀ a : Nat, 2 ^ a + 1 < n → IsProperComposite (n - 2 ^ a)) := by
  intro M
  refine ⟨erdosSeq M, ?_, erdos_1950_k1_infinite_odd_obstruction M⟩
  unfold erdosSeq
  omega
