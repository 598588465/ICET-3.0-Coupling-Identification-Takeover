"""
ICET 3.0 | Stage 1 Reproducible Simulation Suite (v2.5 Final Release)
Author: Li Sheng (李晟), Independent Researcher, Shenzhen, China (2026)
AI Technical & Verification Assistance (Disclosed per Journal Guidelines):
  Antigravity (Google DeepMind) and OpenAI Codex, under author direction and approval.

Run:
  python -B -m unittest -v
  python -B icet_simulation.py

Key v2.5 methodological & transparency upgrades (incorporating full v2.4 pre-submission audit):
  1. Experiment B1:
     - Verifies identical 353 ms first delayed unilateral kick response for BOTH alpha=1.6
       and linear alpha=0.0 (validating transmission delay/weight, NOT distinguishing nonlinearity).
     - Adds 1,000-pair sparse binary action-sign ROC-AUC benchmark at [1, 5, 20, 100, 2000]
       timepoints (5,000 paired bootstrap resamples), quantifying when input conflict improves
       coupling discrimination under sparse behavioral sampling.
  2. Experiment D1:
     - Retains hidden random Module B polarities p_B and linear readout projection
       w_read = (W_BA @ p_A) / (N * 0.00095) with multiplicative pair-based STDP
       (Bi & Poo 1998; Gütig et al. 2003, mu=1; same-bin zero-lag pairs omitted).
     - Explicitly logs BOTH per-neuron RMS norm (~1.117) and vector L2 norm (~15.79).
     - Transparently includes 20 ms windowed spike-count covariance (RateCov_2ms) and
       sign (RateSign_2ms) comparators alongside Frozen_2ms and Frozen_Rescaled_2ms,
       demonstrating that while scalar rescaling of frozen random weights fails, rate-covariance
       alignment can also solve this task (so fine spike-timing specificity is NOT isolated here).
     - Plots single-delay comparators strictly as single points at 2 ms in Figure 3A.
  3. Experiment H3:
     - Adds matched linear control (alpha=0) on the exact confirmation batch (D=0.75, n=40)
       with 10,000 paired bootstrap resamples.
  4. Reproducibility Manifest:
     - Writes SHA-256 checksums for all 6 generated outputs to results/manifest_sha256.json.
"""
import hashlib
import json
import os
import platform
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import scipy
from scipy import optimize, stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

MASTER_SEED = 20261215
BASE_DIR = Path(__file__).resolve().parent
RES_DIR = BASE_DIR / "results"
FIG_DIR = BASE_DIR / "figures"
ALPHA_DEF, BETA_DEF = 1.6, 1.4
B_CRIT_DEF = (ALPHA_DEF * BETA_DEF - 1.0) / 2.0  # Frozen-adaptation, zero-delay slope
TAU_M, TAU_A, C_ADAPT = 0.020, 0.400, 0.28


def _steps(seconds, dt):
    count = round(seconds / dt)
    if count < 0 or not np.isclose(count * dt, seconds, atol=1e-12, rtol=0):
        raise ValueError("Time must be a nonnegative integer multiple of dt.")
    return count


def simulate_dual_circuit(
    w_eff: float, d_ext: float, sigma_eta: float = 0.14, tau_delay: float = 0.002,
    alpha: float = ALPHA_DEF, beta: float = BETA_DEF, n_trials: int = 24,
    T_total: float = 2.4, dt: float = 0.001, seed: int = 0, pert_eps: float = 0.0,
    pert_window=(0.35, 0.45), *, diagnostics=True, identical_start=False,
    kick=None, return_trace=False, return_mismatch=False, crossing_width=0.60,
):
    """Explicit Euler-Maruyama. Constant prehistory, independent Wiener increments."""
    if dt <= 0 or n_trials < 1 or sigma_eta < 0 or crossing_width <= 0:
        raise ValueError("Require dt, n_trials, crossing_width > 0 and sigma_eta >= 0.")
    steps = _steps(T_total, dt)
    burn = _steps(0.2, dt)
    delay = _steps(tau_delay, dt)
    if steps <= burn:
        raise ValueError("T_total must exceed 0.2 s.")
    p_start, p_end = (_steps(t, dt) for t in pert_window)
    if p_end < p_start:
        raise ValueError("Invalid perturbation interval.")
    kick_step = _steps(kick[0], dt) if kick is not None else -1
    if kick_step >= steps:
        raise ValueError("Kick time must precede T_total.")
    rng = np.random.default_rng(seed)
    u = rng.normal(0, 0.05, size=(2, n_trials))
    if identical_start:
        u[1] = u[0]
    a = np.zeros_like(u)
    history = np.repeat(u[None], delay + 1, axis=0)
    t = np.arange(steps) * dt
    common = 0.65 * np.sin(2 * np.pi * 1.25 * t)
    conflict = 0.9 * np.sign(np.cos(2 * np.pi * 0.625 * t + 0.3))
    direction = np.array([[1.0], [-1.0]])
    h_m, h_a = dt / TAU_M, dt / TAU_A
    noise_scale = sigma_eta * np.sqrt(h_m)
    sums = np.zeros((4, n_trials))
    if return_trace:
        trace = np.empty((steps + 1, 2, n_trials))
    if return_mismatch:
        mismatch = np.empty((steps - burn, n_trials), dtype=np.uint8)
    if diagnostics:
        du = np.broadcast_to(direction / np.sqrt(2 * (delay + 1)), u.shape).copy()
        da = np.zeros_like(du)
        du_hist = np.repeat(du[None], delay + 1, axis=0)
        log_growth = np.zeros(n_trials)
        slope_sum = np.zeros(n_trials)
        visits = np.zeros(n_trials, dtype=int)
        period = max(1, round(0.020 / dt))

    for k in range(steps):
        if k == kick_step:
            u[0] += kick[1]
        if return_trace:
            trace[k] = u
        now = k % (delay + 1)
        lag = (k - delay) % (delay + 1)
        history[now] = u
        bias = pert_eps if p_start <= k < p_end else 0.0
        drive = common[k] + direction * (d_ext * conflict[k] + bias)
        nonlinearity = np.tanh(beta * u)
        f = -u + alpha * nonlinearity - C_ADAPT * a + drive + w_eff * (history[lag, ::-1] - u)
        if diagnostics:
            du_hist[now] = du
            local = alpha * beta * (1 - nonlinearity ** 2) - 1
            df = (local - w_eff) * du - C_ADAPT * da + w_eff * du_hist[lag, ::-1]
            du, da = du + h_m * df, da + h_a * (du - da)
            end = k + 1
            if end % period == 0 or end == burn or end == steps:
                du_hist[lag] = 0
                norm = np.sqrt((du ** 2 + da ** 2).sum(axis=0) + (du_hist ** 2).sum(axis=(0, 1)))
                if np.any(norm <= 0) or not np.isfinite(norm).all():
                    raise FloatingPointError("Invalid tangent norm.")
                if end > burn:
                    log_growth += np.log(norm)
                du /= norm
                da /= norm
                du_hist /= norm
        a += h_a * (u - a)
        u += h_m * f + noise_scale * rng.standard_normal(u.shape)
        if k >= burn:
            sums[:2] += u ** 2
            sums[2] += (u[0] - u[1]) ** 2
            mm = (np.sign(u[0]) != np.sign(u[1]))
            sums[3] += mm
            if return_mismatch:
                mismatch[k - burn] = mm.astype(np.uint8)
            if diagnostics:
                midpoint = (u[0] + u[1]) / 2
                inside = np.abs(midpoint) < crossing_width
                slope = (alpha * beta * (1 - np.tanh(beta * midpoint) ** 2) - 1 - 2 * w_eff) / TAU_M
                slope_sum += np.where(inside, slope, 0)
                visits += inside

    sums /= steps - burn
    scale = np.sqrt(sums[0]) + np.sqrt(sums[1])
    ratio = np.divide(np.sqrt(sums[2]), scale, out=np.zeros_like(scale), where=scale > 0)
    result = {"R_sync": np.exp(-1.35 * ratio), "P_split": sums[3]}
    if diagnostics:
        result["lambda_benettin"] = log_growth / ((steps - burn) * dt)
        result["lambda_cross"] = np.divide(slope_sum, visits, out=np.full(n_trials, np.nan), where=visits > 0)
        result["cross_count"] = visits
    if return_trace:
        trace[-1] = u
        result["trace"] = trace
    if return_mismatch:
        result["mismatch"] = mismatch
    return result


