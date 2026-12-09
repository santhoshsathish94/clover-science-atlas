// Stage 1: Clover Coupled Software-Wave Oscillator Engine (`software_wave_oscillator_engine.cpp`)
// Tests Santhosh's Software-Wave hypothesis across 3 scales (`2x2x2` -> `3x3x3` -> `4x4x4` & `5x5x5`):
//   - Every unknown entry in (U, V, W) is a continuous coupled oscillator evolving under exact wave-interference
//     gradient + second-order damped wave momentum (x_ddot + gamma * x_dot = -grad E_brent - lambda(t) * grad V_ternary + thermal_wave).
//   - Adiabatic crystallization ramps 3-well potential V(x) = x^2 * (x^2 - 1)^2 so continuous superpositions
//     settle toward {-1, 0, +1}, snapped & verified 100% deterministically against exact integer Brent equations!

#include <algorithm>
#include <atomic>
#include <chrono>
#include <cmath>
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

struct WaveResult {
    int scale_n;
    int target_R;
    int trials;
    int exact_z_hits;
    int exact_f2_hits;
    double best_cont_max_err;
    double best_cont_rms_err;
    double elapsed_sec;
    double osc_steps_per_sec;
    std::vector<int> sample_U, sample_V, sample_W;
};

static bool verify_exact_z_brent(const int* U, const int* V, const int* W, int n, int R) {
    int nn = n * n;
    for (int ia = 0; ia < n; ++ia) {
        for (int ja = 0; ja < n; ++ja) {
            int a = ia * n + ja;
            for (int kb = 0; kb < n; ++kb) {
                for (int lb = 0; lb < n; ++lb) {
                    int b = kb * n + lb;
                    for (int ic = 0; ic < n; ++ic) {
                        for (int lc = 0; lc < n; ++lc) {
                            int c = ic * n + lc;
                            int expected = (ia == ic && lb == lc && ja == kb) ? 1 : 0;
                            long long s = 0;
                            for (int r = 0; r < R; ++r) {
                                s += (long long)U[r * nn + a] * V[r * nn + b] * W[r * nn + c];
                            }
                            if (s != expected) return false;
                        }
                    }
                }
            }
        }
    }
    return true;
}

static bool verify_exact_f2_brent(const int* U, const int* V, const int* W, int n, int R) {
    int nn = n * n;
    for (int a = 0; a < nn; ++a) {
        int ia = a / n, ja = a % n;
        for (int b = 0; b < nn; ++b) {
            int kb = b / n, lb = b % n;
            for (int c = 0; c < nn; ++c) {
                int ic = c / n, lc = c % n;
                int expected = (ia == ic && lb == lc && ja == kb) ? 1 : 0;
                int s = 0;
                for (int r = 0; r < R; ++r) {
                    s ^= ((U[r * nn + a] & 1) & (V[r * nn + b] & 1) & (W[r * nn + c] & 1));
                }
                if (s != expected) return false;
            }
        }
    }
    return true;
}

