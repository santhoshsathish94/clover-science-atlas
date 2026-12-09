// Clover 2-Bit Register-Packed GF(3) Flip-Graph Engine (`gf3_2bit_flip_engine.cpp`)
// Born from questioning GF(2):
//   - Any algorithm using dyadic 1/2, 1/4, 1/8 (Hadamard waves, Pingala halving, <4x4x4:48>)
//     is 100% INVISIBLE in GF(2) because 2 == 0 (mod 2)!
//   - In GF(3) ({-1, 0, +1} mod 3), 2 == -1, 4 == +1, 8 == -1 — ALL dyadic rationals Z[1/2]
//     reduce cleanly with ZERO division by zero, AND 64-entry GF(3) vectors fit in two uint64_t
//     registers (P, M) with 7-instruction branchless SIMD-in-register arithmetic!
#include <algorithm>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <mutex>
#include <thread>
#include <vector>

struct F3Vec {
    uint64_t p = 0; // +1 mod 3
    uint64_t m = 0; // -1 mod 3  (invariant: (p & m) == 0)
    inline bool is_zero() const { return (p | m) == 0; }
    inline int popcnt() const { return __builtin_popcountll(p | m); }
    inline F3Vec neg() const { return {m, p}; }
};

// Exact branchless 64-lane GF(3) addition: a + b (mod 3) in 7 bitwise ops!
// Truth table per bit:
//   0 + 0 = 0
//   +1 + 0 = +1,  0 + +1 = +1
//   -1 + 0 = -1,  0 + -1 = -1
//   +1 + -1 = 0, -1 + +1 = 0
//   +1 + +1 = -1 (carry wraps into m!)
//   -1 + -1 = +1 (carry wraps into p!)
static inline F3Vec f3_add(const F3Vec& a, const F3Vec& b) {
    uint64_t both_p = a.p & b.p; // +1 + +1 -> -1
    uint64_t both_m = a.m & b.m; // -1 + -1 -> +1
    uint64_t cancel = (a.p & b.m) | (a.m & b.p) | both_p | both_m;
    uint64_t np = ((a.p | b.p) & ~cancel) | both_m;
    uint64_t nm = ((a.m | b.m) & ~cancel) | both_p;
    return {np, nm};
}

static inline F3Vec f3_sub(const F3Vec& a, const F3Vec& b) {
    return f3_add(a, b.neg());
}

static inline F3Vec f3_scale(const F3Vec& a, int s) {
    return (s > 0) ? a : a.neg();
}

static inline int eq_or_neg(const F3Vec& a, const F3Vec& b) {
    if (a.p == b.p && a.m == b.m) return 1;
    if (a.p == b.m && a.m == b.p) return -1;
    return 0;
}

struct Term3 { F3Vec u, v, w; uint32_t birth = 0; };

struct SplitMix64 {
    uint64_t s;
    explicit SplitMix64(uint64_t seed) : s(seed) {}
    inline uint64_t next() {
        uint64_t z = (s += 0x9e3779b97f4a7c15ULL);
        z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
        z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
        return z ^ (z >> 31);
    }
};

static bool verify_f3(const std::vector<Term3>& S, int n1, int n2, int n3) {
    int dU = n1 * n2, dV = n2 * n3, dW = n1 * n3;
    std::vector<int> T(dU * dV * dW, 0);
    for (int i = 0; i < n1; ++i)
        for (int k = 0; k < n2; ++k)
            for (int j = 0; j < n3; ++j)
                T[((i * n2 + k) * dV + (k * n3 + j)) * dW + (i * n3 + j)] = 1;

    for (const auto& tm : S) {
        uint64_t um = tm.u.p | tm.u.m;
        while (um) {
            int i = __builtin_ctzll(um); um &= um - 1;
            int su = ((tm.u.p >> i) & 1ULL) ? 1 : 2;
            uint64_t vm = tm.v.p | tm.v.m;
            while (vm) {
                int j = __builtin_ctzll(vm); vm &= vm - 1;
                int sv = (su * (((tm.v.p >> j) & 1ULL) ? 1 : 2)) % 3;
                int base = (i * dV + j) * dW;
                uint64_t wm = tm.w.p | tm.w.m;
                while (wm) {
                    int l = __builtin_ctzll(wm); wm &= wm - 1;
                    int sw = (((tm.w.p >> l) & 1ULL) ? 1 : 2);
                    T[base + l] = (T[base + l] - sv * sw) % 3;
                }
            }
        }
    }
    for (int x : T) if ((x % 3 + 3) % 3 != 0) return false;
    return true;
}

