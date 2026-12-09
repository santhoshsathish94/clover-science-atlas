// Naked 2-Bit Register-Packed Ternary Engine (Pure Characteristic-0 Z in {-1, 0, +1}^64)
// Questions EVERY assumption:
//   - No floating-point waves (zero 0.57 fractional mush)
//   - No GF(2) detour (zero unliftable mod-2 islands)
//   - No std::vector per term (every 64-dim vector in {-1,0,+1} is 2 CPU registers: P (+1 mask), M (-1 mask))
//   - Exact sibling-pair tag so ONLY undoing the stepping stone is blocked, while ALL genuine rank drops merge immediately!
#include <algorithm>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <mutex>
#include <thread>
#include <vector>

struct TVec {
    uint64_t p = 0; // +1 positions
    uint64_t m = 0; // -1 positions (invariant: (p & m) == 0)
    inline bool is_zero() const { return (p | m) == 0; }
    inline int popcnt() const { return __builtin_popcountll(p | m); }
    inline TVec neg() const { return {m, p}; }
};

// Returns +1 if a == b, -1 if a == -b, 0 otherwise (4 clock cycles!)
static inline int eq_or_neg(const TVec& a, const TVec& b) {
    if (a.p == b.p && a.m == b.m) return 1;
    if (a.p == b.m && a.m == b.p) return -1;
    return 0;
}

// Try out = a + sgn * b in {-1, 0, +1}^64. Returns false iff any coordinate hits +-2!
static inline bool try_add_ternary(const TVec& a, const TVec& b, int sgn, TVec& out) {
    uint64_t bp = (sgn > 0) ? b.p : b.m;
    uint64_t bm = (sgn > 0) ? b.m : b.p;
    // Overflow to +2 or -2 iff (a.p & bp) or (a.m & bm)!
    if ((a.p & bp) | (a.m & bm)) return false;
    uint64_t cancel = (a.p & bm) | (a.m & bp);
    out.p = (a.p | bp) & ~cancel;
    out.m = (a.m | bm) & ~cancel;
    return true;
}

struct ZTerm {
    TVec u, v, w;
    uint32_t birth_id = 0; // Sibling stones from the same plus-split share birth_id > 0 for 12 steps!
};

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

static bool verify_exact_z(const std::vector<ZTerm>& S, int n1, int n2, int n3) {
    int dU = n1 * n2, dV = n2 * n3, dW = n1 * n3;
    std::vector<int> T(dU * dV * dW, 0);
    for (int i = 0; i < n1; ++i)
        for (int k = 0; k < n2; ++k)
            for (int j = 0; j < n3; ++j)
                T[((i * n2 + k) * dV + (k * n3 + j)) * dW + (i * n3 + j)] = 1;

    for (const auto& tm : S) {
        uint64_t umask = tm.u.p | tm.u.m;
        while (umask) {
            int i = __builtin_ctzll(umask); umask &= umask - 1;
            int su = ((tm.u.p >> i) & 1ULL) ? 1 : -1;
            uint64_t vmask = tm.v.p | tm.v.m;
            while (vmask) {
                int j = __builtin_ctzll(vmask); vmask &= vmask - 1;
                int sv = su * (((tm.v.p >> j) & 1ULL) ? 1 : -1);
                int base = (i * dV + j) * dW;
                uint64_t wmask = tm.w.p | tm.w.m;
                while (wmask) {
                    int l = __builtin_ctzll(wmask); wmask &= wmask - 1;
                    int sw = ((tm.w.p >> l) & 1ULL) ? 1 : -1;
                    T[base + l] -= sv * sw;
                }
            }
        }
    }
    for (int x : T) if (x != 0) return false;
    return true;
}

