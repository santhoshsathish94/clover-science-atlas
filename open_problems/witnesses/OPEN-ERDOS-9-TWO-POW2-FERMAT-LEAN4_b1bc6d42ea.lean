theorem crocker_double_pow2_mod_241 (a b : Nat) (ha : a % 24 = 11) (hb : b % 24 = 23) : (((2 : Int) ^ a + (2 : Int) ^ b) % 241) = (((2 : Int) ^ 11 + (2 : Int) ^ 23) % 241) := by
  have hstep : ∀ k : Nat, ((2 : Int) ^ (k + 24)) % 241 = ((2 : Int) ^ k) % 241 := by
    intro k
    induction k with
    | zero => decide
    | succ k ih =>
      have e1 : (2 : Int) ^ (k + 1 + 24) = (2 : Int) ^ (k + 24) * 2 := by
        rw [show k + 1 + 24 = k + 24 + 1 from by omega, Int.pow_succ]
      have e2 : (2 : Int) ^ (k + 1) = (2 : Int) ^ k * 2 := by
        rw [show k + 1 = k + 1 from rfl, Int.pow_succ]
      have h24 : ((2 : Int) ^ 24) % 241 = 1 := by decide
      calc ((2 : Int) ^ (k + 1 + 24)) % 241
          = (((2 : Int) ^ (k + 24)) % 241 * (2 % 241)) % 241 := by rw [e1, Int.mul_emod]
        _ = (((2 : Int) ^ k) % 241 * (2 % 241)) % 241 := by rw [ih]
        _ = ((2 : Int) ^ (k + 1)) % 241 := by rw [← Int.mul_emod, e2]
  have hiter : ∀ n : Nat, ∀ k : Nat, ((2 : Int) ^ (k + 24 * n)) % 241 = ((2 : Int) ^ k) % 241 := by
    intro n
    induction n with
    | zero => intro k; simp
    | succ n ih =>
      intro k
      have e1 : k + 24 * (n + 1) = (k + 24 * n) + 24 := by
        rw [Nat.mul_succ]; omega
      rw [e1, hstep, ih]
  have ha2 : ((2 : Int) ^ a) % 241 = ((2 : Int) ^ 11) % 241 := by
    have ha1 : a = 11 + 24 * (a / 24) := by omega
    rw [ha1, hiter]
  have hb2 : ((2 : Int) ^ b) % 241 = ((2 : Int) ^ 23) % 241 := by
    have hb1 : b = 23 + 24 * (b / 24) := by omega
    rw [hb1, hiter]
  have hsum : ((2 : Int) ^ a + (2 : Int) ^ b) % 241 = (((2 : Int) ^ a) % 241 + ((2 : Int) ^ b) % 241) % 241 := by
    rw [Int.add_emod]
  have htarget : ((2 : Int) ^ 11 + (2 : Int) ^ 23) % 241 = (((2 : Int) ^ 11) % 241 + ((2 : Int) ^ 23) % 241) % 241 := by
    rw [Int.add_emod]
  rw [hsum, ha2, hb2, htarget]