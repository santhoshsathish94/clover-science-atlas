// Clover Nature C_3-Symmetric Orbit Engine (`fmm_c3_nature_engine.cpp`)
// Works in Nature's unbroken cyclic trace basis Tr(A B C) = sum_{i,j,k} A_{ij} B_{jk} C_{ki}:
//   - Every state is C_3-invariant: a set of 1-term Fixed cubes (u,u,u) and 3-term Cyclic Wave Orbits {(u,v,w),(v,w,u),(w,u,v)}.
//   - Cluster Orbit Flips move 6 rank-1 tensors in unison (cutting search dimension by 3x!).
//   - Exact GF(2) Cube-Orbit Identity:
//       Orbit3(u, u, w) ^ Orbit3(w, w, u) == Fixed(u ^ w) ^ Fixed(u) ^ Fixed(w)
//     couples Fixed1 and Orbit3 states, unlocking non-multiples-of-3 like <2x2x2:7> and <3x3x3:23>!

#include <algorithm>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <mutex>
#include <random>
#include <thread>
#include <vector>

struct Orbit3 {
    uint64_t u, v, w; // stands for (u,v,w) ^ (v,w,u) ^ (w,u,v)
};

struct C3State {
    std::vector<uint64_t> fixed;  // each x stands for (x, x, x) [rank 1]
    std::vector<Orbit3>   orbits; // each stands for 3 cyclic terms [rank 3]
    int rank() const { return (int)fixed.size() + 3 * (int)orbits.size(); }
};

static inline Orbit3 canon_rot(uint64_t u, uint64_t v, uint64_t w) {
    Orbit3 a{u, v, w}, b{v, w, u}, c{w, u, v};
    auto lt = [](const Orbit3& x, const Orbit3& y) {
        if (x.u != y.u) return x.u < y.u;
        if (x.v != y.v) return x.v < y.v;
        return x.w < y.w;
    };
    Orbit3 m = a;
    if (lt(b, m)) m = b;
    if (lt(c, m)) m = c;
    return m;
}

static inline Orbit3 rot_orbit(const Orbit3& o, int r) {
    if (r == 0) return o;
    if (r == 1) return {o.v, o.w, o.u};
    return {o.w, o.u, o.v};
}

// Expand C3State into standard (A, B, C=W^T) bitmasks for universal verifier & Hensel lifter!
struct FullTerm { uint64_t u, v, w; };

std::vector<FullTerm> expand_to_standard_brent(const C3State& st, int n) {
    auto transpose_mask = [n](uint64_t m) -> uint64_t {
        uint64_t out = 0;
        for (int k = 0; k < n; ++k)
            for (int i = 0; i < n; ++i)
                if ((m >> (k * n + i)) & 1ULL)
                    out |= (1ULL << (i * n + k));
        return out;
    };
    std::vector<FullTerm> S;
    S.reserve(st.rank());
    for (uint64_t x : st.fixed) {
        S.push_back({x, x, transpose_mask(x)});
    }
    for (const auto& o : st.orbits) {
        S.push_back({o.u, o.v, transpose_mask(o.w)});
        S.push_back({o.v, o.w, transpose_mask(o.u)});
        S.push_back({o.w, o.u, transpose_mask(o.v)});
    }
    return S;
}