def origin_stability():
    """Transverse homogeneous origin only; cross-checked against Euler spectral radius."""
    h = ALPHA_DEF * BETA_DEF - 1
    tau = 0.002

    def residual(params):
        b, omega = params
        s = 1j * omega
        value = (TAU_M * s - h + b + b * np.exp(-s * tau)) * (1 + TAU_A * s) + C_ADAPT
        return [value.real, value.imag]

    sol = optimize.root(residual, [0.595, 5.4], tol=1e-11)
    if not sol.success or np.linalg.norm(residual(sol.x)) > 1e-9:
        raise ArithmeticError("The imaginary-root search did not converge.")

    def radius(b, dt):
        d = _steps(tau, dt)
        matrix = np.zeros((d + 2, d + 2))
        matrix[0, 0] = 1 + dt / TAU_M * (h - b)
        matrix[0, d] -= dt / TAU_M * b
        matrix[0, -1] = -dt / TAU_M * C_ADAPT
        matrix[1:d + 1, :d] = np.eye(d)
        matrix[-1, 0] = dt / TAU_A
        matrix[-1, -1] = 1 - dt / TAU_A
        return max(abs(np.linalg.eigvals(matrix)))

    crossings = []
    for dt in [0.001, 0.0005, 0.00025]:
        b = optimize.brentq(lambda w: radius(w, dt) - 1, 0.55, 0.65)
        crossings.append({"dt_s": dt, "B": b, "radius": float(radius(b, dt))})
    return {
        "frozen_B": B_CRIT_DEF,
        "zero_delay_adaptive_B": (h - min(C_ADAPT, TAU_M / TAU_A)) / 2,
        "delay_s": tau,
        "candidate_B": float(sol.x[0]),
        "omega_rad_s": float(sol.x[1]),
        "residual_norm": float(np.linalg.norm(residual(sol.x))),
        "euler_crossings": crossings,
    }


def first_downcrossing(grid, values, level):
    for i, value in enumerate(values):
        if value is None or not np.isfinite(value):
            return {"value": None, "status": "missing"}
        if value <= level:
            if i == 0:
                return {"value": None, "status": "at_or_below_start", "bound": float(grid[0])}
            frac = (level - values[i - 1]) / (value - values[i - 1])
            point = grid[i - 1] + frac * (grid[i] - grid[i - 1])
            return {"value": float(point), "status": "crossed", "bracket": [float(grid[i - 1]), float(grid[i])]}
    return {"value": None, "status": "above_scan", "bound": float(grid[-1])}


def _rows(grid, d_ext, trials, **params):
    out = simulate_dual_circuit(np.repeat(grid, trials), d_ext, n_trials=len(grid) * trials, **params)
    return {k: v.reshape(len(grid), trials) for k, v in out.items()}


def _valid_mean(row):
    valid = row[np.isfinite(row)]
    return float(valid.mean()) if valid.size else None


def _t_half(values):
    return float(stats.t.ppf(0.975, len(values) - 1) * np.std(values, ddof=1) / np.sqrt(len(values)))


def _intervention_checks(alpha=ALPHA_DEF):
    """First delayed unilateral response at 353 ms is B * 0.05 * dt / tau_m for ANY alpha."""
    rows = []
    for b in (0.0, 0.25, 0.62, 1.20):
        args = dict(w_eff=b, d_ext=0, alpha=alpha, n_trials=30, T_total=0.7, seed=MASTER_SEED + 8800,
                    diagnostics=False, return_trace=True)
        base = simulate_dual_circuit(**args)["trace"]
        kicked = simulate_dual_circuit(**args, kick=(0.35, 0.05))["trace"]
        change = kicked[:, 1] - base[:, 1]
        expected = b * 0.05 * 0.001 / TAU_M
        if np.any(change[:353]) or (b == 0 and np.any(change)) or not np.allclose(change[353], expected, atol=1e-13, rtol=0):
            raise ArithmeticError(f"One-sided delayed response check failed for alpha={alpha}, B={b}.")
        rows.append({
            "alpha": float(alpha), "B": b, "expected": expected,
            "observed_mean": float(change[353].mean()),
            "max_abs_error": float(np.max(abs(change[353] - expected))),
            "max_abs_entire_trace": float(abs(change).max()),
        })
    return rows


def _auc_higher_is_weak(weak_scores, strong_scores):
    """Mann-Whitney AUC for ranking disconnected (higher mismatch) above strongly coupled."""
    w = np.asarray(weak_scores, dtype=float)
    s = np.asarray(strong_scores, dtype=float)
    combined = np.concatenate([w, s])
    ranks = stats.rankdata(combined)
    n1, n2 = len(w), len(s)
    u = ranks[:n1].sum() - n1 * (n1 + 1) / 2.0
    return float(u / (n1 * n2))


def sparse_action_auc(n_pairs=1000, n_boot=5000, seed=MASTER_SEED + 88500):
    """Binary action-sign observer AUC across sampling densities (B=0 vs B=1.2, sigma=0.14)."""
    counts = [1, 5, 20, 100, 2000]
    rng_s = np.random.default_rng(seed + 1)
    # Per-trial nested random timepoint indices (without replacement) shared across conditions
    max_k = 100
    sample_idx = np.array([rng_s.choice(2000, size=max_k, replace=False) for _ in range(n_pairs)])
    trial_arange = np.arange(n_pairs)[:, None]

    rng_b = np.random.default_rng(seed + 2)
    boot_idx = rng_b.integers(n_pairs, size=(n_boot, n_pairs))

    out = {"n_pairs": n_pairs, "n_boot": n_boot, "seed": seed, "counts": counts, "models": {}}
    for label, alpha in (("nonlinear", ALPHA_DEF), ("linear", 0.0)):
        mm = {}
        for d_key, d_val in (("D0", 0.0), ("D035", 0.35)):
            mm[d_key] = {}
            for b_key, b_val in (("B0", 0.0), ("B12", 1.2)):
                res = simulate_dual_circuit(
                    b_val, d_val, sigma_eta=0.14, alpha=alpha, n_trials=n_pairs,
                    T_total=2.2, seed=seed, diagnostics=False, return_mismatch=True,
                )
                mm[d_key][b_key] = res["mismatch"]  # shape (2000, n_pairs)

        rows = []
        for k in counts:
            scores = {}
            for d_key in ("D0", "D035"):
                scores[d_key] = {}
                for b_key in ("B0", "B12"):
                    mat = mm[d_key][b_key]
                    if k == 2000:
                        scores[d_key][b_key] = mat.mean(axis=0)
                    else:
                        idx = sample_idx[:, :k]
                        scores[d_key][b_key] = mat[idx.T, trial_arange.T].mean(axis=0)
            auc0 = _auc_higher_is_weak(scores["D0"]["B0"], scores["D0"]["B12"])
            auc35 = _auc_higher_is_weak(scores["D035"]["B0"], scores["D035"]["B12"])
            gain = auc35 - auc0
            # Fast paired bootstrap of AUC gain
            gains_b = np.empty(n_boot, dtype=float)
            s0_w, s0_s = scores["D0"]["B0"], scores["D0"]["B12"]
            s35_w, s35_s = scores["D035"]["B0"], scores["D035"]["B12"]
            for bi in range(n_boot):
                ix = boot_idx[bi]
                gains_b[bi] = _auc_higher_is_weak(s35_w[ix], s35_s[ix]) - _auc_higher_is_weak(s0_w[ix], s0_s[ix])
            ci = np.quantile(gains_b, [0.025, 0.975]).tolist()
            rows.append({
                "k": k, "auc_D0": auc0, "auc_D035": auc35,
                "auc_gain": gain, "auc_gain_ci95": ci,
            })
        out["models"][label] = rows
    return out


def incremental_responses(b, alpha, n_trials=30, seed=MASTER_SEED + 5000):
    def state_difference(dose):
        out = simulate_dual_circuit(
            b, dose, alpha=alpha, n_trials=n_trials, seed=seed, T_total=2.2,
            diagnostics=False, return_trace=True,
        )
        u = out["trace"][201:]
        return u[:, 0] - u[:, 1]

    baseline = state_difference(0)
    low = (state_difference(0.05) - baseline) / 0.05
    high = (state_difference(0.35) - baseline) / 0.35
    k_low = np.sqrt(np.mean(low ** 2, axis=0))
    k_high = np.sqrt(np.mean(high ** 2, axis=0))
    difference = k_high - k_low
    mean = float(difference.mean())
    half_width = _t_half(difference)
    return {
        "K_005_mean": float(k_low.mean()), "K_035_mean": float(k_high.mean()),
        "K_005_raw": k_low.tolist(), "K_035_raw": k_high.tolist(),
        "K_change": mean, "K_change_ci95": [mean - half_width, mean + half_width],
        "max_normalized_trace_gap": float(np.max(np.abs(low - high))),
    }