WaveResult run_wave_scale(int n, int R, int num_trials, int steps_per_trial, int num_threads) {
    int nn = n * n;
    int n_cub = nn * nn * nn;
    std::vector<double> M(n_cub, 0.0);
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j)
            for (int l = 0; l < n; ++l)
                M[(i * n + j) * nn * nn + (j * n + l) * nn + (i * n + l)] = 1.0;

    std::atomic<int> next_trial(0);
    std::atomic<int> z_hits(0);
    std::atomic<int> f2_hits(0);
    std::mutex best_mtx;
    double best_max_e = 1e9, best_rms_e = 1e9;
    std::vector<int> winU, winV, winW;

    auto t0 = std::chrono::steady_clock::now();

    auto worker = [&](int tid) {
        std::mt19937_64 rng(0x5AFE0000ULL + tid * 99991ULL);
        std::normal_distribution<double> norm(0.0, 1.0);

        std::vector<double> U(R * nn), V(R * nn), W(R * nn);
        std::vector<double> vU(R * nn, 0.0), vV(R * nn, 0.0), vW(R * nn, 0.0);
        std::vector<double> gU(R * nn), gV(R * nn), gW(R * nn);
        std::vector<double> E(n_cub);
        std::vector<int> iU(R * nn), iV(R * nn), iW(R * nn);

        while (true) {
            int tr = next_trial.fetch_add(1);
            if (tr >= num_trials) break;

            double init_sd = 0.55 / std::sqrt((double)n);
            for (int q = 0; q < R * nn; ++q) {
                U[q] = init_sd * norm(rng);
                V[q] = init_sd * norm(rng);
                W[q] = init_sd * norm(rng);
                vU[q] = vV[q] = vW[q] = 0.0;
            }

            bool solved_this = false;
            for (int step = 0; step < steps_per_trial; ++step) {
                double prog = (double)step / (double)steps_per_trial;
                // Adiabatic wave schedule: pure interference first (0..65%), then 3-well {-1,0,+1} crystallization (65..100%)
                double lam_tern = (prog < 0.65) ? 0.0 : 0.18 * ((prog - 0.65) / 0.35);
                double lr = (prog < 0.80) ? 0.028 : 0.012;
                double mom = 0.86;
                double noise_amp = (prog < 0.50) ? 0.004 * (1.0 - 2.0 * prog) : 0.0;

                // Residual tensor E[a,b,c] = sum_r U[r,a]*V[r,b]*W[r,c] - M[a,b,c]
                std::copy(M.begin(), M.end(), E.begin());
                for (double& x : E) x = -x;

                for (int r = 0; r < R; ++r) {
                    const double* ur = &U[r * nn];
                    const double* vr = &V[r * nn];
                    const double* wr = &W[r * nn];
                    for (int a = 0; a < nn; ++a) {
                        double ua = ur[a];
                        if (std::abs(ua) < 1e-12) continue;
                        for (int b = 0; b < nn; ++b) {
                            double uavb = ua * vr[b];
                            double* dst = &E[(a * nn + b) * nn];
                            for (int c = 0; c < nn; ++c) {
                                dst[c] += uavb * wr[c];
                            }
                        }
                    }
                }

                // Analytic wave-interference gradients
                std::fill(gU.begin(), gU.end(), 0.0);
                std::fill(gV.begin(), gV.end(), 0.0);
                std::fill(gW.begin(), gW.end(), 0.0);

                for (int r = 0; r < R; ++r) {
                    const double* ur = &U[r * nn];
                    const double* vr = &V[r * nn];
                    const double* wr = &W[r * nn];
                    double* gur = &gU[r * nn];
                    double* gvr = &gV[r * nn];
                    double* gwr = &gW[r * nn];

                    for (int a = 0; a < nn; ++a) {
                        double ua = ur[a];
                        double sum_u = 0.0;
                        for (int b = 0; b < nn; ++b) {
                            double vb = vr[b];
                            const double* erow = &E[(a * nn + b) * nn];
                            double dot_ew = 0.0;
                            for (int c = 0; c < nn; ++c) {
                                double e_abc = erow[c];
                                dot_ew += e_abc * wr[c];
                                gwr[c] += e_abc * ua * vb;
                            }
                            sum_u += dot_ew * vb;
                            gvr[b] += dot_ew * ua;
                        }
                        gur[a] += sum_u;
                    }
                }

                // Update damped coupled oscillators + 3-well crystal potential d/dx [x^2 (x^2 - 1)^2] = 2x(x^2-1)(3x^2-1)
                auto step_osc = [&](std::vector<double>& X, std::vector<double>& vX, const std::vector<double>& gX) {
                    for (int q = 0; q < R * nn; ++q) {
                        double x = X[q];
                        double g = gX[q];
                        if (lam_tern > 0.0) {
                            double x2 = x * x;
                            g += lam_tern * 2.0 * x * (x2 - 1.0) * (3.0 * x2 - 1.0);
                        }
                        if (noise_amp > 0.0) g += noise_amp * norm(rng);
                        // Clip gradient to prevent cubic blowup
                        if (g > 4.0) g = 4.0;
                        if (g < -4.0) g = -4.0;
                        vX[q] = mom * vX[q] - lr * g;
                        X[q] += vX[q];
                        if (X[q] > 2.5) X[q] = 2.5;
                        if (X[q] < -2.5) X[q] = -2.5;
                    }
                };
                step_osc(U, vU, gU);
                step_osc(V, vV, gV);
                step_osc(W, vW, gW);

                if ((step & 127) == 127 || step + 1 == steps_per_trial) {
                    for (int q = 0; q < R * nn; ++q) {
                        iU[q] = (int)std::llround(U[q]);
                        iV[q] = (int)std::llround(V[q]);
                        iW[q] = (int)std::llround(W[q]);
                    }
                    if (verify_exact_z_brent(iU.data(), iV.data(), iW.data(), n, R)) {
                        z_hits.fetch_add(1);
                        f2_hits.fetch_add(1);
                        std::lock_guard<std::mutex> lk(best_mtx);
                        best_max_e = 0.0; best_rms_e = 0.0;
                        if (winU.empty()) { winU = iU; winV = iV; winW = iW; }
                        solved_this = true;
                        break;
                    }
                }
            }

            if (!solved_this) {
                double sq = 0.0, mx = 0.0;
                for (int i = 0; i < n_cub; ++i) {
                    double a = std::abs(E[i]);
                    sq += a * a;
                    if (a > mx) mx = a;
                }
                double rms = std::sqrt(sq / n_cub);
                if (verify_exact_f2_brent(iU.data(), iV.data(), iW.data(), n, R)) {
                    f2_hits.fetch_add(1);
                }
                std::lock_guard<std::mutex> lk(best_mtx);
                if (rms < best_rms_e) {
                    best_rms_e = rms;
                    best_max_e = mx;
                }
            }
        }
    };

    std::vector<std::thread> pool;
    for (int t = 0; t < num_threads; ++t) pool.emplace_back(worker, t);
    for (auto& th : pool) th.join();

    double elapsed = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    double tot_steps = (double)num_trials * steps_per_trial;
    return {n, R, num_trials, z_hits.load(), f2_hits.load(), best_max_e, best_rms_e, elapsed, tot_steps / std::max(1e-6, elapsed), winU, winV, winW};
}

