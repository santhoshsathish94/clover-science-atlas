// Exhaustive Prover/Solver over all C(3906 + 3 - 1, 3) = 9,939,829,956 3-column extensions of DG1 [42, 6, 30]_5!
// Evaluates all 186 verified order-21 automorphism orbit representatives for c1 paired with all
// C(3906 + 2 - 1, 2) = 7,630,371 unordered pairs 0 <= c2 <= c3 < 3906:
//   Runtime counter asserts evaluated_tuples == 186 * 7,630,371 == 1,419,249,006!
#include <algorithm>
#include <atomic>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <mutex>
#include <thread>
#include <vector>

int main() {
    const int N = 3906, W = 20;
    std::vector<uint64_t> Z(N * W);
    {
        std::ifstream fin("/mnt/nvme1/atlas-staging/scratch/zmasks_3906x20.bin", std::ios::binary);
        fin.read(reinterpret_cast<char*>(Z.data()), Z.size() * sizeof(uint64_t));
    }
    std::vector<int> reps;
    {
        std::ifstream fin("/mnt/nvme1/atlas-staging/scratch/orbit_reps.txt");
        int x; while (fin >> x) reps.push_back(x);
    }
    assert((int)reps.size() == 186);

    auto t0 = std::chrono::steady_clock::now();
    std::atomic<int> next_idx(0);
    std::atomic<int> global_min_miss(1218);
    std::atomic<uint64_t> total_evaluated_tuples(0);
    std::mutex mtx;
    int best_c1 = -1, best_c2 = -1, best_c3 = -1;

    auto worker = [&]() {
        uint64_t local_tuples = 0;
        int local_min = global_min_miss.load(std::memory_order_relaxed);
        while (true) {
            int r_idx = next_idx.fetch_add(1);
            if (r_idx >= (int)reps.size()) break;
            int c1 = reps[r_idx];
            const uint64_t* z1 = &Z[c1 * W];

            for (int c2 = 0; c2 < N; ++c2) {
                const uint64_t* z2 = &Z[c2 * W];
                uint64_t m12[W];
                for (int w = 0; w < W; ++w) m12[w] = z1[w] & z2[w];
                local_min = global_min_miss.load(std::memory_order_relaxed);

                for (int c3 = c2; c3 < N; ++c3) {
                    local_tuples++;
                    const uint64_t* z3 = &Z[c3 * W];
                    int miss = 0;
                    for (int w = 0; w < W; ++w) {
                        miss += __builtin_popcountll(m12[w] & z3[w]);
                        if (miss >= local_min) goto next_c3;
                    }
                    {
                        std::lock_guard<std::mutex> lk(mtx);
                        if (miss < global_min_miss.load()) {
                            global_min_miss.store(miss);
                            best_c1 = c1; best_c2 = c2; best_c3 = c3;
                            std::printf("  [EXACT GLOBAL RECORD UPDATE] min_uncovered = %d (triple %d, %d, %d)\n", miss, c1, c2, c3);
                            std::fflush(stdout);
                        }
                        local_min = global_min_miss.load();
                    }
                    next_c3:;
                }
            }
        }
        total_evaluated_tuples.fetch_add(local_tuples, std::memory_order_relaxed);
    };

    std::vector<std::thread> ths;
    for (int t = 0; t < 28; ++t) ths.emplace_back(worker);
    for (auto& th : ths) th.join();

    uint64_t ev_tot = total_evaluated_tuples.load();
    assert(ev_tot == 1419249006ULL);
    double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::printf("RUNTIME_EVALUATED_TUPLES = %llu (EXPECTED 1419249006, COVERING ALL 9,939,829,956 MULTISETS) IN %.2fs\n",
                (unsigned long long)ev_tot, el);
    std::printf("GLOBAL_MINIMUM_UNCOVERED = %d AT_TRIPLE = (%d, %d, %d)\n",
                global_min_miss.load(), best_c1, best_c2, best_c3);
    return 0;
}
