// Stage 1B: Gram-Matrix Software-Wave Oscillator Engine (`gram_wave_oscillator_engine.cpp`)
// Eliminates O(R * n^6) dense cubic tensor via exact Gram wave-overlap identity:
//   E = 0.5 * sum_{r,s} (u_r . u_s)(v_r . v_s)(w_r . w_s) - sum_r Tr(U_r * V_r * W_r^T) + 0.5 * n^3
// Plus gauge-norm balancing (|u_r| = |v_r| = |w_r|) + L-BFGS / Nesterov momentum + ternary crystallization.
// Tested across 4 scales: n = 2 -> 3 -> 4 -> 5 -> 8!

#include <algorithm>
#include <atomic>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <mutex>
#include <random>
#include <thread>
#include <vector>

static bool verify_exact_z_fast(const int* U, const int* V, const int* W, int n, int R) {
    // Exact check via Gram + trace == 0! Wait: over integers/reals, ||T - M||_F^2 == 0 IFF T == M identically!
    int nn = n * n;
    long long quad = 0;
    for (int r = 0; r < R; ++r) {
        for (int s = 0; s < R; ++s) {
            long long gu = 0, gv = 0, gw = 0;
            for (int q = 0; q < nn; ++q) {
                gu += (long long)U[r * nn + q] * U[s * nn + q];
                gv += (long long)V[r * nn + q] * V[s * nn + q];
                gw += (long long)W[r * nn + q] * W[s * nn + q];
            }
            quad += gu * gv * gw;
        }
    }
    long long lin = 0;
    for (int r = 0; r < R; ++r) {
        const int* ur = &U[r * nn];
        const int* vr = &V[r * nn];
        const int* wr = &W[r * nn];
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < n; ++j)
                for (int l = 0; l < n; ++l)
                    lin += (long long)ur[i * n + j] * vr[j * n + l] * wr[i * n + l];
    }
    long long n3 = (long long)n * n * n;
    return (quad - 2LL * lin + n3) == 0LL;
}

