// Clover Persistent 32-Core Bit-Parallel Flip-Graph Engine v2 (`fmm_flip_engine.cpp`)
// Upgrades driven by Golden-Rule empirical observation across 9.0 Billion flips:
//   1. Saves up to 16 distinct lowest-popcount schemes on the `best_rank` F_2 plateau (`candidates`),
//      solving the single-point 2-adic Hensel obstruction seen on <3x3x3:23> and <3x4x5:47>!
//   2. Incremental O(R) flip-edge maintenance + O(R log R) sort-grouped GF(2) subspace reduction,
//      eliminating the quadratic slowdown observed at R = 48..140!
//   3. Multi-plus escape bursts when a warm-started plateau stalls.

#include <algorithm>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <mutex>
#include <random>
#include <string>
#include <thread>
#include <vector>

struct Term {
    uint64_t u;
    uint64_t v;
    uint64_t w;
};

struct Policy {
    uint64_t max_steps_per_walk = 3500000ULL;
    uint64_t plus_interval      = 25000ULL;
    int      max_plus_above_cur = 2;
    double   sparsity_bias      = 0.0;
    int      num_threads        = 28;
    double   time_budget_sec    = 12.0;
    int      target_rank        = 1;
};

static inline int popcnt64(uint64_t x) {
    return __builtin_popcountll(x);
}

static inline int scheme_popcount(const std::vector<Term>& S) {
    int tot = 0;
    for (const auto& t : S) {
        tot += popcnt64(t.u) + popcnt64(t.v) + popcnt64(t.w);
    }
    return tot;
}

static inline uint64_t scheme_signature(const std::vector<Term>& S) {
    uint64_t h_xor = 0, h_sum = 0;
    for (const auto& t : S) {
        uint64_t x = t.u * 0x9E3779B97F4A7C15ULL ^ t.v * 0xBF58476D1CE4E5B9ULL ^ t.w * 0x94D049BB133111EBULL;
        x ^= (x >> 30); x *= 0xBF58476D1CE4E5B9ULL;
        x ^= (x >> 27); x *= 0x94D049BB133111EBULL;
        x ^= (x >> 31);
        h_xor ^= x;
        h_sum += x;
    }
    return h_xor ^ (h_sum * 0x9E3779B97F4A7C15ULL);
}

std::vector<Term> standard_scheme(int n, int m, int p) {
    std::vector<Term> S;
    S.reserve(n * m * p);
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < m; ++j) {
            for (int l = 0; l < p; ++l) {
                S.push_back({1ULL << (i * m + j), 1ULL << (j * p + l), 1ULL << (i * p + l)});
            }
        }
    }
    return S;
}

bool verify_f2_brent(const std::vector<Term>& S, int n, int m, int p) {
    for (int ic = 0; ic < n; ++ic) {
        for (int lc = 0; lc < p; ++lc) {
            int w_bit = ic * p + lc;
            for (int ia = 0; ia < n; ++ia) {
                for (int ja = 0; ja < m; ++ja) {
                    int u_bit = ia * m + ja;
                    for (int kb = 0; kb < m; ++kb) {
                        for (int lb = 0; lb < p; ++lb) {
                            int v_bit = kb * p + lb;
                            int expected = (ic == ia && lc == lb && ja == kb) ? 1 : 0;
                            int actual = 0;
                            for (const auto& t : S) {
                                if (((t.u >> u_bit) & 1ULL) && ((t.v >> v_bit) & 1ULL) && ((t.w >> w_bit) & 1ULL)) {
                                    actual ^= 1;
                                }
                            }
                            if (actual != expected) return false;
                        }
                    }
                }
            }
        }
    }
    return true;
}

void reduce_scheme(std::vector<Term>& S) {
    bool changed = true;
    while (changed) {
        changed = false;
        for (size_t i = 0; i < S.size(); ) {
            if (S[i].u == 0 || S[i].v == 0 || S[i].w == 0) {
                S[i] = S.back();
                S.pop_back();
                changed = true;
            } else {
                ++i;
            }
        }
        for (size_t i = 0; i < S.size() && !changed; ++i) {
            for (size_t j = i + 1; j < S.size(); ++j) {
                if (S[i].u == S[j].u && S[i].v == S[j].v) {
                    S[i].w ^= S[j].w;
                    S[j] = S.back();
                    S.pop_back();
                    changed = true;
                    break;
                }
                if (S[i].u == S[j].u && S[i].w == S[j].w) {
                    S[i].v ^= S[j].v;
                    S[j] = S.back();
                    S.pop_back();
                    changed = true;
                    break;
                }
                if (S[i].v == S[j].v && S[i].w == S[j].w) {
                    S[i].u ^= S[j].u;
                    S[j] = S.back();
                    S.pop_back();
                    changed = true;
                    break;
                }
            }
        }
    }
}