int main() {
    int th = 28;
    std::cout << "=== STAGE 1: COUPLED SOFTWARE-WAVE OSCILLATORS ACROSS 3 SCALES (28 THREADS) ===\n";
    auto r2 = run_wave_scale(2, 7,  64, 1800, th);
    std::cout << "[SCALE 1: 2x2x2 R=7 ] Z_hits=" << r2.exact_z_hits << "/" << r2.trials
              << " | F2_hits=" << r2.exact_f2_hits << "/" << r2.trials
              << " | best_rms=" << r2.best_cont_rms_err << " (max=" << r2.best_cont_max_err << ")"
              << " | speed=" << (uint64_t)r2.osc_steps_per_sec << " osc_steps/s | time=" << r2.elapsed_sec << "s\n";

    auto r3 = run_wave_scale(3, 23, 64, 5000, th);
    std::cout << "[SCALE 2: 3x3x3 R=23] Z_hits=" << r3.exact_z_hits << "/" << r3.trials
              << " | F2_hits=" << r3.exact_f2_hits << "/" << r3.trials
              << " | best_rms=" << r3.best_cont_rms_err << " (max=" << r3.best_cont_max_err << ")"
              << " | speed=" << (uint64_t)r3.osc_steps_per_sec << " osc_steps/s | time=" << r3.elapsed_sec << "s\n";

    auto r3_br = run_wave_scale(3, 20, 28, 4000, th);
    std::cout << "[SCALE 2B: 3x3x3 R=20 BORDER-RANK] Z_hits=" << r3_br.exact_z_hits << "/" << r3_br.trials
              << " | best_rms=" << r3_br.best_cont_rms_err << " (max=" << r3_br.best_cont_max_err << ")"
              << " | time=" << r3_br.elapsed_sec << "s\n";

    auto r4 = run_wave_scale(4, 48, 28, 3500, th);
    std::cout << "[SCALE 3A: 4x4x4 R=48] Z_hits=" << r4.exact_z_hits << "/" << r4.trials
              << " | F2_hits=" << r4.exact_f2_hits << "/" << r4.trials
              << " | best_rms=" << r4.best_cont_rms_err << " (max=" << r4.best_cont_max_err << ")"
              << " | speed=" << (uint64_t)r4.osc_steps_per_sec << " osc_steps/s | time=" << r4.elapsed_sec << "s\n";

    auto r5 = run_wave_scale(5, 93, 14, 1500, th);
    std::cout << "[SCALE 3B: 5x5x5 R=93] Z_hits=" << r5.exact_z_hits << "/" << r5.trials
              << " | F2_hits=" << r5.exact_f2_hits << "/" << r5.trials
              << " | best_rms=" << r5.best_cont_rms_err << " (max=" << r5.best_cont_max_err << ")"
              << " | speed=" << (uint64_t)r5.osc_steps_per_sec << " osc_steps/s | time=" << r5.elapsed_sec << "s\n";
    return 0;
}
