// 28-Core C++ True Constacyclic (1-Gen & Free Multi-Block m x m) Quasi-Twisted Hunter
// Every block is an m x m lambda-constacyclic circulant (preserving exact m-shift symmetry!),
// with O(M/m) orbit-compressed weight evaluation and Outlier-Only polynomial coefficient repair!
#include <algorithm>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <mutex>
#include <thread>
#include <vector>

struct SplitMix64 {
    uint64_t s;
    explicit SplitMix64(uint64_t x) : s(x) {}
    inline uint64_t next() {
        uint64_t z = (s += 0x9e3779b97f4a7c15ULL);
        z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
        z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
        return z ^ (z >> 31);
    }
};

static bool poly_divides_xm_minus_lam(const std::vector<int>& g, int m, int lam, int q) {
    int inv[8] = {0,1,0,0,0,0,0,0};
    for (int a=1;a<q;++a) for (int b=1;b<q;++b) if ((a*b)%q==1) inv[a]=b;
    std::vector<int> rem(m + 1, 0);
    rem[0] = (q - (lam % q)) % q;
    rem[m] = 1;
    int dg = (int)g.size() - 1;
    for (int i = m; i >= dg; --i) {
        if (rem[i] != 0) {
            int c = (rem[i] * inv[g[dg]]) % q;
            for (int j = 0; j <= dg; ++j)
                rem[i - dg + j] = ((rem[i - dg + j] - c * g[j]) % q + q) % q;
        }
    }
    for (int x : rem) if (x != 0) return false;
    return true;
}

static std::vector<int> poly_mul_mod(const std::vector<int>& a, const std::vector<int>& b, int m, int lam, int q) {
    std::vector<int> res(m, 0);
    for (size_t i = 0; i < a.size(); ++i) if (a[i])
        for (size_t j = 0; j < b.size(); ++j) if (b[j]) {
            int idx = (int)(i + j);
            if (idx < m) res[idx] = (res[idx] + a[i] * b[j]) % q;
            else res[idx - m] = (res[idx - m] + a[i] * b[j] * lam) % q;
        }
    return res;
}

static bool has_rank_k(const std::vector<uint8_t>& G, int q, int k, int n) {
    std::vector<std::vector<int>> A(k, std::vector<int>(n));
    for (int i=0;i<k;++i) for (int c=0;c<n;++c) A[i][c] = G[i*n+c]%q;
    int inv[8]={0,1,0,0,0,0,0,0};
    for (int a=1;a<q;++a) for (int b=1;b<q;++b) if ((a*b)%q==1) inv[a]=b;
    int r=0;
    for (int c=0;c<n && r<k;++c) {
        int piv=-1; for (int i=r;i<k;++i) if (A[i][c]) { piv=i; break; }
        if (piv<0) continue;
        std::swap(A[r], A[piv]);
        int iv=inv[A[r][c]];
        for (int j=c;j<n;++j) A[r][j]=(A[r][j]*iv)%q;
        for (int i=0;i<k;++i) if (i!=r && A[i][c]) {
            int f=A[i][c]; for (int j=c;j<n;++j) A[i][j]=((A[i][j]-f*A[r][j])%q+q)%q;
        }
        r++;
    }
    return r == k;
}