bool verify_c3_brent(const C3State& st, int n) {
    auto S = expand_to_standard_brent(st, n);
    for (int ic = 0; ic < n; ++ic) {
        for (int lc = 0; lc < n; ++lc) {
            int w_bit = ic * n + lc;
            for (int ia = 0; ia < n; ++ia) {
                for (int ja = 0; ja < n; ++ja) {
                    int u_bit = ia * n + ja;
                    for (int kb = 0; kb < n; ++kb) {
                        for (int lb = 0; lb < n; ++lb) {
                            int v_bit = kb * n + lb;
                            int expected = (ic == ia && lc == lb && ja == kb) ? 1 : 0;
                            int actual = 0;
                            for (const auto& t : S) {
                                if (((t.u >> u_bit) & 1ULL) && ((t.v >> v_bit) & 1ULL) && ((t.w >> w_bit) & 1ULL))
                                    actual ^= 1;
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

C3State naive_c3_state(int n, bool pure_orbits = false) {
    C3State st;
    if (!pure_orbits || n < 2) {
        for (int i = 0; i < n; ++i) {
            st.fixed.push_back(1ULL << (i * n + i));
        }
    } else {
        // Diagonal partition {{0, n-1}, {1, n-2}, ...}: absorb all E_ii^(x)3 into pure C_3 Orbit3s (0 frozen fixed cubes!)
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            uint64_t ea = 1ULL << (lo * n + lo);
            uint64_t eb = 1ULL << (hi * n + hi);
            uint64_t eab = ea ^ eb;
            st.orbits.push_back(canon_rot(eab, ea, ea));
            st.orbits.push_back(canon_rot(eab, eb, eb));
            st.orbits.push_back(canon_rot(eab, ea, eb));
            ++lo; --hi;
        }
        if (lo == hi) {
            uint64_t ec = 1ULL << (lo * n + lo);
            uint64_t ed = 1ULL << 0; // partner diagonal 0
            st.orbits.push_back(canon_rot(ec ^ ed, ec, ec));
            st.orbits.push_back(canon_rot(ed, ec, ec));
        }
    }
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            for (int k = 0; k < n; ++k) {
                if (i == j && j == k) continue;
                int c0 = i * n * n + j * n + k;
                int c1 = j * n * n + k * n + i;
                int c2 = k * n * n + i * n + j;
                if (c0 < c1 && c0 < c2) {
                    st.orbits.push_back(canon_rot(1ULL << (i * n + j), 1ULL << (j * n + k), 1ULL << (k * n + i)));
                }
            }
        }
    }
    return st;
}

void reduce_c3(C3State& st) {
    bool changed = true;
    while (changed) {
        changed = false;
        // 1. Clean fixed: remove 0s and cancel duplicate (x,x,x) ^ (x,x,x) = 0!
        std::sort(st.fixed.begin(), st.fixed.end());
        std::vector<uint64_t> nf;
        for (size_t i = 0; i < st.fixed.size(); ) {
            if (st.fixed[i] == 0) { ++i; changed = true; continue; }
            if (i + 1 < st.fixed.size() && st.fixed[i] == st.fixed[i + 1]) {
                i += 2; // XOR cancels over GF(2)!
                changed = true;
            } else {
                nf.push_back(st.fixed[i]);
                ++i;
            }
        }
        st.fixed.swap(nf);

        // 2. Clean orbits: remove 0s; if u==v==w -> 3*(u,u,u) == 1*(u,u,u) over GF(2) (DROP 2 RANK IMMEDIATELY!)
        for (size_t i = 0; i < st.orbits.size(); ) {
            auto& o = st.orbits[i];
            if (o.u == 0 || o.v == 0 || o.w == 0) {
                st.orbits[i] = st.orbits.back();
                st.orbits.pop_back();
                changed = true;
            } else if (o.u == o.v && o.v == o.w) {
                st.fixed.push_back(o.u);
                st.orbits[i] = st.orbits.back();
                st.orbits.pop_back();
                changed = true;
            } else {
                o = canon_rot(o.u, o.v, o.w);
                ++i;
            }
        }

        // 3. Merge any two orbits sharing 2 slots under some cyclic rotation (DROPS 3 RANK AT ONCE!)
        for (size_t i = 0; i < st.orbits.size() && !changed; ++i) {
            for (size_t j = i + 1; j < st.orbits.size() && !changed; ++j) {
                for (int r = 0; r < 3; ++r) {
                    Orbit3 b = rot_orbit(st.orbits[j], r);
                    if (st.orbits[i].u == b.u && st.orbits[i].v == b.v) {
                        st.orbits[i].w ^= b.w;
                        st.orbits[j] = st.orbits.back();
                        st.orbits.pop_back();
                        changed = true;
                        break;
                    }
                    if (st.orbits[i].u == b.u && st.orbits[i].w == b.w) {
                        st.orbits[i].v ^= b.v;
                        st.orbits[j] = st.orbits.back();
                        st.orbits.pop_back();
                        changed = true;
                        break;
                    }
                    if (st.orbits[i].v == b.v && st.orbits[i].w == b.w) {
                        st.orbits[i].u ^= b.u;
                        st.orbits[j] = st.orbits.back();
                        st.orbits.pop_back();
                        changed = true;
                        break;
                    }
                }
            }
        }

        // 4. Nature Cube-Orbit Contraction:
        //    If an orbit has two equal factors (u, u, w) AND Fixed contains BOTH u and w (or u and u^w, or w and u^w):
        //    Orbit3(u, u, w) ^ Fixed(u) ^ Fixed(w) == Orbit3(w, w, u) ^ Fixed(u ^ w)  [RANK DROPS BY 1 (5 -> 4)!]
        for (size_t i = 0; i < st.orbits.size() && !changed; ++i) {
            Orbit3 o = st.orbits[i];
            uint64_t a = 0, b = 0;
            if (o.u == o.v) { a = o.u; b = o.w; }
            else if (o.v == o.w) { a = o.v; b = o.u; }
            else if (o.w == o.u) { a = o.w; b = o.v; }
            if (!a || !b || a == b) continue;
            uint64_t ab = a ^ b;
            bool has_a  = std::binary_search(st.fixed.begin(), st.fixed.end(), a);
            bool has_b  = std::binary_search(st.fixed.begin(), st.fixed.end(), b);
            bool has_ab = std::binary_search(st.fixed.begin(), st.fixed.end(), ab);
            if ((int)has_a + (int)has_b + (int)has_ab >= 2) {
                // Toggle a, b, ab in fixed (removes >=2, adds <=1 -> net -1 or -3!) and flip (a,a,b) -> (b,b,a)!
                st.orbits[i] = canon_rot(b, b, a);
                st.fixed.push_back(a);
                st.fixed.push_back(b);
                st.fixed.push_back(ab);
                changed = true;
            }
        }
    }
}

struct OrbitEdge {
    int i, j, rot_j, shared_ax; // shared_ax: 0=u, 1=v, 2=w between orbits[i] and rot_orbit(orbits[j], rot_j)
};

int main(int argc, char** argv) {
    if (argc < 4) {
        std::cerr << "Usage: " << argv[0] << " <n> <out_json> <time_sec> [target_rank] [plus_interval]\n";
        return 1;
    }
    int n = std::atoi(argv[1]);
    std::string out_path = argv[2];
    double time_sec = std::atof(argv[3]);
    int target_rank = (argc > 4) ? std::atoi(argv[4]) : 1;
    uint64_t plus_interval = (argc > 5) ? std::strtoull(argv[5], nullptr, 10) : 18000ULL;
    int num_threads = 28;
    if (const char* env_th = std::getenv("FMM_THREADS")) num_threads = std::max(1, std::atoi(env_th));

    C3State init_st = naive_c3_state(n, n >= 4);
    if (argc > 6 && std::strlen(argv[6]) > 0) {
        std::ifstream fin(argv[6]);
        if (fin.is_open()) {
            C3State loaded;
            std::string tag;
            while (fin >> tag) {
                if (tag == "F") {
                    uint64_t x; fin >> x;
                    if (x) loaded.fixed.push_back(x);
                } else if (tag == "O") {
                    uint64_t u, v, w; fin >> u >> v >> w;
                    if (u && v && w) loaded.orbits.push_back(canon_rot(u, v, w));
                }
            }
            if ((loaded.fixed.size() + loaded.orbits.size()) > 0 && verify_c3_brent(loaded, n)) {
                init_st = loaded;
            }
        }
    }
    reduce_c3(init_st);

    std::mutex mtx;
    C3State global_best = init_st;
    std::atomic<int> global_best_rk(init_st.rank());
    std::atomic<bool> stop_flag(false);
    std::atomic<uint64_t> total_cluster_flips(0);

    auto t0 = std::chrono::steady_clock::now();

    auto worker = [&](int tid) {
        std::mt19937_64 rng(0xC3C3C3C39E3779B9ULL ^ ((uint64_t)tid * 0xBF58476D1CE4E5B9ULL) ^
                            (uint64_t)std::chrono::high_resolution_clock::now().time_since_epoch().count());
        std::vector<OrbitEdge> edges;
        edges.reserve(512);

        while (!stop_flag.load(std::memory_order_relaxed)) {
            if (std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() >= time_sec) break;

            C3State S;
            {
                std::lock_guard<std::mutex> lk(mtx);
                S = (tid % 2 == 0) ? global_best : init_st;
            }
            int walk_best = S.rank();
            uint64_t since_red = 0;
            uint64_t local_flips = 0;
            int cooldown = 0;

            for (uint64_t step = 0; step < 2000000ULL; ++step) {
                if ((step & 2047ULL) == 0) {
                    if (stop_flag.load(std::memory_order_relaxed)) break;
                    if (std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() >= time_sec) break;
                }

                edges.clear();
                int K = (int)S.orbits.size();
                for (int i = 0; i < K; ++i) {
                    const Orbit3& a = S.orbits[i];
                    for (int j = i + 1; j < K; ++j) {
                        for (int r = 0; r < 3; ++r) {
                            Orbit3 b = rot_orbit(S.orbits[j], r);
                            if (a.u == b.u) edges.push_back({i, j, r, 0});
                            if (a.v == b.v) edges.push_back({i, j, r, 1});
                            if (a.w == b.w) edges.push_back({i, j, r, 2});
                        }
                    }
                }

                // Also allow Fixed <-> Orbit3 Cube-Expansion Moves!
                // Fixed(u^w) ^ Fixed(u) ^ Fixed(w) -> Orbit3(u,u,w) ^ Orbit3(w,w,u) or Fixed(u) + Orbit3(u,v,w) flip!
                // Wait: Fixed(x) IS (x, x, x), which shares factor `x` with ANY Orbit3 containing `x`!!
                // Wait: flipping Fixed(x)=(x,x,x) with ONE term (x,v,w) of Orbit3(x,v,w) would break C_3 UNLESS you split Fixed(x):
                // Over GF(2): Fixed(x) == 3 * Fixed(x) = (x,x,x) ^ (x,x,x) ^ (x,x,x) == ONE Orbit3(x, x, x) (+2 rank)!
                // YES!! OVER GF(2), `(x, x, x)` == `Orbit3(x, x, x)` (`3` copies XOR to `1` copy mod 2!)!
                // That single exact identity `(x,x,x) == Orbit3(x,x,x)` (+2 rank) turns ANY Fixed1 into an Orbit3 so it can cluster-flip with ALL orbits!

                bool do_plus = edges.empty() || (since_red >= plus_interval);
                if (do_plus) {
                    since_red = 0;
                    if (S.rank() <= walk_best + 5) {
                        int choice = (int)(rng() % 3);
                        if (choice == 0 && !S.fixed.empty()) {
                            // Promote a random Fixed(x) -> Orbit3(x, x, x) (+2 rank) and immediately split/flip!
                            int fi = (int)(rng() % S.fixed.size());
                            uint64_t x = S.fixed[fi];
                            S.fixed[fi] = S.fixed.back();
                            S.fixed.pop_back();
                            if (!S.orbits.empty()) {
                                int oi = (int)(rng() % S.orbits.size());
                                Orbit3 o = rot_orbit(S.orbits[oi], (int)(rng() % 3));
                                // Plus-split (x,x,x) with (o.u, o.v, o.w):
                                S.orbits[oi] = canon_rot(x ^ o.u, x, x);
                                S.orbits.push_back(canon_rot(o.u, x ^ o.v, x));
                                S.orbits.push_back(canon_rot(o.u, o.v, x ^ o.w));
                                cooldown = 12;
                            } else {
                                S.fixed.push_back(x);
                            }
                        } else if (S.orbits.size() >= 2) {
                            int i = (int)(rng() % S.orbits.size());
                            int j = (int)(rng() % (S.orbits.size() - 1));
                            if (j >= i) ++j;
                            Orbit3 t1 = S.orbits[i];
                            Orbit3 t2 = rot_orbit(S.orbits[j], (int)(rng() % 3));
                            S.orbits[i] = canon_rot(t1.u ^ t2.u, t1.v, t1.w);
                            S.orbits[j] = canon_rot(t2.u, t1.v ^ t2.v, t1.w);
                            S.orbits.push_back(canon_rot(t2.u, t2.v, t1.w ^ t2.w));
                            cooldown = 14;
                        }
                        continue;
                    } else if (edges.empty()) {
                        break;
                    }
                }

                if (edges.empty()) break;
                const OrbitEdge& e = edges[rng() % edges.size()];
                Orbit3 a = S.orbits[e.i];
                Orbit3 b = rot_orbit(S.orbits[e.j], e.rot_j);
                int br = (int)(rng() & 1ULL);
                if (e.shared_ax == 0) {
                    if (br == 0) { a.w ^= b.w; b.v ^= a.v; }
                    else         { a.v ^= b.v; b.w ^= a.w; }
                } else if (e.shared_ax == 1) {
                    if (br == 0) { a.w ^= b.w; b.u ^= a.u; }
                    else         { a.u ^= b.u; b.w ^= a.w; }
                } else {
                    if (br == 0) { a.v ^= b.v; b.u ^= a.u; }
                    else         { a.u ^= b.u; b.v ^= a.v; }
                }
                S.orbits[e.i] = canon_rot(a.u, a.v, a.w);
                S.orbits[e.j] = canon_rot(b.u, b.v, b.w);

                // Also occasionally apply Cube-Orbit Contraction/Expansion on (u,u,w) orbits!
                if (n <= 3 && (rng() & 15ULL) == 0) {
                    for (int idx : {e.i, e.j}) {
                        if (idx >= (int)S.orbits.size()) continue;
                        Orbit3 o = S.orbits[idx];
                        uint64_t x = 0, y = 0;
                        if (o.u == o.v) { x = o.u; y = o.w; }
                        else if (o.v == o.w) { x = o.v; y = o.u; }
                        else if (o.w == o.u) { x = o.w; y = o.v; }
                        if (x && y && x != y && S.rank() <= walk_best + 3) {
                            S.orbits[idx] = canon_rot(y, y, x);
                            S.fixed.push_back(x);
                            S.fixed.push_back(y);
                            S.fixed.push_back(x ^ y);
                        }
                    }
                }

                ++local_flips;
                ++since_red;
                int old_rk = S.rank();
                if (cooldown > 0) {
                    --cooldown;
                    // Remove exact zero orbits even during cooldown
                    for (size_t q = 0; q < S.orbits.size(); ) {
                        if (!S.orbits[q].u || !S.orbits[q].v || !S.orbits[q].w) {
                            S.orbits[q] = S.orbits.back(); S.orbits.pop_back();
                        } else ++q;
                    }
                } else {
                    reduce_c3(S);
                }

                int new_rk = S.rank();
                if (new_rk < old_rk) {
                    since_red = 0;
                    if (new_rk < walk_best) walk_best = new_rk;
                    if (new_rk < global_best_rk.load(std::memory_order_relaxed)) {
                        std::lock_guard<std::mutex> lk(mtx);
                        reduce_c3(S);
                        int vrk = S.rank();
                        if (vrk < global_best.rank() && verify_c3_brent(S, n)) {
                            global_best = S;
                            global_best_rk.store(vrk);
                            std::cout << "  [C3-HIT] <" << n << "x" << n << "x" << n << "> rank=" << vrk
                                      << " (fixed=" << S.fixed.size() << ", orbits3=" << S.orbits.size() << ")\n" << std::flush;
                            if (vrk <= target_rank) {
                                stop_flag.store(true);
                                break;
                            }
                        }
                    }
                }
            }
            total_cluster_flips.fetch_add(local_flips, std::memory_order_relaxed);
        }
    };

    std::vector<std::thread> pool;
    for (int t = 0; t < num_threads; ++t) pool.emplace_back(worker, t);
    for (auto& th : pool) th.join();

    reduce_c3(global_best);
    bool ok = verify_c3_brent(global_best, n);
    auto full_S = expand_to_standard_brent(global_best, n);
    double elapsed = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();

    std::ofstream fout(out_path);
    fout << "{\n";
    fout << "  \"format\": \"" << n << "x" << n << "x" << n << "\",\n";
    fout << "  \"rank_f2\": " << full_S.size() << ",\n";
    fout << "  \"fixed_cubes\": " << global_best.fixed.size() << ",\n";
    fout << "  \"cyclic_orbits3\": " << global_best.orbits.size() << ",\n";
    fout << "  \"verified_f2_brent\": " << (ok ? "true" : "false") << ",\n";
    fout << "  \"cluster_flips\": " << total_cluster_flips.load() << ",\n";
    fout << "  \"elapsed_sec\": " << elapsed << ",\n";
    if (argc > 7 && std::strlen(argv[7]) > 0) {
        std::ofstream fs(argv[7]);
        for (uint64_t x : global_best.fixed) fs << "F " << x << "\n";
        for (const auto& o : global_best.orbits) fs << "O " << o.u << " " << o.v << " " << o.w << "\n";
    }
    fout << "  \"bitmasks\": [\n";
    for (size_t i = 0; i < full_S.size(); ++i) {
        fout << "    [" << full_S[i].u << ", " << full_S[i].v << ", " << full_S[i].w << "]"
             << (i + 1 < full_S.size() ? "," : "") << "\n";
    }
    fout << "  ]\n}\n";
    fout.close();

    std::cout << "[NATURE-C3] <" << n << "x" << n << "x" << n << "> final_rank=" << full_S.size()
              << " (" << global_best.fixed.size() << " fixed + 3*" << global_best.orbits.size() << " orbits)"
              << " | verified=" << (ok ? "true" : "false")
              << " | cluster_flips=" << total_cluster_flips.load()
              << " | time=" << elapsed << "s\n";
    return ok ? 0 : 2;
}