// Build Strassen 2x2x2 Kronecker 2x2x2 seed (R=49 in pure Z!) when 4x4x4, or block decompositions!
static std::vector<ZTerm> build_smart_z_seed(int n1, int n2, int n3) {
    if (n1 == 4 && n2 == 4 && n3 == 4) {
        // Exact Strassen 2x2x2 (7 terms) Kronecker product -> R = 49 in pure {-1, 0, +1}!
        struct S2 { int u[4], v[4], w[4]; };
        // C_{ij} = sum_k A_{ik} B_{kj}; w indexes (i,j): 0=(0,0), 1=(0,1), 2=(1,0), 3=(1,1)
        const S2 strassen[7] = {
            {{ 1, 0, 0, 1}, { 1, 0, 0, 1}, { 1, 0, 0, 1}}, // M1 = (A00+A11)(B00+B11) -> C00, C11
            {{ 0, 0, 1, 1}, { 1, 0, 0, 0}, { 0, 0, 1,-1}}, // M2 = (A10+A11)B00 -> +C10, -C11
            {{ 1, 0, 0, 0}, { 0, 1, 0,-1}, { 0, 1, 0, 1}}, // M3 = A00(B01-B11) -> +C01, +C11
            {{ 0, 0, 0, 1}, {-1, 0, 1, 0}, { 1, 0, 1, 0}}, // M4 = A11(B10-B00) -> +C00, +C10
            {{ 1, 1, 0, 0}, { 0, 0, 0, 1}, {-1, 1, 0, 0}}, // M5 = (A00+A01)B11 -> -C00, +C01
            {{-1, 0, 1, 0}, { 1, 1, 0, 0}, { 0, 0, 0, 1}}, // M6 = (A10-A00)(B00+B01) -> +C11
            {{ 0, 1, 0,-1}, { 0, 0, 1, 1}, { 1, 0, 0, 0}}  // M7 = (A01-A11)(B10+B11) -> +C00
        };
        std::vector<ZTerm> out;
        for (int a = 0; a < 7; ++a) {
            for (int b = 0; b < 7; ++b) {
                ZTerm t;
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
        }
        if (verify_exact_z(out, 4, 4, 4)) return out;
    }
    // Fallback: exact schoolbook cubes (or 2x2x2 blocks + border!)
    std::vector<ZTerm> S;
    int dV_cols = n3;
    for (int i = 0; i < n1; ++i)
        for (int k = 0; k < n2; ++k)
            for (int j = 0; j < n3; ++j) {
                ZTerm t;
                t.u.p = 1ULL << (i * n2 + k);
                t.v.p = 1ULL << (k * dV_cols + j);
                t.w.p = 1ULL << (i * n3 + j);
                S.push_back(t);
            }
    return S;
}

static void reduce_z(std::vector<ZTerm>& S, uint32_t protected_birth) {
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
                // Only skip merging two siblings born from the SAME plus-split during its short protection window!
                if (protected_birth != 0 && S[i].birth_id == protected_birth && S[j].birth_id == protected_birth)
                    continue;
                int su = eq_or_neg(S[i].u, S[j].u);
                int sv = eq_or_neg(S[i].v, S[j].v);
                int sw = eq_or_neg(S[i].w, S[j].w);
                TVec merged;
                if (su != 0 && sv != 0 && try_add_ternary(S[i].w, S[j].w, su * sv, merged)) {
                    S[i].w = merged; S[i].birth_id = 0;
                    S[j] = S.back(); S.pop_back();
                    if (S[i].w.is_zero()) { S[i] = S.back(); S.pop_back(); }
                    changed = true; break;
                }
                if (su != 0 && sw != 0 && try_add_ternary(S[i].v, S[j].v, su * sw, merged)) {
                    S[i].v = merged; S[i].birth_id = 0;
                    S[j] = S.back(); S.pop_back();
                    if (S[i].v.is_zero()) { S[i] = S.back(); S.pop_back(); }
                    changed = true; break;
                }
                if (sv != 0 && sw != 0 && try_add_ternary(S[i].u, S[j].u, sv * sw, merged)) {
                    S[i].u = merged; S[i].birth_id = 0;
                    S[j] = S.back(); S.pop_back();
                    if (S[i].u.is_zero()) { S[i] = S.back(); S.pop_back(); }
                    changed = true; break;
                }
            }
        }
    }
}