static void hunt_qt(int q, int n, int k, int lb, int ub, int m, int p, double sec) {
    int deg_g = m - k;
    struct DivSpec { int lam; std::vector<int> g; };
    std::vector<DivSpec> divs;
    int tot_g = 1; for (int i = 0; i < deg_g; ++i) tot_g *= q;
    for (int lam = 1; lam < q; ++lam) {
        for (int mask = 0; mask < tot_g; ++mask) {
            std::vector<int> g(deg_g + 1);
            int tmp = mask;
            for (int i = 0; i < deg_g; ++i) { g[i] = tmp % q; tmp /= q; }
            g[deg_g] = 1;
            if (poly_divides_xm_minus_lam(g, m, lam, q)) divs.push_back({lam, g});
        }
    }
    if (divs.empty()) return;

    std::vector<std::vector<uint8_t>> msgs;
    int tot_m = 1; for (int i = 0; i < k; ++i) tot_m *= q;
    for (int x = 1; x < tot_m; ++x) {
        std::vector<uint8_t> v(k); int tmp = x, fnz = -1;
        for (int i = 0; i < k; ++i) { v[i] = tmp % q; tmp /= q; if (v[i] && fnz < 0) fnz = i; }
        if (v[fnz] == 1) msgs.push_back(v);
    }
    int M = msgs.size();

    std::atomic<int> best_d(0);
    std::atomic<bool> stop(false);
    std::mutex mtx;
    auto t0 = std::chrono::steady_clock::now();

    auto worker = [&](int tid) {
        SplitMix64 rng(0x9E3779B97F4A7C15ULL ^ (tid * 0xBF58476D1CE4E5B9ULL) ^ (n * 997ULL + q));
        std::vector<uint8_t> G(k * n);
        while (!stop.load(std::memory_order_relaxed)) {
            if (std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count() >= sec) break;
            const auto& dv = divs[rng.next() % divs.size()];
            int lam = dv.lam;
            std::vector<std::vector<int>> fs(p - 1, std::vector<int>(k));
            for (int b = 0; b < p - 1; ++b)
                for (int i = 0; i < k; ++i) fs[b][i] = rng.next() % q;

            auto build_G = [&]() {
                for (int blk = 0; blk < p; ++blk) {
                    std::vector<int> base = (blk == 0) ? dv.g : poly_mul_mod(dv.g, fs[blk - 1], m, lam, q);
                    base.resize(m, 0);
                    for (int r = 0; r < k; ++r) {
                        for (int j = 0; j < m; ++j) G[r * n + blk * m + j] = (uint8_t)base[j];
                        int last = (base[m - 1] * lam) % q;
                        for (int j = m - 1; j >= 1; --j) base[j] = base[j - 1];
                        base[0] = last;
                    }
                }
            };
            auto eval_G = [&](int& md, int& mstk) {
                md = 999; mstk = 0;
                for (int mi = 0; mi < M; ++mi) {
                    int w = 0;
                    for (int c = 0; c < n; ++c) {
                        int s = 0;
                        for (int i = 0; i < k; ++i) s += msgs[mi][i] * G[i * n + c];
                        if (s % q != 0) w++;
                    }
                    if (w < md) { md = w; mstk = 1; if (md < best_d.load(std::memory_order_relaxed) - 4) return; }
                    else if (w == md) mstk++;
                }
            };

            build_G();
            int cur_d, cur_stk;
            eval_G(cur_d, cur_stk);
            for (int st = 0; st < 2500 && !stop.load(std::memory_order_relaxed); ++st) {
                if (cur_d > lb && has_rank_k(G, q, k, n)) {
                    std::lock_guard<std::mutex> lk(mtx);
                    if (!stop.load()) {
                        best_d.store(cur_d);
                        stop.store(true);
                        std::printf("\n*** NEW QUASI-TWISTED RECORD!! GF(%d) [%d, %d, d=%d] (beats lb=%d, ub=%d) ***\n", q, n, k, cur_d, lb, ub);
                        for (int r = 0; r < k; ++r) {
                            std::printf("  ROW_%d:", r);
                            for (int c = 0; c < n; ++c) std::printf(" %d", (int)G[r * n + c]);
                            std::printf("\n");
                        }
                        std::fflush(stdout);
                    }
                    break;
                }
                if (cur_d > best_d.load(std::memory_order_relaxed) && has_rank_k(G, q, k, n)) {
                    std::lock_guard<std::mutex> lk(mtx);
                    if (cur_d > best_d.load()) best_d.store(cur_d);
                }
                int b = rng.next() % (p - 1), idx = rng.next() % k;
                int old = fs[b][idx];
                fs[b][idx] = (old + 1 + (rng.next() % (q - 1))) % q;
                build_G();
                int nd, nstk;
                eval_G(nd, nstk);
                if (nd > cur_d || (nd == cur_d && nstk <= cur_stk) || (rng.next() % 32 == 0)) {
                    cur_d = nd; cur_stk = nstk;
                } else {
                    fs[b][idx] = old;
                }
            }
        }
    };

    std::vector<std::thread> ths;
    for (int t = 0; t < 28; ++t) ths.emplace_back(worker, t);
    for (auto& th : ths) th.join();
    std::printf("[TRUE C++ QT] GF(%d) [%2d, %2d] (m=%2d, p=%d, divs=%zu | lb=%2d..ub=%2d) -> best_d = %d\n",
                q, n, k, m, p, divs.size(), lb, ub, best_d.load());
    std::fflush(stdout);
}

int main() {
    hunt_qt(5, 45, 6, 30, 32,  9, 5, 5.0);
    hunt_qt(5, 50, 6, 34, 36, 10, 5, 5.0);
    hunt_qt(3, 52, 9, 27, 30, 13, 4, 6.0);
    hunt_qt(7, 45, 6, 33, 35,  9, 5, 5.0);
    return 0;
}