void gf2_subspace_reduce(std::vector<Term>& S) {
    reduce_scheme(S);
    std::vector<std::pair<uint64_t, int>> kv;
    for (int mode = 0; mode < 3; ++mode) {
        bool reduced_any = true;
        while (reduced_any) {
            reduced_any = false;
            int R = (int)S.size();
            if (R < 3) break;
            kv.resize(R);
            for (int j = 0; j < R; ++j) {
                uint64_t kj = (mode == 0) ? S[j].u : ((mode == 1) ? S[j].v : S[j].w);
                kv[j] = {kj, j};
            }
            std::sort(kv.begin(), kv.end());
            for (int a = 0; a < R && !reduced_any; ) {
                int b = a + 1;
                while (b < R && kv[b].first == kv[a].first) ++b;
                int cnt = b - a;
                if (cnt >= 3) {
                    uint64_t key = kv[a].first;
                    uint64_t M[64] = {0};
                    for (int q = a; q < b; ++q) {
                        int idx = kv[q].second;
                        uint64_t f1 = (mode == 0) ? S[idx].v : S[idx].u;
                        uint64_t f2 = (mode == 2) ? S[idx].v : S[idx].w;
                        uint64_t tmp = f1;
                        while (tmp) {
                            int bit = __builtin_ctzll(tmp);
                            tmp &= (tmp - 1);
                            M[bit] ^= f2;
                        }
                    }
                    std::vector<std::pair<uint64_t, uint64_t>> new_pairs;
                    uint64_t curM[64];
                    std::memcpy(curM, M, sizeof(M));
                    for (int col = 0; col < 64; ++col) {
                        int piv = -1;
                        for (int r = 0; r < 64; ++r) {
                            if ((curM[r] >> col) & 1ULL) { piv = r; break; }
                        }
                        if (piv < 0) continue;
                        uint64_t row_vec = curM[piv];
                        uint64_t col_mask = 0;
                        for (int r = 0; r < 64; ++r) {
                            if ((curM[r] >> col) & 1ULL) {
                                col_mask |= (1ULL << r);
                                curM[r] ^= row_vec;
                            }
                        }
                        new_pairs.push_back({col_mask, row_vec});
                    }
                    if ((int)new_pairs.size() < cnt) {
                        std::vector<bool> in_grp(R, false);
                        for (int q = a; q < b; ++q) in_grp[kv[q].second] = true;
                        std::vector<Term> nextS;
                        nextS.reserve(R - cnt + new_pairs.size());
                        for (int j = 0; j < R; ++j) if (!in_grp[j]) nextS.push_back(S[j]);
                        for (auto& pr : new_pairs) {
                            if (mode == 0) nextS.push_back({key, pr.first, pr.second});
                            else if (mode == 1) nextS.push_back({pr.first, key, pr.second});
                            else nextS.push_back({pr.first, pr.second, key});
                        }
                        S.swap(nextS);
                        reduce_scheme(S);
                        reduced_any = true;
                    }
                }
                a = b;
            }
        }
    }
}