static void reduce_f3(std::vector<Term3>& S, uint32_t prot) {
    bool changed = true;
    while (changed) {
        changed = false;
        for (size_t i = 0; i < S.size(); ) {
            if (S[i].u.is_zero() || S[i].v.is_zero() || S[i].w.is_zero()) {
                S[i] = S.back(); S.pop_back(); changed = true;
            } else ++i;
        }
        for (size_t i = 0; i < S.size() && !changed; ++i) {
            for (size_t j = i + 1; j < S.size(); ++j) {
                if (prot != 0 && S[i].birth == prot && S[j].birth == prot) continue;
                int su = eq_or_neg(S[i].u, S[j].u);
                int sv = eq_or_neg(S[i].v, S[j].v);
                int sw = eq_or_neg(S[i].w, S[j].w);
                if (su && sv) {
                    S[i].w = f3_add(S[i].w, f3_scale(S[j].w, su * sv));
                    S[i].birth = 0; S[j] = S.back(); S.pop_back();
                    if (S[i].w.is_zero()) { S[i] = S.back(); S.pop_back(); }
                    changed = true; break;
                }
                if (su && sw) {
                    S[i].v = f3_add(S[i].v, f3_scale(S[j].v, su * sw));
                    S[i].birth = 0; S[j] = S.back(); S.pop_back();
                    if (S[i].v.is_zero()) { S[i] = S.back(); S.pop_back(); }
                    changed = true; break;
                }
                if (sv && sw) {
                    S[i].u = f3_add(S[i].u, f3_scale(S[j].u, sv * sw));
                    S[i].birth = 0; S[j] = S.back(); S.pop_back();
                    if (S[i].u.is_zero()) { S[i] = S.back(); S.pop_back(); }
                    changed = true; break;
                }
            }
        }
    }
}


// Canonicalize leg sign so first nonzero bit is +1 (enables O(R log R) grouping of +-u!)
static inline F3Vec f3_canon(const F3Vec& v, int& out_sgn) {
    uint64_t nz = v.p | v.m;
    if (!nz) { out_sgn = 1; return v; }
    int b = __builtin_ctzll(nz);
    if ((v.p >> b) & 1ULL) { out_sgn = 1; return v; }
    out_sgn = -1; return v.neg();
}