def matched_control(ds, nonlinear_curves):
    results = {"seed": MASTER_SEED + 5000, "n_trials": 30, "rows": {}}
    linear_r = {}
    for b in (0.0, 0.25, 0.62, 1.2):
        raw = [simulate_dual_circuit(
            b, d, alpha=0, n_trials=30, T_total=2.2, seed=results["seed"], diagnostics=False,
        ) for d in ds]
        scores = np.stack([r["R_sync"] for r in raw])
        linear_r[b] = scores
        means = scores.mean(axis=1)
        linear = incremental_responses(b, 0)
        if linear["max_normalized_trace_gap"] > 1e-11:
            raise ArithmeticError("The paired linear response violated superposition.")
        results["rows"][str(b)] = {
            "linear_R_raw": scores.tolist(), "linear_R_mean": means.tolist(),
            "linear_P_raw": [r["P_split"].tolist() for r in raw],
            "linear_cut": first_downcrossing(ds, means, 0.70),
            "full_cut": nonlinear_curves[str(b)]["crossings"]["0.7"],
            "linear": linear, "full": incremental_responses(b, ALPHA_DEF),
        }
    gap = linear_r[1.2] - linear_r[0.0]
    change = gap[7] - gap[0]
    mean = float(change.mean())
    half_width = _t_half(change)
    results["linear_probe_gap_change"] = mean
    results["linear_probe_gap_change_ci95"] = [mean - half_width, mean + half_width]
    return results


def run_experiment_b1():
    print("[1/3] Running dual decision model, stability, linear control & sparse AUC checks...", flush=True)
    b_vals = np.linspace(0, 1.5, 25)
    d_vals = np.linspace(0, 1.2, 25)
    grids = {"R_grid": [], "S_grid": [], "LB_grid": [], "LC_grid": [], "LC_n": []}
    for i, d in enumerate(d_vals):
        rows = _rows(b_vals, d, 16, T_total=2.0, seed=MASTER_SEED + i)
        for key, source in (("R_grid", "R_sync"), ("S_grid", "P_split"), ("LB_grid", "lambda_benettin")):
            grids[key].append(rows[source].mean(axis=1).tolist())
        grids["LC_grid"].append([_valid_mean(row) for row in rows["lambda_cross"]])
        grids["LC_n"].append((rows["cross_count"] > 0).sum(axis=1).tolist())

    ds = np.linspace(0, 1.1, 23)
    curves = {}
    for b in (0.0, 0.25, 0.62, 1.2):
        outs = [simulate_dual_circuit(b, d, n_trials=30, T_total=2.2,
                                      seed=MASTER_SEED + 5000, diagnostics=False) for d in ds]
        r = np.stack([out["R_sync"] for out in outs])
        split = np.stack([out["P_split"] for out in outs])
        means = r.mean(axis=1)
        cuts = {str(level): first_downcrossing(ds, means, level) for level in (0.6, 0.7, 0.8)}
        curves[str(b)] = {
            "R_mean": means.tolist(), "R_ci95": [_t_half(v) for v in r], "R_raw": r.tolist(),
            "P_split_mean": split.mean(axis=1).tolist(), "P_split_raw": split.tolist(),
            "D_crit_R70": cuts["0.7"]["value"], "crossings": cuts,
            "R_raw_zero": r[0].tolist(), "R_raw_probe035": r[7].tolist(),
        }
    h1 = {"B_crit_analytical_default": B_CRIT_DEF}
    for key, label in (("0.0", "B0"), ("0.25", "B025"), ("0.62", "B062"), ("1.2", "B12")):
        curve = curves[key]
        h1["D_crit_" + label] = curve["D_crit_R70"]
        h1["crossing_" + label] = curve["crossings"]["0.7"]
        h1["crossing80_" + label] = curve["crossings"]["0.8"]
        for idx, level in [(0, "D0"), (7, "D035")]:
            vals = curve["R_raw"][idx]
            h1[f"{level}_{label}_mean"] = float(np.mean(vals))
            h1[f"{level}_{label}_sd"] = float(np.std(vals, ddof=1))
            h1[f"{level}_{label}_split"] = curve["P_split_mean"][idx]
    gaps = np.array(curves["1.2"]["R_raw"]) - np.array(curves["0.0"]["R_raw"])
    interaction = gaps[7] - gaps[0]
    weak = np.array(curves["0.0"]["R_raw_probe035"])
    strong = np.array(curves["1.2"]["R_raw_probe035"])
    pooled = np.sqrt((weak.var(ddof=1) + strong.var(ddof=1)) / 2)
    h1["cohens_d_probe"] = float(gaps[7].mean() / pooled)
    h1["probe_gap_change"] = float(interaction.mean())
    h1["probe_gap_change_ci95"] = [float(interaction.mean() + s * _t_half(interaction)) for s in (-1, 1)]

    levels = [0, 0.12, 0.28, 0.48, 0.70]
    noise = {"eta": levels}
    for b, name in ((0, "b0"), (1.2, "b12")):
        vals = [simulate_dual_circuit(b, 0, sigma_eta=sig, n_trials=30, T_total=2.0,
                                       seed=MASTER_SEED + 8000, diagnostics=False)["R_sync"] for sig in levels]
        noise[name + "_R"] = [float(v.mean()) for v in vals]
        noise[name + "_ci"] = [_t_half(v) for v in vals]
        noise[name + "_raw"] = np.array(vals).tolist()
        for d in (0, 0.35):
            check = simulate_dual_circuit(b, d, sigma_eta=0, identical_start=True, T_total=2.2,
                                          n_trials=30, seed=MASTER_SEED + 5000, diagnostics=False)
            noise[f"{name}_identical_D{d}"] = float(check["R_sync"].mean())

    sensitivity = []
    bs = np.linspace(0, 1.3, 27)
    for name, alpha, beta in (("LowGain", 1.4, 1.3), ("Default", 1.6, 1.4), ("HighGain", 1.8, 1.5)):
        scans = {}
        for width in (0.4, 0.6, 0.8):
            rows = _rows(bs, 0.2, 16, alpha=alpha, beta=beta, crossing_width=width,
                         T_total=1.8, seed=MASTER_SEED + 9000)
            slopes = [_valid_mean(row) for row in rows["lambda_cross"]]
            scans[str(width)] = {"slope": slopes, "first_zero": first_downcrossing(bs, slopes, 0),
                                 "valid_trials": (rows["cross_count"] > 0).sum(axis=1).tolist()}
        sensitivity.append({
            "name": name, "alpha": alpha, "beta": beta,
            "B_crit_analytical": (alpha * beta - 1) / 2, "scan_B": bs.tolist(),
            "B_crit_empirical_crossing": scans["0.6"]["first_zero"]["value"],
            "window_diagnostics": scans,
        })
    return {
        **grids, "b_vals": b_vals.tolist(), "d_vals": d_vals.tolist(), "d_sweep": ds.tolist(),
        "curves": curves, "matched_control": matched_control(ds, curves),
        "noise_disc": noise, "sensitivity": sensitivity, "h1_stats": h1,
        "origin": origin_stability(),
        "one_sided_kick_nonlinear": _intervention_checks(ALPHA_DEF),
        "one_sided_kick_linear": _intervention_checks(0.0),
        "sparse_auc": sparse_action_auc(),
    }


# ==============================================================================
# D1 (v2.5): Hidden-polarity LIF + pair-based STDP + transparent rate-covariance
#            comparators + matched replay & unseen plant-kick perturbation.
# ==============================================================================
_D1_DT = 0.001
_D1_TRAIN = round(1.0 / _D1_DT)
_D1_STEPS = round(2.5 / _D1_DT)
_D1_KICK = round(1.60 / _D1_DT)
_D1_PREF_A = np.repeat([1.0, -1.0], 100)
_D1_W_SCALE = 0.00095


def _d1_lif(v, s, current):
    v += (_D1_DT / 0.015) * (current - v)
    spikes = (v >= 1.0).astype(float)
    v[spikes > 0] = 0.0
    s += 0.28 * spikes - (_D1_DT / 0.008) * s
    return spikes