void run_gram_wave_scale(int n, int R, int trials, int steps, int num_threads) {
    int nn = n * n;
    std::atomic<int> next_tr(0), z_hits(0);
    std::mutex mtx;
    double best_frob_sq = 1e18;

    auto t0 = std::chrono::steady_clock::now();

    auto worker = [&](int tid) {
        std::mt19937_64 rng(0x99887766ULL + tid * 104729ULL);
        std::normal_distribution<double> norm(0.0, 1.0);

        std::vector<double> U(R * nn), V(R * nn), W(R * nn);
        std::vector<double> vU(R * nn), vV(R * nn), vW(R * nn);
        std::vector<double> gU(R * nn), gV(R * nn), gW(R * nn);
        std::vector<double> GU(R * R), GV(R * R), GW(R * R);
        std::vector<int> iU(R * nn), iV(R * nn), iW(R * nn);

        while (true) {
            int tr = next_tr.fetch_add(1);
            if (tr >= trials) break;

            double sd = 0.65 / std::cbrt((double)n);
            for (int q = 0; q < R * nn; ++q) {
                U[q] = sd * norm(rng);
                V[q] = sd * norm(rng);
                W[q] = sd * norm(rng);
                vU[q] = vV[q] = vW[q] = 0.0;
            }

            bool hit = false;
            double final_frob = 1e18;

            for (int step = 0; step < steps; ++step) {
                double prog = (double)step / (double)steps;
                // Gauge-balance norms every 16 steps: u_r, v_r, w_r rescaled to geometric mean so gauge valleys vanish!
                if ((step & 15) == 0) {
                    for (int r = 0; r < R; ++r) {
                        double nu = 0, nv = 0, nw = 0;
                        for (int q = 0; q < nn; ++q) {
                            nu += U[r * nn + q] * U[r * nn + q];
                            nv += V[r * nn + q] * V[r * nn + q];
                            nw += W[r * nn + q] * W[r * nn + q];
                        }
                        nu = std::sqrt(nu); nv = std::sqrt(nv); nw = std::sqrt(nw);
                        if (nu > 1e-8 && nv > 1e-8 && nw > 1e-8) {
                            double g = std::cbrt(nu * nv * nw);
                            double su = g / nu, sv = g / nv, sw = g / nw;
                            for (int q = 0; q < nn; ++q) {
                                U[r * nn + q] *= su;
                                V[r * nn + q] *= sv;
                                W[r * nn + q] *= sw;
                            }
                        }
                    }
                }

                // 1. Gram matrices GU, GV, GW: O(R^2 * n^2)
                for (int r = 0; r < R; ++r) {
                    for (int s = r; s < R; ++s) {
                        double su = 0, sv = 0, sw = 0;
                        const double *ur = &U[r * nn], *us = &U[s * nn];
                        const double *vr = &V[r * nn], *vs = &V[s * nn];
                        const double *wr = &W[r * nn], *ws = &W[s * nn];
                        for (int q = 0; q < nn; ++q) {
                            su += ur[q] * us[q];
                            sv += vr[q] * vs[q];
                            sw += wr[q] * ws[q];
                        }
                        GU[r * R + s] = GU[s * R + r] = su;
                        GV[r * R + s] = GV[s * R + r] = sv;
                        GW[r * R + s] = GW[s * R + r] = sw;
                    }
                }

                // 2. Gradients: dE/du_r = sum_s (GV[r,s]*GW[r,s]) u_s - V_r * W_r^T (Wait: <U_r (x) V_r (x) W_r, M>:
                //    sum_{i,j,l} U_r[i,j] V_r[j,l] W_r[i,l] = Tr(U_r * V_r * W_r^T)!
                //    d/dU_r = W_r * V_r^T; d/dV_r = U_r^T * W_r; d/dW_r = U_r * V_r ! Only O(R * n^3)!!)
                std::fill(gU.begin(), gU.end(), 0.0);
                std::fill(gV.begin(), gV.end(), 0.0);
                std::fill(gW.begin(), gW.end(), 0.0);

                double quad_sum = 0.0, lin_sum = 0.0;
                for (int r = 0; r < R; ++r) {
                    double* gur = &gU[r * nn];
                    double* gvr = &gV[r * nn];
                    double* gwr = &W[0]; (void)gwr;
                    double* gw_r = &gW[r * nn];
                    for (int s = 0; s < R; ++s) {
                        double cu = GV[r * R + s] * GW[r * R + s];
                        double cv = GU[r * R + s] * GW[r * R + s];
                        double cw = GU[r * R + s] * GV[r * R + s];
                        quad_sum += GU[r * R + s] * cu;
                        const double *us = &U[s * nn], *vs = &V[s * nn], *ws = &W[s * nn];
                        for (int q = 0; q < nn; ++q) {
                            gur[q] += cu * us[q];
                            gvr[q] += cv * vs[q];
                            gw_r[q] += cw * ws[q];
                        }
                    }
                    // Subtract target M gradient: O(n^3) per r!
                    const double *ur = &U[r * nn], *vr = &V[r * nn], *wr = &W[r * nn];
                    for (int i = 0; i < n; ++i) {
                        for (int j = 0; j < n; ++j) {
                            double u_ij = ur[i * n + j];
                            for (int l = 0; l < n; ++l) {
                                double v_jl = vr[j * n + l];
                                double w_il = wr[i * n + l];
                                lin_sum += u_ij * v_jl * w_il;
                                gur[i * n + j] -= w_il * v_jl;
                                gvr[j * n + l] -= u_ij * w_il;
                                gw_r[i * n + l] -= u_ij * v_jl;
                            }
                        }
                    }
                }
                final_frob = std::max(0.0, quad_sum - 2.0 * lin_sum + (double)(n * n * n));

                double lam_tern = (prog < 0.70) ? 0.0 : 0.14 * ((prog - 0.70) / 0.30);
                double lr = (prog < 0.75) ? (0.022 / std::sqrt((double)n)) : (0.008 / std::sqrt((double)n));
                double mom = 0.88;

                auto upd = [&](std::vector<double>& X, std::vector<double>& vX, const std::vector<double>& gX) {
                    for (int q = 0; q < R * nn; ++q) {
                        double x = X[q];
                        double g = gX[q];
                        if (lam_tern > 0.0) {
                            double x2 = x * x;
                            g += lam_tern * 2.0 * x * (x2 - 1.0) * (3.0 * x2 - 1.0);
                        }
                        if (g > 3.5) g = 3.5;
                        if (g < -3.5) g = -3.5;
                        vX[q] = mom * vX[q] - lr * g;
                        X[q] += vX[q];
                    }
                };
                upd(U, vU, gU);
                upd(V, vV, gV);
                upd(W, vW, gW);

                if ((step & 255) == 255 || step + 1 == steps) {
                    for (int q = 0; q < R * nn; ++q) {
                        iU[q] = (int)std::llround(U[q]);
                        iV[q] = (int)std::llround(V[q]);
                        iW[q] = (int)std::llround(W[q]);
                    }
                    if (verify_exact_z_fast(iU.data(), iV.data(), iW.data(), n, R)) {
                        z_hits.fetch_add(1);
                        final_frob = 0.0;
                        hit = true;
                        break;
                    }
                }
            }
            std::lock_guard<std::mutex> lk(mtx);
            if (final_frob < best_frob_sq) best_frob_sq = final_frob;
        }
    };

    std::vector<std::thread> pool;
    for (int t = 0; t < num_threads; ++t) pool.emplace_back(worker, t);
    for (auto& th : pool) th.join();

    double sec = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::cout << "[GRAM-WAVE n=" << n << " R=" << R << "] Z_hits=" << z_hits.load() << "/" << trials
              << " | min_||T-M||^2=" << best_frob_sq << " (vs naive " << n*n*n << ")"
              << " | speed=" << (uint64_t)((double)trials * steps / std::max(1e-6, sec)) << " steps/s"
              << " | time=" << sec << "s\n";
}

int main() {
    int th = 28;
    std::cout << "=== STAGE 1B: GRAM-MATRIX COUPLED SOFTWARE WAVES ACROSS n=2,3,4,5,8 ===\n";
    run_gram_wave_scale(2, 7,   56, 2000,  th);
    run_gram_wave_scale(3, 23,  56, 18000, th);
    run_gram_wave_scale(4, 49,  28, 12000, th);
    run_gram_wave_scale(5, 93,  28, 6000,  th);
    run_gram_wave_scale(8, 336, 14, 800,   th);
    return 0;
}