static void f3_subspace_reduce(std::vector<Term3>& S, int dimU, int dimV, int dimW) {
    reduce_f3(S, 0);
    int dims[3] = {dimU, dimV, dimW};
    for (int mode = 0; mode < 3; ++mode) {
        bool reduced_any = true;
        while (reduced_any) {
            reduced_any = false;
            int R = (int)S.size();
            if (R < 3) break;
            struct KeyIdx { uint64_t p, m; int idx, sgn; };
            std::vector<KeyIdx> kv(R);
            for (int j = 0; j < R; ++j) {
                const F3Vec& raw = (mode == 0) ? S[j].u : ((mode == 1) ? S[j].v : S[j].w);
                int sg = 1;
                F3Vec c = f3_canon(raw, sg);
                kv[j] = {c.p, c.m, j, sg};
            }
            std::sort(kv.begin(), kv.end(), [](const KeyIdx& a, const KeyIdx& b) {
                return (a.p != b.p) ? (a.p < b.p) : (a.m < b.m);
            });
            for (int a = 0; a < R && !reduced_any; ) {
                int b = a + 1;
                while (b < R && kv[b].p == kv[a].p && kv[b].m == kv[a].m) ++b;
                int cnt = b - a;
                if (cnt >= 3 && (kv[a].p | kv[a].m) != 0) {
                    F3Vec key{kv[a].p, kv[a].m};
                    int d1 = (mode == 0) ? dims[1] : dims[0];
                    int d2 = (mode == 2) ? dims[1] : dims[2];
                    // Accumulate exact d1 x d2 matrix M over GF(3) ({0, 1, 2})!
                    int M[64][64];
                    for (int r = 0; r < d1; ++r) std::memset(M[r], 0, d2 * sizeof(int));
                    for (int q = a; q < b; ++q) {
                        int idx = kv[q].idx;
                        int sg = kv[q].sgn;
                        const F3Vec& f1 = (mode == 0) ? S[idx].v : S[idx].u;
                        const F3Vec& f2 = (mode == 2) ? S[idx].v : S[idx].w;
                        uint64_t m1 = f1.p | f1.m;
                        while (m1) {
                            int r = __builtin_ctzll(m1); m1 &= m1 - 1;
                            int v1 = (((f1.p >> r) & 1ULL) ? 1 : -1) * sg;
                            uint64_t m2 = f2.p | f2.m;
                            while (m2) {
                                int c = __builtin_ctzll(m2); m2 &= m2 - 1;
                                int v2 = ((f2.p >> c) & 1ULL) ? 1 : -1;
                                M[r][c] = ((M[r][c] + v1 * v2) % 3 + 3) % 3;
                            }
                        }
                    }
                    // Exact rank decomposition of M over GF(3) via Gaussian elimination!
                    int cur[64][64];
                    for (int r = 0; r < d1; ++r) std::memcpy(cur[r], M[r], d2 * sizeof(int));
                    std::vector<std::pair<F3Vec, F3Vec>> new_pairs;
                    for (int col = 0; col < d2; ++col) {
                        int piv = -1;
                        for (int r = 0; r < d1; ++r) if (cur[r][col] != 0) { piv = r; break; }
                        if (piv < 0) continue;
                        int inv_piv = cur[piv][col]; // Since x in {1, 2}, x^{-1} mod 3 == x itself (1*1=1, 2*2=4=1 mod 3)!!
                        int row_vec[64];
                        for (int c = 0; c < d2; ++c) row_vec[c] = (cur[piv][c] * inv_piv) % 3;
                        F3Vec col_f3{0, 0}, row_f3{0, 0};
                        for (int c = 0; c < d2; ++c) {
                            if (row_vec[c] == 1) row_f3.p |= (1ULL << c);
                            else if (row_vec[c] == 2) row_f3.m |= (1ULL << c);
                        }
                        for (int r = 0; r < d1; ++r) {
                            int factor = cur[r][col];
                            if (factor != 0) {
                                if (factor == 1) col_f3.p |= (1ULL << r);
                                else col_f3.m |= (1ULL << r);
                                for (int c = 0; c < d2; ++c)
                                    cur[r][c] = ((cur[r][c] - factor * row_vec[c]) % 3 + 3) % 3;
                            }
                        }
                        new_pairs.push_back({col_f3, row_f3});
                    }
                    if ((int)new_pairs.size() < cnt) {
                        std::vector<bool> in_grp(R, false);
                        for (int q = a; q < b; ++q) in_grp[kv[q].idx] = true;
                        std::vector<Term3> nextS;
                        nextS.reserve(R - cnt + new_pairs.size());
                        for (int j = 0; j < R; ++j) if (!in_grp[j]) nextS.push_back(S[j]);
                        for (auto& pr : new_pairs) {
                            if (mode == 0) nextS.push_back({key, pr.first, pr.second, 0});
                            else if (mode == 1) nextS.push_back({pr.first, key, pr.second, 0});
                            else nextS.push_back({pr.first, pr.second, key, 0});
                        }
                        S.swap(nextS);
                        reduce_f3(S, 0);
                        reduced_any = true;
                    }
                }
                a = b;
            }
        }
    }
}

