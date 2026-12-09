theorem erdos_mod12_covering (n : Int) : n % 2 = 0 ∨ n % 3 = 0 ∨ n % 4 = 1 ∨ n % 6 = 5 ∨ n % 12 = 7 ∨ n % 12 = 11 := by
  omega