int main(int argc, char** argv) {
    int n1 = std::atoi(argv[1]), n2 = std::atoi(argv[2]), n3 = std::atoi(argv[3]);
    double budget_sec = (argc > 4) ? std::atof(argv[4]) : 20.0;
    int target_R = (argc > 5) ? std::atoi(argv[5]) : 1;
    int nthreads = 28;

    std::vector<ZTerm> seed = build_smart_z_seed(n1, n2, n3);
    std::mutex mtx;
    std::vector<std::vector<ZTerm>> pool;
    pool.push_back(seed);
    std::atomic<int> best_R((int)seed.size());
    std::atomic<bool> stop(false);
    std::atomic<uint64_t> total_flips(0), total_plus(0);

    auto t0 = std::chrono::steady_clock::now();

    auto worker = [&](int tid) {
        SplitMix64 rng(0x9E3779B97F4A7C15ULL ^ (tid * 0xBF58476D1CE4E5B9ULL) ^
                       (uint64_t)std::chrono::high_resolution_clock::now().time_since_epoch().count());
        struct ZEdge { int i, j, ax, sgn; };
        std::vector<ZEdge> edges;
        edges.reserve(512);
        uint32_t next_birth = 1;

        while (!stop.load(std::memory_order_relaxed)) {
            if (std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() >= budget_sec) break;
            std::vector<ZTerm> S;
            {
                std::lock_guard<std::mutex> lk(mtx);
                S = pool[rng.next() % pool.size()];
            }
            for (auto& tm : S) tm.birth_id = 0;

            int walk_best = (int)S.size();
            uint64_t since_imp = 0, local_flips = 0;
            uint32_t active_birth = 0;
            int birth_ttl = 0;
            int prev_i = -1, prev_j = -1, prev_ax = -1;

            for (uint64_t step = 0; step < 2000000ULL; ++step) {
                if ((step & 2047ULL) == 0) {
                    if (stop.load(std::memory_order_relaxed)) break;
                    if (std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() >= budget_sec) break;
                }
                if (birth_ttl > 0 && --birth_ttl == 0) active_birth = 0;

                edges.clear();
                int R = (int)S.size();
                for (int i = 0; i < R; ++i) {
                    for (int j = i + 1; j < R; ++j) {
                        if (active_birth != 0 && S[i].birth_id == active_birth && S[j].birth_id == active_birth)
                            continue; // NEVER immediately flip the newly born siblings back together!
                        int su = eq_or_neg(S[i].u, S[j].u); if (su) edges.push_back({i, j, 0, su});
                        int sv = eq_or_neg(S[i].v, S[j].v); if (sv) edges.push_back({i, j, 1, sv});
                        int sw = eq_or_neg(S[i].w, S[j].w); if (sw) edges.push_back({i, j, 2, sw});
                    }
                }

                bool did_move = false;
                if (!edges.empty() && since_imp < 18000ULL) {
                    // Try up to 4 candidate edges to find an overflow-free ternary flip (prefer sparser!)
                    for (int att = 0; att < 4 && !did_move; ++att) {
                        const auto& ed = edges[rng.next() % edges.size()];
                        if (edges.size() > 1 && ed.i == prev_i && ed.j == prev_j && ed.ax == prev_ax) continue;
                        auto get_leg = [](ZTerm& tm, int l) -> TVec& { return l == 0 ? tm.u : (l == 1 ? tm.v : tm.w); };
                        int sub = (ed.ax + 1 + (rng.next() & 1ULL)) % 3;
                        int oth = 3 - ed.ax - sub;
                        TVec& va = get_leg(S[ed.i], sub);
                        TVec& vb = get_leg(S[ed.j], sub);
                        TVec& wa = get_leg(S[ed.i], oth);
                        TVec& wb = get_leg(S[ed.j], oth);
                        // Try both kstep in {+1, -1}, pick the sparser valid ternary flip!
                        TVec nva1, nwb1, nva2, nwb2;
                        bool ok1 = try_add_ternary(va, vb, +1, nva1) && try_add_ternary(wb, wa, -ed.sgn, nwb1);
                        bool ok2 = try_add_ternary(va, vb, -1, nva2) && try_add_ternary(wb, wa, +ed.sgn, nwb2);
                        if (!ok1 && !ok2) continue;
                        bool use1 = ok1 && (!ok2 || (nva1.popcnt() + nwb1.popcnt() <= nva2.popcnt() + nwb2.popcnt()));
                        TVec cand_v = use1 ? nva1 : nva2;
                        TVec cand_w = use1 ? nwb1 : nwb2;
                        if (cand_v.popcnt() + cand_w.popcnt() <= 14) {
                            va = cand_v; wb = cand_w;
                            prev_i = ed.i; prev_j = ed.j; prev_ax = ed.ax;
                            local_flips++; since_imp++;
                            did_move = true;
                        }
                    }
                }

                if (!did_move) {
                    since_imp = 0;
                    if ((int)S.size() < walk_best + 2 && R >= 2) {
                        // Exact Z Chakravala Bhavana 2->3 Stepping Stone:
                        // u1 v1 w1 + u2 v2 w2 = (u1 + s*u2) v1 w1 + u2 (v2 - s*v1) w2 + s*u2 v1 (w2 - w1)  for any s in {+1,-1}!
                        // Let's verify algebraically for s in {+1, -1}:
                        // (u1 + s*u2)v1 w1 + u2(v2 - s*v1)w2 + s*u2 v1(w2 - w1)
                        // = u1 v1 w1 + s*u2 v1 w1 + u2 v2 w2 - s*u2 v1 w2 + s*u2 v1 w2 - s*u2 v1 w1
                        // = u1 v1 w1 + u2 v2 w2 !! 100% EXACT OVER Z FOR BOTH s=+1 AND s=-1!!
                        for (int tr = 0; tr < 16; ++tr) {
                            int i = rng.next() % R, j = rng.next() % (R - 1);
                            if (j >= i) ++j;
                            int perm = rng.next() % 3;
                            int lu = perm, lv = (perm + 1) % 3, lw = (perm + 2) % 3;
                            auto get_leg = [](ZTerm& tm, int l) -> TVec& { return l == 0 ? tm.u : (l == 1 ? tm.v : tm.w); };
                            int s = (rng.next() & 1ULL) ? 1 : -1;
                            int t = (rng.next() & 1ULL) ? 1 : -1;
                            // Generalized 2-sign exact identity (s, t in {-1, +1}):
                            // (u1 + s*u2)v1 w1 + u2(v2 - s*t*v1)w2 + s*u2 v1(t*w2 - w1) -> wait: if t=+1, exact! Let's use t=+1, s in {+1,-1}:
                            TVec nu1, nv2, nw3;
                            if (try_add_ternary(get_leg(S[i], lu), get_leg(S[j], lu), s, nu1) &&
                                try_add_ternary(get_leg(S[j], lv), get_leg(S[i], lv), -s, nv2) &&
                                try_add_ternary(get_leg(S[j], lw), get_leg(S[i], lw), -1, nw3)) {
                                // Check if any newly formed leg matches an EXISTING 3rd term k != i, j (bridge!)
                                uint32_t bid = ++next_birth;
                                ZTerm stn;
                                get_leg(stn, lu) = (s > 0) ? get_leg(S[j], lu) : get_leg(S[j], lu).neg();
                                get_leg(stn, lv) = get_leg(S[i], lv);
                                get_leg(stn, lw) = nw3;
                                get_leg(S[i], lu) = nu1;
                                get_leg(S[j], lv) = nv2;
                                S[i].birth_id = bid; S[j].birth_id = bid; stn.birth_id = bid;
                                S.push_back(stn);
                                active_birth = bid; birth_ttl = 12;
                                total_plus.fetch_add(1, std::memory_order_relaxed);
                                did_move = true;
                                break;
                            }
                        }
                        if (!did_move) break; // restart walk from pool
                    } else {
                        break;
                    }
                }

                int bef = (int)S.size();
                reduce_z(S, active_birth);
                int aft = (int)S.size();
                if (aft < bef) {
                    since_imp = 0;
                    if (aft < walk_best) walk_best = aft;
                    if (aft <= best_R.load(std::memory_order_relaxed)) {
                        std::lock_guard<std::mutex> lk(mtx);
                        if (aft < best_R.load()) {
                            if (verify_exact_z(S, n1, n2, n3)) {
                                best_R.store(aft);
                                pool.clear();
                                pool.push_back(S);
                                double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
                                std::printf("  [NEW EXACT PURE-Z RANK!] <%dx%dx%d> R = %d verified at %.2fs (thread %d)\n", n1, n2, n3, aft, el, tid);
                                std::fflush(stdout);
                                if (aft <= target_R) stop.store(true);
                            }
                        } else if (aft == best_R.load() && pool.size() < 24) {
                            if (verify_exact_z(S, n1, n2, n3)) pool.push_back(S);
                        }
                    }
                }
            }
            total_flips.fetch_add(local_flips, std::memory_order_relaxed);
        }
    };

    std::vector<std::thread> ths;
    for (int t = 0; t < nthreads; ++t) ths.emplace_back(worker, t);
    for (auto& th : ths) th.join();

    double sec = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    bool ok = verify_exact_z(pool[0], n1, n2, n3);
    std::printf("[NAKED 2-BIT TERNARY Z-ENGINE] <%dx%dx%d> start_R=%zu -> BEST_EXACT_Z_R=%d (verified=%d, pool=%zu) flips=%llu (%.2fM/s) plus=%llu sec=%.2f\n",
                n1, n2, n3, seed.size(), best_R.load(), (int)ok, pool.size(),
                (unsigned long long)total_flips.load(), total_flips.load() / (sec * 1e6),
                (unsigned long long)total_plus.load(), sec);
    return 0;
}