def _d1_plant(y, u, k_fb):
    return float(np.clip(y + (_D1_DT / 0.028) * (0.14 * k_fb * u - y), -2.5, 2.5))


def _d1_readout_metrics(w, p_b):
    n = len(_D1_PREF_A)
    w_read = (w @ _D1_PREF_A) / (n * _D1_W_SCALE)
    rms_norm = float(np.sqrt(np.mean(w_read ** 2)))
    l2_norm = float(np.linalg.norm(w_read))
    denom = float(l2_norm * np.linalg.norm(p_b))
    cos_sim = float((w_read @ p_b) / denom) if denom > 1e-12 else 0.0
    same_mask = np.outer(p_b, _D1_PREF_A) > 0
    same = float(w[same_mask].mean())
    cross = float(w[~same_mask].mean())
    ratio = float(same / max(cross, 1e-6))
    return w_read, cos_sim, rms_norm, l2_norm, ratio


def _d1_adapt(seed, mode):
    """Co-adaptation over [0, 1.0 s) at 2 ms per-path delay; records binned spike counts."""
    rng = np.random.default_rng(seed)
    n = len(_D1_PREF_A)
    p_b = rng.permutation(_D1_PREF_A)
    w = rng.uniform(0.008, 0.012, size=(n, n))
    v = rng.uniform(0.0, 0.5, size=(2, n))
    s = np.zeros_like(v)
    k_fb = 24.0 * rng.normal(1.0, 0.035)
    noise = rng.standard_normal((_D1_STEPS, 2, n))
    t = np.arange(_D1_STEPS) * _D1_DT
    target = 0.80 * np.sin(2 * np.pi * 1.5 * t) + 0.30 * np.cos(2 * np.pi * 3.1 * t)
    y = np.zeros(_D1_STEPS + 1)
    r_b = np.zeros(_D1_STEPS)
    drive = np.zeros(_D1_STEPS)
    delay = 2
    a_history = np.zeros((delay, n))
    x_pre, x_post = np.zeros((2, n))
    decay = np.exp(-_D1_DT / 0.020)
    w_max = 0.045
    current = np.empty_like(v)
    # 50 non-overlapping 20 ms spike-count bins for rate-covariance comparator
    bin_a = np.zeros((50, n), dtype=float)
    bin_b = np.zeros((50, n), dtype=float)

    w_read, cos_sim, rms_norm, l2_norm, ratio = _d1_readout_metrics(w, p_b)
    for k in range(_D1_TRAIN):
        r_a = (3.8 / n) * (s[0] @ _D1_PREF_A)
        r_b[k] = (3.8 / n) * (s[1] @ w_read)
        current[0] = 1.06 + 0.55 * _D1_PREF_A * np.tanh(1.6 * (target[k] - y[k])) + 0.25 * noise[k, 0]
        arriving = a_history[k % delay]
        if mode == "intact":
            current[1] = 1.06 + 0.25 * noise[k, 1]
            u = r_a
        else:
            j = max(0, k - delay)
            drive[k] = 0.50 * np.tanh(1.6 * (target[j] - y[j]))
            current[1] = 1.06 + p_b * drive[k] + 0.9 * (w @ arriving) + 0.22 * noise[k, 1]
            u = 0.58 * (r_a + r_b[j])
        sp_a, sp_b = _d1_lif(v, s, current)
        b_idx = k // 20
        bin_a[b_idx] += sp_a
        bin_b[b_idx] += sp_b
        if mode not in ("intact", "frozen", "frozen_rescaled", "rate_cov", "rate_sign"):
            x_pre *= decay
            x_post *= decay
            pre, post = arriving > 0, sp_b > 0
            w[:, pre] -= 0.017 * x_post[:, None] * w[:, pre]
            w[post, :] += 0.016 * x_pre[None, :] * (w_max - w[post, :])
            np.clip(w, 0.0, w_max, out=w)
            x_pre += arriving
            x_post += sp_b
            w_read, cos_sim, rms_norm, l2_norm, ratio = _d1_readout_metrics(w, p_b)
        a_history[k % delay] = sp_a
        y[k + 1] = _d1_plant(y[k], u, k_fb)

    # Compute 20 ms binned spike-count covariance readout (ignores fine intra-bin spike order)
    xa = bin_a - bin_a.mean(axis=0, keepdims=True)
    xb = bin_b - bin_b.mean(axis=0, keepdims=True)
    q_proj = (xb.T @ xa) @ _D1_PREF_A
    q_rms = float(np.sqrt(np.mean(q_proj ** 2)))
    w_rate_cov = q_proj / max(q_rms, 1e-12)
    w_rate_sign = np.where(q_proj >= 0, 1.0, -1.0)

    return dict(
        v=v, s=s, y=y, r_b=r_b, drive=drive, k_fb=k_fb, target=target, noise=noise,
        p_b=p_b, w_read=w_read, cos_sim=cos_sim, rms_norm=rms_norm, l2_norm=l2_norm,
        ratio=ratio, w_rate_cov=w_rate_cov, w_rate_sign=w_rate_sign,
    )


def simulate_d1_spiking_trial(
    tau_delay_ms: float,
    mode: str = "closed_loop",
    seed: int = 0,
    sham_replay_drive=None,
    *,
    plant_kick: float = 0.0,
    rescale_target_rms: float = None,
    _adapted=None,
):
    valid_modes = (
        "intact", "closed_loop", "energy_matched_sham", "replay",
        "frozen", "frozen_rescaled", "rate_cov", "rate_sign",
    )
    if mode not in valid_modes:
        raise ValueError(f"Unknown D1 mode: {mode}")
    delay = round(tau_delay_ms)
    if delay != tau_delay_ms or not 1 <= delay <= _D1_TRAIN:
        raise ValueError("Delay must be an integer in 1-1000 ms")
    is_replay = mode in ("energy_matched_sham", "replay")
    if is_replay:
        replay_drive = np.asarray(sham_replay_drive, dtype=float)
        if replay_drive.shape == (_D1_STEPS,):
            replay_drive = replay_drive[_D1_TRAIN:]
        if replay_drive.shape != (_D1_STEPS - _D1_TRAIN,) or not np.isfinite(replay_drive).all():
            raise ValueError("Supply a finite D1 drive trace of 1500 or 2500 samples")

    state = _d1_adapt(seed, mode) if _adapted is None else _adapted
    v, s = state["v"].copy(), state["s"].copy()
    y, r_b, drive = state["y"].copy(), state["r_b"].copy(), state["drive"].copy()
    target, noise, p_b = state["target"], state["noise"], state["p_b"]

    if mode == "rate_cov":
        w_read = state["w_rate_cov"].copy()
    elif mode == "rate_sign":
        w_read = state["w_rate_sign"].copy()
    else:
        w_read = state["w_read"].copy()
        if mode == "frozen_rescaled":
            target_rms_norm = 1.05 if rescale_target_rms is None else float(rescale_target_rms)
            cur_rms = float(np.sqrt(np.mean(w_read ** 2)))
            w_read = w_read * (target_rms_norm / max(cur_rms, 1e-12))

    l2_norm = float(np.linalg.norm(w_read))
    rms_norm = float(np.sqrt(np.mean(w_read ** 2)))
    denom = float(l2_norm * np.linalg.norm(p_b))
    cos_sim = float((w_read @ p_b) / denom) if denom > 1e-12 else 0.0

    n = len(_D1_PREF_A)
    current = np.empty_like(v)
    spikes_a = spikes_b = 0
    sum_sq_b = 0.0
    for k in range(_D1_TRAIN, _D1_STEPS):
        if k == _D1_KICK:
            y[k] += plant_kick
        r_a = (3.8 / n) * (s[0] @ _D1_PREF_A)
        r_b[k] = (3.8 / n) * (s[1] @ w_read)
        if mode == "intact":
            current[0] = 1.06 + 0.55 * _D1_PREF_A * np.tanh(1.6 * (target[k] - y[k])) + 0.25 * noise[k, 0]
            current[1] = 1.06 + 0.25 * noise[k, 1]
            u = r_a
        else:
            current[0] = -2.5 + 0.08 * noise[k, 0]
            if is_replay:
                drive[k] = replay_drive[k - _D1_TRAIN]
            else:
                j = k - delay
                drive[k] = 0.50 * np.tanh(1.6 * (target[j] - y[j]))
            current[1] = 1.06 + p_b * drive[k] + 0.22 * noise[k, 1]
            u = r_b[k - delay]
        sp_a, sp_b = _d1_lif(v, s, current)
        spikes_a += int(sp_a.sum())
        spikes_b += int(sp_b.sum())
        sum_sq_b += float(current[1] @ current[1])
        y[k + 1] = _d1_plant(y[k], u, state["k_fb"])

    ev = slice(round(1.15 / _D1_DT), _D1_STEPS)
    rmse = float(np.sqrt(np.mean((y[ev] - target[ev]) ** 2)))
    target_rms = np.sqrt(np.mean(target[ev] ** 2))
    corr = float(np.corrcoef(y[ev], target[ev])[0, 1]) if np.std(y[ev]) > 1e-6 else 0.0
    continuity = 0.5 * max(0.0, corr) + 0.5 * np.exp(-rmse / target_rms)
    test_steps = _D1_STEPS - _D1_TRAIN
    return {
        "continuity": float(continuity), "rmse": rmse, "corr": corr,
        "stdp_same_cross_ratio": state["ratio"], "readout_cos_sim": cos_sim,
        "readout_rms_norm": rms_norm, "readout_l2_norm": l2_norm,
        "test_spikes_A": spikes_a, "mean_rate_B_hz": spikes_b / (n * test_steps * _D1_DT),
        "mean_energy_B": sum_sq_b / (n * test_steps),
        "drive_ms": float(np.mean(drive[_D1_TRAIN:] ** 2)),
        "B_drive_record": drive, "y_trace": y[:_D1_STEPS],
    }