static std::vector<Term3> build_seed_f3(int n1, int n2, int n3) {
    if (n1 == 4 && n2 == 4 && n3 == 4) {
        struct S2 { int u[4], v[4], w[4]; };
        const S2 strassen[7] = {
            {{ 1, 0, 0, 1}, { 1, 0, 0, 1}, { 1, 0, 0, 1}},
            {{ 0, 0, 1, 1}, { 1, 0, 0, 0}, { 0, 0, 1,-1}},
            {{ 1, 0, 0, 0}, { 0, 1, 0,-1}, { 0, 1, 0, 1}},
            {{ 0, 0, 0, 1}, {-1, 0, 1, 0}, { 1, 0, 1, 0}},
            {{ 1, 1, 0, 0}, { 0, 0, 0, 1}, {-1, 1, 0, 0}},
            {{-1, 0, 1, 0}, { 1, 1, 0, 0}, { 0, 0, 0, 1}},
            {{ 0, 1, 0,-1}, { 0, 0, 1, 1}, { 1, 0, 0, 0}}
        };
        std::vector<Term3> out;
        for (int a = 0; a < 7; ++a)
            for (int b = 0; b < 7; ++b) {
                Term3 t;
                for (int i1 = 0; i1 < 2; ++i1) for (int j1 = 0; j1 < 2; ++j1) {
                    int s1u = strassen[a].u[i1*2+j1], s1v = strassen[a].v[i1*2+j1], s1w = strassen[a].w[i1*2+j1];
                    for (int i2 = 0; i2 < 2; ++i2) for (int j2 = 0; j2 < 2; ++j2) {
                        int idx = (i1*2 + i2)*4 + (j1*2 + j2);
                        int cu = s1u * strassen[b].u[i2*2+j2];
                        int cv = s1v * strassen[b].v[i2*2+j2];
                        int cw = s1w * strassen[b].w[i2*2+j2];
                        if (cu > 0) t.u.p |= (1ULL << idx); else if (cu < 0) t.u.m |= (1ULL << idx);
                        if (cv > 0) t.v.p |= (1ULL << idx); else if (cv < 0) t.v.m |= (1ULL << idx);
                        if (cw > 0) t.w.p |= (1ULL << idx); else if (cw < 0) t.w.m |= (1ULL << idx);
                    }
                }
                out.push_back(t);
            }
        if (verify_f3(out, 4, 4, 4)) return out;
    }
    std::vector<Term3> S;
    for (int i = 0; i < n1; ++i)
        for (int k = 0; k < n2; ++k)
            for (int j = 0; j < n3; ++j) {
                Term3 t;
                t.u.p = 1ULL << (i * n2 + k);
                t.v.p = 1ULL << (k * n3 + j);
                t.w.p = 1ULL << (i * n3 + j);
                S.push_back(t);
            }
    return S;
}