int apply_plus_transition(std::vector<Term>& S, std::mt19937_64& rng, int& out_i, int& out_j) {
    if (S.size() < 2) return -1;
    int R = (int)S.size();
    int best_i = -1, best_j = -1, best_perm = 0;
    // Try up to 12 random pairs to find a plus-split whose newly created XOR factor matches an existing 3rd term!
    for (int tr = 0; tr < 12; ++tr) {
        int i = (int)(rng() % R);
        int j = (int)(rng() % (R - 1));
        if (j >= i) ++j;
        uint64_t ux = S[i].u ^ S[j].u;
        uint64_t vx = S[i].v ^ S[j].v;
        uint64_t wx = S[i].w ^ S[j].w;
        if (!ux || !vx || !wx) continue;
        best_i = i; best_j = j; best_perm = (int)(rng() % 3);
        bool connects3 = false;
        for (int k = 0; k < R; ++k) {
            if (k == i || k == j) continue;
            if (S[k].u == ux || S[k].v == vx || S[k].w == wx) { connects3 = true; break; }
        }
        if (connects3) break;
    }
    if (best_i < 0) {
        best_i = (int)(rng() % R);
        best_j = (int)(rng() % (R - 1));
        if (best_j >= best_i) ++best_j;
        best_perm = (int)(rng() % 3);
    }
    Term t1 = S[best_i], t2 = S[best_j];
    Term n1, n2, n3;
    int shared_ax_12 = 2;
    if (best_perm == 0) {
        n1 = {t1.u ^ t2.u, t1.v, t1.w};
        n2 = {t2.u, t1.v ^ t2.v, t1.w};
        n3 = {t2.u, t2.v, t1.w ^ t2.w};
        shared_ax_12 = 2; // n1 and n2 share t1.w
    } else if (best_perm == 1) {
        n1 = {t1.u, t1.v ^ t2.v, t1.w};
        n2 = {t1.u, t2.v, t1.w ^ t2.w};
        n3 = {t1.u ^ t2.u, t2.v, t2.w};
        shared_ax_12 = 0; // n1 and n2 share t1.u
    } else {
        n1 = {t1.u, t1.v, t1.w ^ t2.w};
        n2 = {t1.u ^ t2.u, t1.v, t2.w};
        n3 = {t2.u, t1.v ^ t2.v, t2.w};
        shared_ax_12 = 1; // n1 and n2 share t1.v
    }
    S[best_i] = n1;
    S[best_j] = n2;
    S.push_back(n3);
    out_i = (best_i < best_j) ? best_i : best_j;
    out_j = (best_i < best_j) ? best_j : best_i;
    reduce_scheme(S);
    return shared_ax_12;
}

struct FlipEdge {
    int i;
    int j;
    int shared_axis;
};

static inline void rebuild_all_edges(const std::vector<Term>& S, std::vector<FlipEdge>& edges) {
    edges.clear();
    int R = (int)S.size();
    for (int i = 0; i < R; ++i) {
        const Term& ti = S[i];
        for (int j = i + 1; j < R; ++j) {
            if (ti.u == S[j].u) edges.push_back({i, j, 0});
            if (ti.v == S[j].v) edges.push_back({i, j, 1});
            if (ti.w == S[j].w) edges.push_back({i, j, 2});
        }
    }
}

static inline void update_edges_pair(const std::vector<Term>& S, int ci, int cj, std::vector<FlipEdge>& edges) {
    size_t write_idx = 0;
    for (size_t e = 0; e < edges.size(); ++e) {
        int a = edges[e].i, b = edges[e].j;
        if (a != ci && a != cj && b != ci && b != cj) {
            edges[write_idx++] = edges[e];
        }
    }
    edges.resize(write_idx);
    int R = (int)S.size();
    if (ci > cj) std::swap(ci, cj);
    const Term& t1 = S[ci];
    const Term& t2 = S[cj];
    for (int k = 0; k < R; ++k) {
        if (k == ci || k == cj) continue;
        int a1 = (k < ci) ? k : ci, b1 = (k < ci) ? ci : k;
        if (t1.u == S[k].u) edges.push_back({a1, b1, 0});
        if (t1.v == S[k].v) edges.push_back({a1, b1, 1});
        if (t1.w == S[k].w) edges.push_back({a1, b1, 2});

        int a2 = (k < cj) ? k : cj, b2 = (k < cj) ? cj : k;
        if (t2.u == S[k].u) edges.push_back({a2, b2, 0});
        if (t2.v == S[k].v) edges.push_back({a2, b2, 1});
        if (t2.w == S[k].w) edges.push_back({a2, b2, 2});
    }
    if (t1.u == t2.u) edges.push_back({ci, cj, 0});
    if (t1.v == t2.v) edges.push_back({ci, cj, 1});
    if (t1.w == t2.w) edges.push_back({ci, cj, 2});
}

struct CandidateEntry {
    int popcnt;
    uint64_t sig;
    std::vector<Term> terms;
};