def _d1_summary(values):
    values = np.asarray(values, dtype=float)
    n = len(values)
    mean, sd = float(values.mean()), float(values.std(ddof=1))
    half = float(stats.t.ppf(0.975, n - 1) * sd / np.sqrt(n))
    return dict(n=n, mean=mean, sd=sd, ci95=half, ci95_low=mean - half,
                ci95_high=mean + half, raw=values.tolist())


def run_experiment_d1():
    print("[2/3] D1 (v2.5): hidden-polarity LIF + STDP + rate-covariance comparators + replay & kick", flush=True)
    seeds = [MASTER_SEED + 10100 + s for s in range(24)]
    delays = [1, 2, 4, 6, 8, 12, 16, 18, 20, 25, 30]
    sweep = {d: [] for d in delays}
    active, slow = "HighB_LowDelay_2ms", "SameModel_Delay18ms"
    sham, aligned = "EnergyMatched_OpenLoop_Sham", "Aligned_Replay"
    kicked, replay_kicked = "Perturbed_2ms", "Perturbed_Replay"
    arms = {name: [] for name in (
        "Intact_Control", active, slow, sham, "Frozen_2ms", "Frozen_Rescaled_2ms",
        "RateCov_2ms", "RateSign_2ms", aligned, kicked, replay_kicked,
    )}
    kick_window = slice(_D1_KICK, round(1.90 / _D1_DT))

    def metrics(trial, seed):
        return {"seed": seed, **{k: v for k, v in trial.items() if k not in ("B_drive_record", "y_trace")}}

    responses = {kicked: [], replay_kicked: []}
    max_drive_diff = 0.0
    for seed in seeds:
        adapted = _d1_adapt(seed, "closed_loop")
        trials = {}
        for delay in delays:
            trial = simulate_d1_spiking_trial(delay, seed=seed, _adapted=adapted)
            sweep[delay].append(metrics(trial, seed))
            if delay in (2, 18):
                trials[active if delay == 2 else slow] = trial
        original = trials[active]["B_drive_record"][_D1_TRAIN:]
        shifted = np.roll(original, round(0.750 / _D1_DT))
        trials["Intact_Control"] = simulate_d1_spiking_trial(2, "intact", seed)
        fixed_weights = _d1_adapt(seed, "frozen")
        trials["Frozen_2ms"] = simulate_d1_spiking_trial(2, "frozen", seed, _adapted=fixed_weights)
        trials["Frozen_Rescaled_2ms"] = simulate_d1_spiking_trial(
            2, "frozen_rescaled", seed, rescale_target_rms=adapted["rms_norm"], _adapted=fixed_weights
        )
        trials["RateCov_2ms"] = simulate_d1_spiking_trial(2, "rate_cov", seed, _adapted=fixed_weights)
        trials["RateSign_2ms"] = simulate_d1_spiking_trial(2, "rate_sign", seed, _adapted=fixed_weights)
        trials[sham] = simulate_d1_spiking_trial(2, "energy_matched_sham", seed, shifted, _adapted=adapted)
        trials[aligned] = simulate_d1_spiking_trial(2, "replay", seed, original, _adapted=adapted)
        trials[kicked] = simulate_d1_spiking_trial(2, seed=seed, plant_kick=0.50, _adapted=adapted)
        trials[replay_kicked] = simulate_d1_spiking_trial(2, "replay", seed, original,
                                                          plant_kick=0.50, _adapted=adapted)
        for arm, reference in ((kicked, active), (replay_kicked, aligned)):
            delta = trials[arm]["y_trace"][kick_window] - trials[reference]["y_trace"][kick_window]
            responses[arm].append(delta.tolist())
            if arm == replay_kicked:
                expected = 0.50 * (1 - _D1_DT / 0.028) ** np.arange(len(delta))
                if not np.allclose(delta, expected, atol=1e-12, rtol=0):
                    raise RuntimeError("Replay response disagrees with the linear plant")
            trials[arm]["disturbance_rms"] = float(np.sqrt(np.mean(delta ** 2)))
        if any(t["test_spikes_A"] for key, t in trials.items() if key != "Intact_Control"):
            raise RuntimeError("Unexpected A spike in the silencing window")
        if not np.array_equal(trials[aligned]["y_trace"], trials[active]["y_trace"]):
            raise RuntimeError("Unperturbed aligned replay failed to reproduce original trajectory")
        diff_ms = abs(trials[active]["drive_ms"] - trials[sham]["drive_ms"])
        max_drive_diff = max(max_drive_diff, diff_ms)
        if diff_ms > 1e-14:
            raise RuntimeError("Test-window drive mean square changed on circular replay")
        for name, trial in trials.items():
            arms[name].append(metrics(trial, seed))

    summaries = {}
    for name, rows in arms.items():
        summary = _d1_summary([row["continuity"] for row in rows])
        summary["trials"] = rows
        for field in ("rmse", "corr", "mean_rate_B_hz", "mean_energy_B", "drive_ms",
                      "readout_cos_sim", "readout_rms_norm", "readout_l2_norm", "stdp_same_cross_ratio"):
            summary[field] = float(np.mean([row[field] for row in rows]))
        summary["stdp_ratio"] = summary["stdp_same_cross_ratio"]
        if name in (kicked, replay_kicked):
            summary["disturbance_rms"] = _d1_summary([row["disturbance_rms"] for row in rows])
        summaries[name] = summary

    paired = {}
    for name, other in (
        ("2ms_minus_18ms", slow), ("2ms_minus_sham", sham),
        ("2ms_minus_frozen", "Frozen_2ms"),
        ("2ms_minus_frozen_rescaled", "Frozen_Rescaled_2ms"),
        ("rate_cov_minus_2ms", "RateCov_2ms"),
        ("rate_sign_minus_2ms", "RateSign_2ms"),
        ("2ms_minus_aligned", aligned),
    ):
        if name.startswith("rate_"):
            paired[name] = _d1_summary(np.subtract(summaries[other]["raw"], summaries[active]["raw"]))
        else:
            paired[name] = _d1_summary(np.subtract(summaries[active]["raw"], summaries[other]["raw"]))
    paired["perturbed_replay_minus_closed_rms"] = _d1_summary(np.subtract(
        summaries[replay_kicked]["disturbance_rms"]["raw"], summaries[kicked]["disturbance_rms"]["raw"]))

    curves = [_d1_summary([row["continuity"] for row in sweep[d]]) for d in delays]
    return {
        "arms": summaries, "paired": paired, "seeds": seeds, "tau_sweep": delays,
        "response_traces": responses, "sweep_trials": sweep, "sweep_mean": [c["mean"] for c in curves],
        "sweep_ci95": [c["ci95"] for c in curves],
        "sweep_stdp_ratio": [summaries[active]["stdp_ratio"]] * len(delays),
        "h2_stats": {
            "active_rate_hz": summaries[active]["mean_rate_B_hz"],
            "sham_rate_hz": summaries[sham]["mean_rate_B_hz"],
            "active_energy": summaries[active]["mean_energy_B"],
            "sham_energy": summaries[sham]["mean_energy_B"],
            "active_drive_ms": summaries[active]["drive_ms"],
            "sham_drive_ms": summaries[sham]["drive_ms"],
            "max_drive_ms_abs_diff": float(max_drive_diff),
            "stdp_selectivity_2ms": summaries[active]["stdp_ratio"],
            "readout_cos_sim_learned": summaries[active]["readout_cos_sim"],
            "readout_cos_sim_frozen": summaries["Frozen_2ms"]["readout_cos_sim"],
            "readout_cos_sim_rate_cov": summaries["RateCov_2ms"]["readout_cos_sim"],
            "readout_rms_norm_learned": summaries[active]["readout_rms_norm"],
            "readout_l2_norm_learned": summaries[active]["readout_l2_norm"],
            "readout_rms_norm_frozen_rescaled": summaries["Frozen_Rescaled_2ms"]["readout_rms_norm"],
            "readout_l2_norm_frozen_rescaled": summaries["Frozen_Rescaled_2ms"]["readout_l2_norm"],
        },
    }