int main(int argc, char** argv) {
    int n1 = std::atoi(argv[1]), n2 = std::atoi(argv[2]), n3 = std::atoi(argv[3]);
    double budget = (argc > 4) ? std::atof(argv[4]) : 15.0;
    int target_R = (argc > 5) ? std::atoi(argv[5]) : 1;

    std::vector<Term3> seed = build_seed_f3(n1, n2, n3);
    std::mutex mtx;
    std::vector<std::vector<Term3>> pool = {seed};
    std::atomic<int> best_R((int)seed.size());
    std::atomic<bool> stop(false);
    std::atomic<uint64_t> total_flips(0), total_plus(0);
    auto t0 = std::chrono::steady_clock::now();

    auto worker = [&](int tid) {
        SplitMix64 rng(0x9E3779B97F4A7C15ULL ^ (tid * 0xBF58476D1CE4E5B9ULL) ^
                       (uint64_t)std::chrono::high_resolution_clock::now().time_since_epoch().count());
        struct Edge { int i, j, ax, sgn; };
        std::vector<Edge> edges; edges.reserve(512);
        uint32_t next_birth = 1;

        while (!stop.load(std::memory_order_relaxed)) {
            if (std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() >= budget) break;
            std::vector<Term3> S;
            { std::lock_guard<std::mutex> lk(mtx); S = pool[rng.next() % pool.size()]; }
            for (auto& tm : S) tm.birth = 0;
            int walk_best = (int)S.size();
            uint64_t since_plus = 0, local_flips = 0;
            uint32_t active_birth = 0; int ttl = 0;
            int pi = -1, pj = -1, pax = -1;

            auto rebuild_edges = [&]() {
                edges.clear();
                int R = (int)S.size();
                for (int i = 0; i < R; ++i)
                    for (int j = i + 1; j < R; ++j) {
                        if (active_birth != 0 && S[i].birth == active_birth && S[j].birth == active_birth) continue;
                        int su = eq_or_neg(S[i].u, S[j].u); if (su) edges.push_back({i, j, 0, su});
                        int sv = eq_or_neg(S[i].v, S[j].v); if (sv) edges.push_back({i, j, 1, sv});
                        int sw = eq_or_neg(S[i].w, S[j].w); if (sw) edges.push_back({i, j, 2, sw});
                    }
            };
            bool dirty = true;

            for (uint64_t step = 0; step < 3000000ULL; ++step) {
                if ((step & 4095ULL) == 0) {
                    if (stop.load(std::memory_order_relaxed)) break;
                    if (std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() >= budget) break;
                }
                if (ttl > 0 && --ttl == 0) { active_birth = 0; dirty = true; }
                if (dirty) { rebuild_edges(); dirty = false; }

                if (!edges.empty() && since_plus < 22000ULL) {
                    Edge ed = edges[rng.next() % edges.size()];
                    if (edges.size() > 1 && ed.i == pi && ed.j == pj && ed.ax == pax) ed = edges[rng.next() % edges.size()];
                    // Sparsity tournament of 2 edges (30% of flips)
                    if (edges.size() >= 4 && (rng.next() & 3ULL) == 0) {
                        Edge alt = edges[rng.next() % edges.size()];
                        if (S[alt.i].u.popcnt() + S[alt.j].u.popcnt() < S[ed.i].u.popcnt() + S[ed.j].u.popcnt()) ed = alt;
                    }
                    auto get_leg = [](Term3& tm, int l) -> F3Vec& { return l == 0 ? tm.u : (l == 1 ? tm.v : tm.w); };
                    int sub = (ed.ax + 1 + (rng.next() & 1ULL)) % 3;
                    int oth = 3 - ed.ax - sub;
                    F3Vec& va = get_leg(S[ed.i], sub);
                    F3Vec& vb = get_leg(S[ed.j], sub);
                    F3Vec& wa = get_leg(S[ed.i], oth);
                    F3Vec& wb = get_leg(S[ed.j], oth);
                    F3Vec va_p = f3_add(va, vb),        wb_p = f3_sub(wb, f3_scale(wa, ed.sgn));
                    F3Vec va_m = f3_sub(va, vb),        wb_m = f3_add(wb, f3_scale(wa, ed.sgn));
                    int w_p = va_p.popcnt() + wb_p.popcnt();
                    int w_m = va_m.popcnt() + wb_m.popcnt();
                    bool pick_p = (w_p < w_m) ? ((rng.next() & 7ULL) != 0) : ((w_m < w_p) ? ((rng.next() & 7ULL) == 0) : ((rng.next() & 1ULL) != 0));
                    F3Vec nva = pick_p ? va_p : va_m;
                    F3Vec nwb = pick_p ? wb_p : wb_m;
                    if (nva.popcnt() + nwb.popcnt() <= 16) {
                        va = nva; wb = nwb;
                    }
                    pi = ed.i; pj = ed.j; pax = ed.ax;
                    local_flips++; since_plus++;

                    int bef = (int)S.size();
                    if (va.is_zero() || wb.is_zero() || (step & 31ULL) == 0) {
                        if (active_birth == 0 && (step & 511ULL) == 0) f3_subspace_reduce(S, n1*n2, n2*n3, n1*n3);
                        else reduce_f3(S, active_birth);
                        dirty = true;
                    } else {
                        // Incremental O(R) edge update for (ed.i, ed.j)!
                        int ci = ed.i, cj = ed.j;
                        size_t widx = 0;
                        for (size_t e = 0; e < edges.size(); ++e)
                            if (edges[e].i != ci && edges[e].i != cj && edges[e].j != ci && edges[e].j != cj)
                                edges[widx++] = edges[e];
                        edges.resize(widx);
                        int R = (int)S.size();
                        for (int k = 0; k < R; ++k) {
                            if (k == ci || k == cj) continue;
                            if (!(active_birth && S[k].birth == active_birth && S[ci].birth == active_birth)) {
                                int a = std::min(k, ci), b = std::max(k, ci);
                                int su = eq_or_neg(S[a].u, S[b].u); if (su) edges.push_back({a, b, 0, su});
                                int sv = eq_or_neg(S[a].v, S[b].v); if (sv) edges.push_back({a, b, 1, sv});
                                int sw = eq_or_neg(S[a].w, S[b].w); if (sw) edges.push_back({a, b, 2, sw});
                            }
                            if (!(active_birth && S[k].birth == active_birth && S[cj].birth == active_birth)) {
                                int a = std::min(k, cj), b = std::max(k, cj);
                                int su = eq_or_neg(S[a].u, S[b].u); if (su) edges.push_back({a, b, 0, su});
                                int sv = eq_or_neg(S[a].v, S[b].v); if (sv) edges.push_back({a, b, 1, sv});
                                int sw = eq_or_neg(S[a].w, S[b].w); if (sw) edges.push_back({a, b, 2, sw});
                            }
                        }
                        if (!(active_birth && S[ci].birth == active_birth && S[cj].birth == active_birth)) {
                            int a = std::min(ci, cj), b = std::max(ci, cj);
                            int su = eq_or_neg(S[a].u, S[b].u); if (su) edges.push_back({a, b, 0, su});
                            int sv = eq_or_neg(S[a].v, S[b].v); if (sv) edges.push_back({a, b, 1, sv});
                            int sw = eq_or_neg(S[a].w, S[b].w); if (sw) edges.push_back({a, b, 2, sw});
                        }
                    }

                    int aft = (int)S.size();
                    if (aft < bef) {
                        since_plus = 0;
                        if (aft < walk_best) walk_best = aft;
                        if (aft <= best_R.load(std::memory_order_relaxed)) {
                            std::lock_guard<std::mutex> lk(mtx);
                            if (aft < best_R.load() && verify_f3(S, n1, n2, n3)) {
                                best_R.store(aft);
                                pool.clear(); pool.push_back(S);
                                double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
                                std::printf("  [GF(3) NEW RANK!] <%dx%dx%d> R = %d verified at %.2fs (tid %d)\n", n1, n2, n3, aft, el, tid);
                                std::fflush(stdout);
                                if (aft <= target_R) stop.store(true);
                            } else if (aft == best_R.load() && pool.size() < 24 && verify_f3(S, n1, n2, n3)) {
                                pool.push_back(S);
                            }
                        }
                    }
                } else {
                    since_plus = 0;
                    int R = (int)S.size();
                    if (R < walk_best + 2 && R >= 2) {
                        int i = rng.next() % R, j = rng.next() % (R - 1);
                        if (j >= i) ++j;
                        int perm = rng.next() % 3;
                        int lu = perm, lv = (perm + 1) % 3, lw = (perm + 2) % 3;
                        int s = (rng.next() & 1ULL) ? 1 : -1;
                        auto get_leg = [](Term3& tm, int l) -> F3Vec& { return l == 0 ? tm.u : (l == 1 ? tm.v : tm.w); };
                        // Try to connect to a 3rd term k!
                        for (int tr = 0; tr < 10; ++tr) {
                            int ci = rng.next() % R, cj = rng.next() % (R - 1);
                            if (cj >= ci) ++cj;
                            int cs = (rng.next() & 1ULL) ? 1 : -1;
                            F3Vec ux = f3_add(S[ci].u, f3_scale(S[cj].u, cs));
                            bool hit = false;
                            for (int k = 0; k < R; ++k) if (k != ci && k != cj && eq_or_neg(S[k].u, ux)) { hit = true; break; }
                            if (hit) { i = ci; j = cj; s = cs; lu = 0; lv = 1; lw = 2; break; }
                        }
                        F3Vec u1 = get_leg(S[i], lu), v1 = get_leg(S[i], lv), w1 = get_leg(S[i], lw);
                        F3Vec u2 = get_leg(S[j], lu), v2 = get_leg(S[j], lv), w2 = get_leg(S[j], lw);
                        uint32_t bid = ++next_birth;
                        Term3 stn;
                        get_leg(stn, lu) = f3_scale(u2, s);
                        get_leg(stn, lv) = v1;
                        get_leg(stn, lw) = f3_sub(w2, w1);
                        get_leg(S[i], lu) = f3_add(u1, f3_scale(u2, s));
                        get_leg(S[j], lv) = f3_sub(v2, f3_scale(v1, s));
                        S[i].birth = bid; S[j].birth = bid; stn.birth = bid;
                        S.push_back(stn);
                        active_birth = bid; ttl = 14;
                        reduce_f3(S, active_birth);
                        dirty = true;
                        total_plus.fetch_add(1, std::memory_order_relaxed);
                    } else {
                        break;
                    }
                }
            }
            total_flips.fetch_add(local_flips, std::memory_order_relaxed);
        }
    };

    std::vector<std::thread> ths;
    for (int t = 0; t < 28; ++t) ths.emplace_back(worker, t);
    for (auto& th : ths) th.join();

    double sec = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::printf("[2-BIT GF(3) DYADIC-CAPABLE ENGINE] <%dx%dx%d> start=%zu -> BEST_GF3_R=%d (verified=%d) flips=%llu (%.2fM/s) plus=%llu sec=%.2f\n",
                n1, n2, n3, seed.size(), best_R.load(), (int)verify_f3(pool[0], n1, n2, n3),
                (unsigned long long)total_flips.load(), total_flips.load() / (sec * 1e6),
                (unsigned long long)total_plus.load(), sec);
    return 0;
}
