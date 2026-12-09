// Outlier-Targeted Binary Linear Code Repair (Zero Blind Fresh-Restart Waste)
// Born from inspecting open_problem_attempts: 66 consecutive [FRESH_RESTART] runs threw away
// [35,10]_2 at d=9 (with only 2 outlier words!) and [32,14]_2 at d=7.
// By mutating specifically (row IN outlier_support, col IN outlier_zeros) + 2-bit pair escapes
// when single-bit flips stall, we repair the exact defect instead of discarding the working whole.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>

struct SplitMix64 {
    uint64_t s;
    explicit SplitMix64(uint64_t x) : s(x) {}
    uint64_t next() {
        uint64_t z = (s += 0x9e3779b97f4a7c15ULL);
        z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
        z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
        return z ^ (z >> 31);
    }
};

static void run_code(int n, int k, int world_best_d, int restarts, int steps_per_walk) {
    int best_global_d = 0, best_global_stuck = 999999;
    std::vector<uint64_t> best_rows;
    uint64_t full_mask = (1ULL << n) - 1ULL;
    int p_cols = n - k;
    int Nwords = 1 << k;
    std::vector<uint64_t> cw(Nwords, 0);

    for (int tr = 0; tr < restarts && best_global_d < world_best_d; ++tr) {
        SplitMix64 rng(9973ULL * (tr + 1) + n * 131ULL + k);
        std::vector<uint64_t> rows(k);
        for (int i = 0; i < k; ++i)
            rows[i] = (1ULL << i) | ((rng.next() & ((1ULL << p_cols) - 1ULL)) << k);

        auto eval = [&](const std::vector<uint64_t>& R, int& min_d, int& stuck_cnt, int& rep_mask, uint64_t& rep_word) {
            min_d = 999; stuck_cnt = 0; rep_mask = 1; rep_word = 0;
            cw[0] = 0;
            for (int m = 1; m < Nwords; ++m) {
                int lsb = __builtin_ctz(m);
                uint64_t w = cw[m ^ (1 << lsb)] ^ R[lsb];
                cw[m] = w;
                int wt = __builtin_popcountll(w);
                if (wt < min_d) {
                    min_d = wt; stuck_cnt = 1; rep_mask = m; rep_word = w;
                } else if (wt == min_d) {
                    stuck_cnt++;
                    if ((rng.next() % stuck_cnt) == 0) { rep_mask = m; rep_word = w; }
                }
            }
        };

        int cur_d, cur_stuck, out_mask;
        uint64_t out_word;
        eval(rows, cur_d, cur_stuck, out_mask, out_word);
        int stall = 0;

        for (int st = 0; st < steps_per_walk && cur_d < world_best_d; ++st) {
            int active_rows[32], nr = 0;
            for (int i = 0; i < k; ++i) if ((out_mask >> i) & 1) active_rows[nr++] = i;
            int zero_cols[64], nc = 0;
            uint64_t zbits = (~out_word) & full_mask;
            for (int c = k; c < n; ++c) if ((zbits >> c) & 1ULL) zero_cols[nc++] = c;

            int r1 = (nr > 0 && (rng.next() & 7ULL) != 0) ? active_rows[rng.next() % nr] : (int)(rng.next() % k);
            int c1 = (nc > 0 && (rng.next() & 7ULL) != 0) ? zero_cols[rng.next() % nc]   : (int)(k + (rng.next() % p_cols));
            bool two_bit = (stall > 60 && nc >= 2);
            int r2 = r1, c2 = (nc > 0) ? zero_cols[rng.next() % nc] : c1;
            if (two_bit && nr >= 2 && (rng.next() & 1ULL)) r2 = active_rows[rng.next() % nr];

            rows[r1] ^= (1ULL << c1);
            if (two_bit && (r1 != r2 || c1 != c2)) rows[r2] ^= (1ULL << c2);

            int nd, nstuck, nmask;
            uint64_t nword;
            eval(rows, nd, nstuck, nmask, nword);

            if (nd > cur_d || (nd == cur_d && nstuck < cur_stuck)) {
                cur_d = nd; cur_stuck = nstuck; out_mask = nmask; out_word = nword; stall = 0;
                if (cur_d > best_global_d || (cur_d == best_global_d && cur_stuck < best_global_stuck)) {
                    best_global_d = cur_d; best_global_stuck = cur_stuck; best_rows = rows;
                }
            } else if (nd == cur_d && (nstuck == cur_stuck || (rng.next() % 32 == 0))) {
                cur_d = nd; cur_stuck = nstuck; out_mask = nmask; out_word = nword; stall++;
            } else {
                if (two_bit && (r1 != r2 || c1 != c2)) rows[r2] ^= (1ULL << c2);
                rows[r1] ^= (1ULL << c1);
                stall++;
            }
        }
    }
    for (int i=0;i<k;++i) std::printf("ROW_%d_%d:%llu\n", n, k, (unsigned long long)best_rows[i]);
    std::printf("[EXACT OUTLIER-REPAIR C++] [%d, %d]_2 -> ACHIEVED d_min = %d (codetables best = %d, remaining min-wt words = %d)!\n",
                n, k, best_global_d, world_best_d, best_global_stuck);
}

int main() {
    run_code(35, 10, 13, 32, 35000);
    run_code(32, 14,  9, 24, 15000);
    run_code(36, 11, 12, 24, 20000);
    return 0;
}

// DUMP_JSON