int main(int argc, char** argv) {
    if (argc < 5) {
        std::cerr << "Usage: " << argv[0] << " <n> <m> <p> <out_json> [time_sec] [target_rank] [plus_interval] [max_plus] [sparsity_bias] [seed_txt]\n";
        return 1;
    }
    int n = std::atoi(argv[1]);
    int m = std::atoi(argv[2]);
    int p = std::atoi(argv[3]);
    std::string out_path = argv[4];

    Policy pol;
    if (const char* env_th = std::getenv("FMM_THREADS")) pol.num_threads = std::max(1, std::atoi(env_th));
    if (argc > 5) pol.time_budget_sec    = std::atof(argv[5]);
    if (argc > 6) pol.target_rank        = std::atoi(argv[6]);
    if (argc > 7) pol.plus_interval      = std::strtoull(argv[7], nullptr, 10);
    if (argc > 8) pol.max_plus_above_cur = std::atoi(argv[8]);
    if (argc > 9) pol.sparsity_bias      = std::atof(argv[9]);

    std::vector<Term> init_S = standard_scheme(n, m, p);
    if (argc > 10 && std::strlen(argv[10]) > 0) {
        std::ifstream fin(argv[10]);
        if (fin.is_open()) {
            std::vector<Term> loaded;
            uint64_t uu, vv, ww;
            while (fin >> uu >> vv >> ww) {
                if (uu && vv && ww) loaded.push_back({uu, vv, ww});
            }
            if (!loaded.empty() && verify_f2_brent(loaded, n, m, p)) {
                init_S = loaded;
            }
        }
    }

    std::mutex best_mtx;
    std::vector<Term> global_best = init_S;
    std::atomic<int> global_best_rank((int)init_S.size());
    std::atomic<bool> stop_flag(false);
    std::atomic<uint64_t> total_flips(0);
    std::atomic<uint64_t> total_reductions(0);
    std::atomic<uint64_t> total_plus(0);

    std::vector<CandidateEntry> cand_pool;
    cand_pool.push_back({scheme_popcount(init_S), scheme_signature(init_S), init_S});

    auto consider_candidate = [&](const std::vector<Term>& S) {
        int rk = (int)S.size();
        int cur_best = global_best_rank.load(std::memory_order_relaxed);
        if (rk > cur_best) return;
        uint64_t sig = scheme_signature(S);
        int pc = scheme_popcount(S);
        std::lock_guard<std::mutex> lk(best_mtx);
        if (rk < (int)global_best.size()) {
            if (!verify_f2_brent(S, n, m, p)) return;
            global_best = S;
            global_best_rank.store(rk);
            cand_pool.clear();
            cand_pool.push_back({pc, sig, S});
            if (rk < pol.target_rank) stop_flag.store(true);
            return;
        }
        if (rk == (int)global_best.size()) {
            for (const auto& c : cand_pool) {
                if (c.sig == sig) return;
            }
            if ((int)cand_pool.size() < 16 || pc < cand_pool.back().popcnt) {
                if (!verify_f2_brent(S, n, m, p)) return;
                if ((int)cand_pool.size() >= 16) cand_pool.pop_back();
                cand_pool.push_back({pc, sig, S});
                std::sort(cand_pool.begin(), cand_pool.end(), [](const CandidateEntry& a, const CandidateEntry& b) {
                    return a.popcnt < b.popcnt;
                });
                global_best = cand_pool[0].terms;
                if (rk <= pol.target_rank && (int)cand_pool.size() >= 12) {
                    stop_flag.store(true);
                }
            }
        }
    };

    auto t_start = std::chrono::steady_clock::now();

    auto worker = [&](int tid) {
        std::mt19937_64 rng(0x9E3779B97F4A7C15ULL ^ ((uint64_t)tid * 0xBF58476D1CE4E5B9ULL) ^
                            (uint64_t)std::chrono::high_resolution_clock::now().time_since_epoch().count());
        std::vector<FlipEdge> edges;
        edges.reserve(1024);

        while (!stop_flag.load(std::memory_order_relaxed)) {
            auto now = std::chrono::steady_clock::now();
            if (std::chrono::duration<double>(now - t_start).count() >= pol.time_budget_sec) break;

            std::vector<Term> S;
            {
                std::lock_guard<std::mutex> lk(best_mtx);
                if (tid % 3 == 0 && !cand_pool.empty()) {
                    S = cand_pool[rng() % cand_pool.size()].terms;
                } else if (tid % 3 == 1) {
                    S = global_best;
                } else {
                    S = (!cand_pool.empty() ? cand_pool[rng() % cand_pool.size()].terms : global_best);
                }
            }
            // Escape kick for one third of threads when warm-started so trapped basins tunnel out
            if (tid % 4 == 3 && S.size() >= 10) {
                int dummy_i = -1, dummy_j = -1;
                apply_plus_transition(S, rng, dummy_i, dummy_j);
                total_plus.fetch_add(1, std::memory_order_relaxed);
            }

            int walk_best_r = (int)S.size();
            uint64_t since_reduce = 0;
            uint64_t local_flips = 0;
            int plus_cooldown = 0;
            int prev_i = -1, prev_j = -1, prev_ax = -1;
            bool edges_dirty = true;

            for (uint64_t step = 0; step < pol.max_steps_per_walk; ++step) {
                if ((step & 4095ULL) == 0) {
                    if (stop_flag.load(std::memory_order_relaxed)) break;
                    auto t_now = std::chrono::steady_clock::now();
                    if (std::chrono::duration<double>(t_now - t_start).count() >= pol.time_budget_sec) break;
                }

                if (edges_dirty) {
                    rebuild_all_edges(S, edges);
                    edges_dirty = false;
                }

                if (edges.empty()) {
                    if ((int)S.size() < walk_best_r + pol.max_plus_above_cur + 2) {
                        int pi = -1, pj = -1;
                        int pax = apply_plus_transition(S, rng, pi, pj);
                        total_plus.fetch_add(1, std::memory_order_relaxed);
                        since_reduce = 0;
                        plus_cooldown = 4;
                        prev_i = pi; prev_j = pj; prev_ax = pax;
                        edges_dirty = true;
                        continue;
                    } else {
                        break; // Truly isolated even above cap -> restart walk
                    }
                }
                if (since_reduce >= pol.plus_interval) {
                    since_reduce = 0;
                    if ((int)S.size() < walk_best_r + pol.max_plus_above_cur) {
                        int pi = -1, pj = -1;
                        int pax = apply_plus_transition(S, rng, pi, pj);
                        total_plus.fetch_add(1, std::memory_order_relaxed);
                        plus_cooldown = 4;
                        prev_i = pi; prev_j = pj; prev_ax = pax;
                        edges_dirty = true;
                        continue;
                    }
                }

                FlipEdge chosen = edges[rng() % edges.size()];
                if (edges.size() > 1 && chosen.i == prev_i && chosen.j == prev_j && chosen.shared_axis == prev_ax) {
                    chosen = edges[rng() % edges.size()];
                }
                if (pol.sparsity_bias > 0.0 && edges.size() >= 4 && (rng() % 1000) < (uint64_t)(pol.sparsity_bias * 1000.0)) {
                    FlipEdge alt = edges[rng() % edges.size()];
                    auto est_delta = [&](const FlipEdge& e) -> int {
                        const Term& a = S[e.i];
                        const Term& b = S[e.j];
                        if (e.shared_axis == 0) return popcnt64(a.w ^ b.w) - popcnt64(a.w);
                        if (e.shared_axis == 1) return popcnt64(a.u ^ b.u) - popcnt64(a.u);
                        return popcnt64(a.v ^ b.v) - popcnt64(a.v);
                    };
                    if (est_delta(alt) < est_delta(chosen)) chosen = alt;
                }

                int ci = chosen.i, cj = chosen.j;
                int branch = (int)(rng() & 1ULL);
                if (chosen.shared_axis == 0) {
                    if (branch == 0) { S[ci].w ^= S[cj].w; S[cj].v ^= S[ci].v; }
                    else             { S[ci].v ^= S[cj].v; S[cj].w ^= S[ci].w; }
                } else if (chosen.shared_axis == 1) {
                    if (branch == 0) { S[ci].w ^= S[cj].w; S[cj].u ^= S[ci].u; }
                    else             { S[ci].u ^= S[cj].u; S[cj].w ^= S[ci].w; }
                } else {
                    if (branch == 0) { S[ci].v ^= S[cj].v; S[cj].u ^= S[ci].u; }
                    else             { S[ci].u ^= S[cj].u; S[cj].v ^= S[ci].v; }
                }
                prev_i = ci; prev_j = cj; prev_ax = chosen.shared_axis;
                ++local_flips;
                ++since_reduce;

                int old_R = (int)S.size();
                bool can_red = (S[ci].u == 0 || S[ci].v == 0 || S[ci].w == 0 ||
                                S[cj].u == 0 || S[cj].v == 0 || S[cj].w == 0);
                if (!can_red) {
                    for (int k = 0; k < old_R; ++k) {
                        if (k != ci && ((S[k].u == S[ci].u && S[k].v == S[ci].v) ||
                                        (S[k].u == S[ci].u && S[k].w == S[ci].w) ||
                                        (S[k].v == S[ci].v && S[k].w == S[ci].w))) { can_red = true; break; }
                        if (k != cj && ((S[k].u == S[cj].u && S[k].v == S[cj].v) ||
                                        (S[k].u == S[cj].u && S[k].w == S[cj].w) ||
                                        (S[k].v == S[cj].v && S[k].w == S[cj].w))) { can_red = true; break; }
                    }
                }
                if (plus_cooldown > 0) --plus_cooldown;
                if (can_red && plus_cooldown == 0) {
                    gf2_subspace_reduce(S);
                    edges_dirty = true;
                } else if (can_red && plus_cooldown > 0) {
                    // Only remove exact zero terms during cooldown so scheme stays valid without undoing the split!
                    for (size_t z = 0; z < S.size(); ) {
                        if (S[z].u == 0 || S[z].v == 0 || S[z].w == 0) { S[z] = S.back(); S.pop_back(); edges_dirty = true; }
                        else ++z;
                    }
                    if (!edges_dirty) update_edges_pair(S, ci, cj, edges);
                } else if ((step & 2047ULL) == 2047ULL && plus_cooldown == 0) {
                    int bef = (int)S.size();
                    gf2_subspace_reduce(S);
                    if ((int)S.size() != bef) edges_dirty = true;
                    else update_edges_pair(S, ci, cj, edges);
                } else {
                    update_edges_pair(S, ci, cj, edges);
                }

                int new_R = (int)S.size();
                if (new_R < old_R) {
                    total_reductions.fetch_add(old_R - new_R, std::memory_order_relaxed);
                    since_reduce = 0;
                    prev_i = -1;
                    if (new_R < walk_best_r) walk_best_r = new_R;
                    if (new_R <= global_best_rank.load(std::memory_order_relaxed)) {
                        consider_candidate(S);
                    }
                } else if ((step & 255ULL) == 0 && new_R == global_best_rank.load(std::memory_order_relaxed)) {
                    consider_candidate(S);
                }
            }
            total_flips.fetch_add(local_flips, std::memory_order_relaxed);
        }
    };

    std::vector<std::thread> pool;
    for (int t = 0; t < pol.num_threads; ++t) pool.emplace_back(worker, t);
    for (auto& th : pool) th.join();

    bool exact_ok = verify_f2_brent(global_best, n, m, p);
    auto t_end = std::chrono::steady_clock::now();
    double elapsed = std::chrono::duration<double>(t_end - t_start).count();

    std::ofstream fout(out_path);
    fout << "{\n";
    fout << "  \"format\": \"" << n << "x" << m << "x" << p << "\",\n";
    fout << "  \"rank_f2\": " << global_best.size() << ",\n";
    fout << "  \"verified_f2_brent\": " << (exact_ok ? "true" : "false") << ",\n";
    fout << "  \"elapsed_sec\": " << elapsed << ",\n";
    fout << "  \"total_flips\": " << total_flips.load() << ",\n";
    fout << "  \"flips_per_sec\": " << (elapsed > 0 ? (double)total_flips.load() / elapsed : 0.0) << ",\n";
    fout << "  \"total_reductions\": " << total_reductions.load() << ",\n";
    fout << "  \"total_plus_transitions\": " << total_plus.load() << ",\n";
    fout << "  \"candidate_pool_size\": " << cand_pool.size() << ",\n";
    fout << "  \"bitmasks\": [\n";
    for (size_t r = 0; r < global_best.size(); ++r) {
        fout << "    [" << global_best[r].u << ", " << global_best[r].v << ", " << global_best[r].w << "]"
             << (r + 1 < global_best.size() ? "," : "") << "\n";
    }
    fout << "  ],\n";
    fout << "  \"candidates\": [\n";
    for (size_t c = 0; c < cand_pool.size(); ++c) {
        fout << "    [\n";
        const auto& terms = cand_pool[c].terms;
        for (size_t r = 0; r < terms.size(); ++r) {
            fout << "      [" << terms[r].u << ", " << terms[r].v << ", " << terms[r].w << "]"
                 << (r + 1 < terms.size() ? "," : "") << "\n";
        }
        fout << "    ]" << (c + 1 < cand_pool.size() ? "," : "") << "\n";
    }
    fout << "  ]\n}\n";
    fout.close();

    std::cout << "[FMM-CPP-V2] " << n << "x" << m << "x" << p
              << " | rank_f2=" << global_best.size()
              << " | pool=" << cand_pool.size()
              << " | verified=" << (exact_ok ? "true" : "false")
              << " | flips=" << total_flips.load()
              << " (" << (uint64_t)(total_flips.load() / std::max(0.001, elapsed)) << " flips/s)"
              << " | time=" << elapsed << "s\n";
    return exact_ok ? 0 : 2;
}