def run_experiment_h3_and_distillation():
    print("[3/3] Running H3 perturbation (nonlinear + linear control) & auxiliary learning...", flush=True)
    d_grid = np.linspace(0.0, 0.90, 19)
    n_pairs = 40
    eps_micro = 0.05
    n_boot = 10000

    def half_width(samples):
        n = len(samples)
        return stats.t.ppf(0.975, n - 1) * np.std(samples, axis=0, ddof=1) / np.sqrt(n)

    def paired_response(d, seed, alpha=ALPHA_DEF):
        raw = {"D_ext": float(d), "seed": seed, "alpha": float(alpha)}
        for label, b in (("weak", 0.25), ("strong", 1.35)):
            params = dict(w_eff=b, d_ext=float(d), sigma_eta=0.14, alpha=alpha, n_trials=n_pairs,
                          T_total=1.4, seed=seed, diagnostics=False)
            base = simulate_dual_circuit(**params, pert_eps=0.0)["R_sync"]
            pert = simulate_dual_circuit(**params, pert_eps=eps_micro)["R_sync"]
            raw[label] = {"base": base.tolist(), "perturbed": pert.tolist(),
                          "response": (np.abs(pert - base) / eps_micro).tolist()}
        return raw

    scan = [paired_response(d, MASTER_SEED + 20000 + i) for i, d in enumerate(d_grid)]
    weak = np.array([row["weak"]["response"] for row in scan]).T
    strong = np.array([row["strong"]["response"] for row in scan]).T
    sus_weak = weak.mean(axis=0)
    sus_strong = strong.mean(axis=0)
    peak_idx = int(np.argmax(sus_weak))
    peak_d = float(d_grid[peak_idx])
    peak_strong = float(sus_strong[peak_idx])
    peak_weak = float(sus_weak[peak_idx])

    confirm_nl = paired_response(peak_d, MASTER_SEED + 22000, alpha=ALPHA_DEF)
    confirm_lin = paired_response(peak_d, MASTER_SEED + 22000, alpha=0.0)
    w_nl, s_nl = np.array(confirm_nl["weak"]["response"]), np.array(confirm_nl["strong"]["response"])
    w_lin, s_lin = np.array(confirm_lin["weak"]["response"]), np.array(confirm_lin["strong"]["response"])
    diff_nl = w_nl - s_nl
    diff_lin = w_lin - s_lin
    diff_in_diff = diff_nl - diff_lin

    rng_h3 = np.random.default_rng(MASTER_SEED + 22001)
    indices = rng_h3.integers(n_pairs, size=(n_boot, n_pairs))
    ci_nl = np.quantile(diff_nl[indices].mean(axis=1), [0.025, 0.975]).tolist()
    ci_lin = np.quantile(diff_lin[indices].mean(axis=1), [0.025, 0.975]).tolist()
    ci_did = np.quantile(diff_in_diff[indices].mean(axis=1), [0.025, 0.975]).tolist()

    # Auxiliary ML Benchmark
    rng_t = np.random.default_rng(MASTER_SEED + 30000)
    d_in, d_hid, d_out = 6, 16, 4
    W1_true = rng_t.normal(0, 1.1, (d_in, d_hid))
    b1_true = rng_t.normal(0, 0.25, (1, d_hid))
    W2_true = rng_t.normal(0, 1.1, (d_hid, d_out))
    b2_true = rng_t.normal(0, 0.15, (1, d_out))

    def softmax(z):
        z = z - np.max(z, axis=1, keepdims=True)
        e = np.exp(z)
        return e / np.sum(e, axis=1, keepdims=True)

    def teacher_probs(X, temp=1.0):
        return softmax((np.tanh(X @ W1_true + b1_true) @ W2_true + b2_true) / temp)

    X_eval = rng_t.normal(0, 1.0, (800, d_in))
    y_eval = np.argmax(teacher_probs(X_eval, temp=0.5), axis=1)

    n_runs, max_epochs, batch_size = 20, 320, 64
    acc_distill = np.zeros((n_runs, max_epochs))
    acc_rl = np.zeros((n_runs, max_epochs))

    for r in range(n_runs):
        rng = np.random.default_rng(MASTER_SEED + 31000 + r)
        W1_0 = rng.normal(0, 0.30, (d_in, d_hid))
        b1_0 = np.zeros((1, d_hid))
        W2_0 = rng.normal(0, 0.30, (d_hid, d_out))
        b2_0 = np.zeros((1, d_out))

        W1_d, b1_d, W2_d, b2_d = W1_0.copy(), b1_0.copy(), W2_0.copy(), b2_0.copy()
        vW1_d, vb1_d, vW2_d, vb2_d = np.zeros_like(W1_d), np.zeros_like(b1_d), np.zeros_like(W2_d), np.zeros_like(b2_d)
        W1_r, b1_r, W2_r, b2_r = W1_0.copy(), b1_0.copy(), W2_0.copy(), b2_0.copy()
        vW1_r, vb1_r, vW2_r, vb2_r = np.zeros_like(W1_r), np.zeros_like(b1_r), np.zeros_like(W2_r), np.zeros_like(b2_r)
        reward_ema = 0.25
        mom, lr = 0.85, 0.28

        for ep in range(max_epochs):
            X_b = rng.normal(0, 1.0, (batch_size, d_in))
            P_t = teacher_probs(X_b, temp=1.0)
            y_b = np.argmax(teacher_probs(X_b, temp=0.5), axis=1)

            h_d = np.tanh(X_b @ W1_d + b1_d)
            P_d = softmax(h_d @ W2_d + b2_d)
            gl_d = (P_d - P_t) / batch_size
            vW2_d = mom * vW2_d + lr * (h_d.T @ gl_d)
            vb2_d = mom * vb2_d + lr * np.sum(gl_d, axis=0, keepdims=True)
            gh_d = (gl_d @ W2_d.T) * (1.0 - h_d ** 2)
            vW1_d = mom * vW1_d + lr * (X_b.T @ gh_d)
            vb1_d = mom * vb1_d + lr * np.sum(gh_d, axis=0, keepdims=True)
            W1_d -= vW1_d; b1_d -= vb1_d; W2_d -= vW2_d; b2_d -= vb2_d

            h_r = np.tanh(X_b @ W1_r + b1_r)
            P_r = softmax(h_r @ W2_r + b2_r)
            act = np.argmax(rng.random((batch_size, 1)) < np.cumsum(P_r, axis=1), axis=1)
            rew = (act == y_b).astype(np.float64)
            adv = rew - reward_ema
            reward_ema = 0.9 * reward_ema + 0.1 * float(np.mean(rew))
            oh = np.zeros_like(P_r)
            oh[np.arange(batch_size), act] = 1.0
            gl_r = -(adv[:, None] * (oh - P_r)) / batch_size
            vW2_r = mom * vW2_r + lr * (h_r.T @ gl_r)
            vb2_r = mom * vb2_r + lr * np.sum(gl_r, axis=0, keepdims=True)
            gh_r = (gl_r @ W2_r.T) * (1.0 - h_r ** 2)
            vW1_r = mom * vW1_r + lr * (X_b.T @ gh_r)
            vb1_r = mom * vb1_r + lr * np.sum(gh_r, axis=0, keepdims=True)
            W1_r -= vW1_r; b1_r -= vb1_r; W2_r -= vW2_r; b2_r -= vb2_r

            ad = float(np.mean(np.argmax(softmax(np.tanh(X_eval @ W1_d + b1_d) @ W2_d + b2_d), axis=1) == y_eval))
            ar = float(np.mean(np.argmax(softmax(np.tanh(X_eval @ W1_r + b1_r) @ W2_r + b2_r), axis=1) == y_eval))
            acc_distill[r, ep], acc_rl[r, ep] = ad, ar

    def first_crossings(accuracy):
        reached = accuracy >= 0.85
        hits = [int(row.argmax() + 1) if row.any() else None for row in reached]
        limited = np.array([max_epochs if ep is None else ep for ep in hits])
        return hits, limited

    hits_d, limited_d = first_crossings(acc_distill)
    hits_r, limited_r = first_crossings(acc_rl)
    ratio = float(limited_r.mean() / limited_d.mean())
    rng_ml = np.random.default_rng(MASTER_SEED + 32000)
    run_indices = rng_ml.integers(n_runs, size=(n_boot, n_runs))
    boot_ratio = limited_r[run_indices].mean(axis=1) / limited_d[run_indices].mean(axis=1)

    return {
        "d_grid": d_grid.tolist(),
        "sus_weak": sus_weak.tolist(), "sus_weak_ci": half_width(weak).tolist(),
        "sus_strong": sus_strong.tolist(), "sus_strong_ci": half_width(strong).tolist(),
        "h3_raw": {"scan": scan, "confirmation_nonlinear": confirm_nl, "confirmation_linear": confirm_lin},
        "h3_stats": {
            "n_pairs": n_pairs, "eps_micro": eps_micro, "bootstrap_resamples": n_boot,
            "peak_D_ext": peak_d, "peak_sus_weak": peak_weak, "strong_sus_at_peak": peak_strong,
            "discovery_mean_diff": float(peak_weak - peak_strong),
            "confirmation": {
                "D_ext": peak_d, "seed": confirm_nl["seed"],
                "nonlinear_weak_mean": float(w_nl.mean()), "nonlinear_strong_mean": float(s_nl.mean()),
                "nonlinear_diff": float(diff_nl.mean()), "nonlinear_diff_ci95": ci_nl,
                "linear_weak_mean": float(w_lin.mean()), "linear_strong_mean": float(s_lin.mean()),
                "linear_diff": float(diff_lin.mean()), "linear_diff_ci95": ci_lin,
                "nl_minus_lin_diff": float(diff_in_diff.mean()), "nl_minus_lin_diff_ci95": ci_did,
            },
        },
        "distillation": {
            "epochs": list(range(1, max_epochs + 1)),
            "distill_mean": acc_distill.mean(axis=0).tolist(),
            "distill_ci95": half_width(acc_distill).tolist(),
            "rl_mean": acc_rl.mean(axis=0).tolist(), "rl_ci95": half_width(acc_rl).tolist(),
            "n_runs": n_runs, "horizon": max_epochs, "target_accuracy": 0.85,
            "first_hit_distill": hits_d, "first_hit_rl": hits_r,
            "hits_distill": n_runs - hits_d.count(None), "hits_rl": n_runs - hits_r.count(None),
            "ep85_distill_mean": float(limited_d.mean()), "ep85_distill_sd": float(limited_d.std(ddof=1)),
            "ep85_rl_mean": float(limited_r.mean()), "ep85_rl_sd": float(limited_r.std(ddof=1)),
            "restricted_mean_ratio": ratio,
            "restricted_mean_ratio_ci95": np.quantile(boot_ratio, [0.025, 0.975]).tolist(),
            "bootstrap_resamples": n_boot,
            "estimand": "Mean min(first hit, horizon) for RL / distillation. Null hits are censored.",
        },
    }


def plot_figures(b1_res, d1_res, h3_res, figure_dir=FIG_DIR, *, force_english=False):
    """Generate 300 DPI publication figures (v2.5)."""
    figure_dir = Path(figure_dir)
    figure_dir.mkdir(parents=True, exist_ok=True)
    fonts = {font.name for font in font_manager.fontManager.ttflist}
    zh_font = next((name for name in ("Microsoft YaHei", "Noto Sans CJK SC", "SimHei",
                                     "PingFang SC", "Source Han Sans SC") if name in fonts), None)

    if force_english:
        zh_font = None

    def label(zh, en):
        return zh if zh_font else en

    navy, teal, rust, amber = "#153452", "#00776E", "#BB472D", "#B4740F"
    plt.rcParams.update({
        "font.family": zh_font or "DejaVu Sans", "axes.unicode_minus": False,
        "font.size": 9, "text.color": navy, "axes.labelcolor": navy,
        "axes.titleweight": "bold", "axes.titlecolor": navy, "axes.titlesize": 9.6,
        "axes.edgecolor": "#a8b8c2", "xtick.color": navy, "ytick.color": navy,
        "axes.spines.top": False, "axes.spines.right": False,
        "legend.frameon": False, "legend.fontsize": 7.6, "savefig.dpi": 300,
    })

    def panel():
        fig, axes = plt.subplots(1, 2, figsize=(8.0, 2.95), layout="constrained")
        for ax in axes:
            ax.set_axisbelow(True)
            ax.grid(axis="y", color="#dfe7ec", lw=0.6)
        return fig, axes

    def save(fig, name):
        fig.savefig(figure_dir / name)
        plt.close(fig)

    def band(ax, x, values, ci, color, name, marker="o"):
        y, e = np.asarray(values), np.asarray(ci)
        ax.fill_between(x, y - e, y + e, color=color, alpha=0.15, linewidth=0)
        ax.plot(x, y, marker=marker, ms=3, color=color, lw=1.6, label=name)

    # Figure 1
    b, d = b1_res["b_vals"], b1_res["d_vals"]
    fig, (a, z) = panel()
    for ax, field, title, cmap in (
        (a, "R_grid", label("A   平均同步度 R", "A   Mean synchrony R"), "viridis"),
        (z, "S_grid", label("B   异号时间占比 P", "B   Opposite-sign fraction P"), "magma"),
    ):
        ax.grid(False)
        im = ax.pcolormesh(b, d, np.array(b1_res[field]), shading="nearest", cmap=cmap,
                           vmin=0 if field == "S_grid" else 0.25, vmax=1)
        fig.colorbar(im, ax=ax, fraction=0.048, pad=0.025)
        ax.set(xlim=(0, 1.5), ylim=(0, 1.2), xlabel=label("耦合系数 B", "Coupling B"),
               ylabel=label("冲突幅度 D", "Conflict D"))
        ax.set_title(title, loc="left")
        ax.set_xticks([0, 0.3, 0.6, 0.9, 1.2, 1.5])
    a.contour(b, d, b1_res["R_grid"], levels=[0.7], colors="white", linewidths=1.4, linestyles="--")
    z.contour(b, d, np.asarray(b1_res["LC_grid"], dtype=float), levels=[0], colors="white", linewidths=1.3)
    save(fig, "fig1_phase_diagram.png")

    # Figure 2
    fig, (a, z) = panel()
    for key, color in [("0.0", rust), ("0.25", amber), ("0.62", navy), ("1.2", teal)]:
        row = b1_res["curves"][key]
        band(a, b1_res["d_sweep"], row["R_mean"], row["R_ci95"], color, f"B = {key}")
    a.axhline(0.70, color="#627486", ls=":", lw=1)
    a.set(xlabel=label("冲突幅度 D", "Conflict D"), ylabel=label("平均同步度 R", "Mean R"),
          ylim=(0.23, 1), xlim=(0, 1.1))
    a.set_title(label("A   反向输入探针", "A   Differential input"), loc="left")
    a.legend(ncol=2, loc="lower left", bbox_to_anchor=(0.34, 0.065) if force_english else (0.39, 0.115), frameon=True, facecolor="white",
             edgecolor="none", framealpha=0.95, columnspacing=0.8, handlelength=1.4)
    noise = b1_res["noise_disc"]
    for key, color, name in (("b0", rust, "B = 0"), ("b12", teal, "B = 1.2")):
        z.errorbar(noise["eta"], noise[key + "_R"], yerr=noise[key + "_ci"], color=color, fmt="o-",
                   ms=4, lw=1.5, capsize=3, label=name)
    z.set(ylim=(0.55, 1.03), xlabel=label("独立噪声强度 σ", "Independent noise SD"), ylabel=label("平均同步度 R", "Mean R"))
    z.set_title(label("B   同源输入下的噪声扫描", "B   Common input, varying noise"), loc="left")
    z.legend(loc="lower left")
    save(fig, "fig2_lockstep_and_noise.png")

    # Figure 3: Panel A = Delay sweep + SINGLE POINTS at 2 ms for Frozen_Rescaled & RateCov (no misleading full-width line!)
    fig, (a, z) = panel()
    band(a, d1_res["tau_sweep"], d1_res["sweep_mean"], d1_res["sweep_ci95"],
         navy, label("STDP 读出闭环", "STDP-aligned feedback"))
    fr = d1_res["arms"]["Frozen_Rescaled_2ms"]
    rc = d1_res["arms"]["RateCov_2ms"]
    a.errorbar([2], [fr["mean"]], yerr=[fr["ci95"]], fmt="s", color=rust, ms=5.5, capsize=3.5, lw=1.4,
               label=label("冻结+等范数缩放 (2 ms)", "Frozen + norm-matched (2 ms)"))
    a.errorbar([2], [rc["mean"]], yerr=[rc["ci95"]], fmt="^", color=teal, ms=5.5, capsize=3.5, lw=1.4,
               label=label("20 ms 计数协方差 (2 ms)", "20 ms rate covariance (2 ms)"))
    a.set(xlabel=label("每路延迟 (ms)", "Delay per path (ms)"), ylabel=label("跟踪得分 C", "Tracking score C"),
          xticks=[2, 6, 12, 18, 24, 30], ylim=(0.24, 0.90), xlim=(0.2, 31))
    a.set_title(label("A   延迟扫描与 2 ms 读出对照", "A   Delay sweep & 2 ms readout controls"), loc="left")
    a.legend(loc="lower left", bbox_to_anchor=(0.11, 0.025) if force_english else None,
             frameon=True, facecolor="white", edgecolor="none", framealpha=0.92)

    for key, color, name in (("Perturbed_Replay", rust, label("同相回放", "Aligned replay")),
                             ("Perturbed_2ms", teal, label("STDP 闭环", "STDP feedback"))):
        curves = np.asarray(d1_res["response_traces"][key])
        ci = stats.t.ppf(0.975, len(curves) - 1) * curves.std(axis=0, ddof=1) / np.sqrt(len(curves))
        band(z, np.arange(curves.shape[1]), curves.mean(axis=0), ci, color, name, marker=None)
    z.set(xlabel=label("外扰后时间 (ms)", "Time since kick (ms)"),
          ylabel=label("相对无扰轨迹的偏差", "Deviation from baseline"), xlim=(0, 150),
          ylim=(-0.19, 0.53) if force_english else (-0.12, 0.53))
    z.set_title(label("B   未见外扰后的输出恢复（前 150 ms）", "B   Recovery after unseen kick (0–150 ms)"), loc="left")
    z.legend(loc="upper right")
    save(fig, "fig3_d1_spiking_silencing.png")

    # Figure 4
    fig, (a, z) = panel()
    for key, color, name in (("weak", rust, "B = 0.25"), ("strong", teal, "B = 1.35")):
        band(a, h3_res["d_grid"], h3_res["sus_" + key], h3_res["sus_" + key + "_ci"], color, name)
    a.set(xlabel=label("冲突幅度 D", "Conflict D"), ylabel=label("敏感度 |ΔR| / ε", "Sensitivity |ΔR| / ε"),
          xlim=(0, 0.9), ylim=(0, 0.05))
    a.set_title(label("A   微扰响应的探索扫描", "A   Perturbation scan"), loc="left")
    a.legend(loc="upper left", ncol=2, columnspacing=0.9)
    ml = h3_res["distillation"]
    for key, color, name in (("distill", navy, label("KL 蒸馏", "KL distillation")), ("rl", amber, "REINFORCE")):
        band(z, ml["epochs"], 100 * np.array(ml[key + "_mean"]), 100 * np.array(ml[key + "_ci95"]), color, name, marker=None)
    z.axhline(85, ls=":", lw=1, color=teal)
    z.set(xlabel=label("更新轮数", "Updates"), ylabel=label("评估准确率 (%)", "Accuracy (%)"), xlim=(0, 320), ylim=(20, 101))
    z.set_title(label("B   补充基准：四分类学习曲线", "B   Supplementary 4-class benchmark"), loc="left")
    z.legend(loc="lower right")
    save(fig, "fig4_h3_security_distillation.png")


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    b1 = run_experiment_b1()
    d1 = run_experiment_d1()
    h3 = run_experiment_h3_and_distillation()
    metadata = {
        "version": "2.5", "author": "Li Sheng (Shenzhen, China)", "master_seed": MASTER_SEED,
        "python": platform.python_version(), "numpy": np.__version__,
        "scipy": scipy.__version__, "matplotlib": matplotlib.__version__,
    }
    summary = {
        **metadata, "h1_stats": b1["h1_stats"], "origin": b1["origin"],
        "one_sided_kick_nonlinear": b1["one_sided_kick_nonlinear"],
        "one_sided_kick_linear": b1["one_sided_kick_linear"],
        "sparse_auc": b1["sparse_auc"],
        "linear_probe_gap_change": b1["matched_control"]["linear_probe_gap_change"],
        "linear_probe_gap_change_ci95": b1["matched_control"]["linear_probe_gap_change_ci95"],
        "control_by_B": {
            b: {"linear_cut": row["linear_cut"], "full_cut": row["full_cut"],
                **{key: {k: v for k, v in row[key].items() if not k.endswith("_raw")}
                   for key in ("linear", "full")}}
            for b, row in b1["matched_control"]["rows"].items()
        },
        "parameter_sensitivity_Bcrit": [
            {**{k: row[k] for k in ("name", "alpha", "beta", "B_crit_analytical", "B_crit_empirical_crossing")},
             "slope_crossings_by_width": {width: scan["first_zero"]["value"]
                                          for width, scan in row["window_diagnostics"].items()}}
            for row in b1["sensitivity"]],
        "d1_arms_summary": {k: {m: value for m, value in row.items() if m not in ("raw", "trials")}
                            for k, row in d1["arms"].items()},
        "d1_delay_sweep": list(zip(d1["tau_sweep"], d1["sweep_mean"], d1["sweep_ci95"], d1["sweep_stdp_ratio"])),
        "d1_paired": {k: {m: value for m, value in row.items() if m != "raw"} for k, row in d1["paired"].items()},
        "h2_stats": d1["h2_stats"], "h3_stats": h3["h3_stats"],
        "distillation_stats": {k: v for k, v in h3["distillation"].items()
                               if k not in ("epochs", "distill_mean", "distill_ci95", "rl_mean", "rl_ci95")},
        "field_notes": {
            "K": "RMS[x(D) - x(0)] / D using matched random draws. K_change = K(0.35) - K(0.05).",
            "sparse_auc": "1,000-pair binary action-sign AUC (B=0 vs B=1.2, sigma=0.14) across sampling densities.",
            "D_crit": "First mean R=0.70 downcrossing. Null with above_scan means no crossing in [0,1.10].",
            "d1_v25_readout": "Linear projection w_read = (W_BA @ p_A)/(N*0.00095) with hidden p_B; includes RateCov_2ms & RateSign_2ms comparators (20 ms bins). RMS norm ~1.117 corresponds to L2 norm ~15.79.",
            "ci95": "Half width of pointwise t interval; bootstrap intervals reported as [low, high] endpoints.",
            "drive_ms_tolerance": "Code check tolerance 1e-14; observed max abs diff reported in h2_stats.max_drive_ms_abs_diff.",
        },
    }
    detailed = {**metadata, "b1": b1, "d1": d1, "h3": h3}
    with TemporaryDirectory(dir=BASE_DIR) as tmp:
        staging = Path(tmp)
        plot_figures(b1, d1, h3, staging)
        for name, data in (("icet_simulation_details.json", detailed), ("icet_simulation_results.json", summary)):
            (staging / name).write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf8", newline="\n")
        manifest = {"version": "2.5", "master_seed": MASTER_SEED, "files": {}}
        for path in sorted(staging.iterdir()):
            rel = ("results/" if path.suffix == ".json" else "figures/") + path.name
            manifest["files"][rel] = {"bytes": path.stat().st_size, "sha256": _sha256(path)}
        (staging / "manifest_sha256.json").write_text(json.dumps(manifest, indent=2), encoding="utf8", newline="\n")
        for path in sorted(staging.iterdir()):
            folder = RES_DIR if path.suffix == ".json" else FIG_DIR
            folder.mkdir(parents=True, exist_ok=True)
            os.replace(path, folder / path.name)
    print(f"ICET v2.5 complete. Results: {RES_DIR} | Figures: {FIG_DIR}")


if __name__ == "__main__":
    main()
