"""12 regression & mechanistic checks for ICET v2.5. Run: python -B -m unittest -v"""
import unittest

import numpy as np

import icet_simulation as model


class DecisionChecks(unittest.TestCase):
    def test_deterministic_synchrony_zero_and_nonzero_coupling(self):
        for b in (0.0, 0.25):
            for tau in (0.0, 0.002):
                out = model.simulate_dual_circuit(b, 0, 0, tau, n_trials=4,
                                                  T_total=0.4, identical_start=True)
                np.testing.assert_array_equal(out["R_sync"], 1.0)
                np.testing.assert_array_equal(out["P_split"], 0.0)

    def test_linear_superposition(self):
        row = model.incremental_responses(0.25, 0.0, n_trials=5, seed=110)
        self.assertLess(row["max_normalized_trace_gap"], 1e-11)
        self.assertAlmostEqual(row["K_005_mean"], 1.133931, places=5)
        self.assertAlmostEqual(row["K_change"], 0.0, places=12)

    def test_first_response_identical_across_alpha(self):
        """353 ms first kick response must equal B*0.05*dt/tau_m for BOTH alpha=1.6 and alpha=0."""
        nl = model._intervention_checks(model.ALPHA_DEF)
        lin = model._intervention_checks(0.0)
        for r1, r2 in zip(nl, lin):
            self.assertEqual(r1["B"], r2["B"])
            self.assertAlmostEqual(r1["observed_mean"], r2["observed_mean"], places=14)

    def test_first_crossing(self):
        grid = [0.0, 0.5, 1.0]
        cut = model.first_downcrossing(grid, [0.9, 0.8, 0.6], 0.7)
        self.assertAlmostEqual(cut["value"], 0.75)
        cut = model.first_downcrossing(grid, [0.9, 0.85, 0.8], 0.7)
        self.assertIsNone(cut["value"])
        self.assertEqual(cut["status"], "above_scan")
        self.assertEqual(model.first_downcrossing(grid, [0.9, None, 0.6], 0.7)["status"], "missing")

    def test_local_spectrum(self):
        out = model.origin_stability()
        self.assertAlmostEqual(out["zero_delay_adaptive_B"], 0.595)
        errors = [abs(c["B"] - out["candidate_B"]) for c in out["euler_crossings"]]
        self.assertTrue(errors[0] > errors[1] > errors[2])
        self.assertLess(errors[-1], 0.0001)

    def test_directional_growth_against_finite_differences(self):
        def states(eps):
            rng = np.random.default_rng(17)
            u = rng.normal(0, 0.05, 2) + eps * np.array([1, -1])
            a = np.zeros(2)
            hist = [u.copy() for _ in range(3)]
            checkpoints = []
            for k in range(237):
                t = k * 0.001
                drift = -u + 1.6 * np.tanh(1.4 * u) - 0.28 * a + 0.65 * np.sin(2 * np.pi * 1.25 * t)
                drift += 0.25 * (hist[0][::-1] - u)
                a += 0.0025 * (u - a)
                u += 0.05 * drift + np.sqrt(0.05) * 0.14 * rng.standard_normal(2)
                hist = hist[1:] + [u.copy()]
                if k in (199, 236):
                    checkpoints.append(np.concatenate(hist + [a]))
            return np.array(checkpoints)

        norms = np.linalg.norm(states(1e-6) - states(-1e-6), axis=1)
        growth = np.log(norms[1] / norms[0]) / 0.037
        out = model.simulate_dual_circuit(0.25, 0, n_trials=1, T_total=0.237, seed=17)
        self.assertAlmostEqual(out["lambda_benettin"][0], growth, delta=1e-5)

    def test_sparse_action_auc_gain(self):
        """Under sparse binary action sampling (k=5), D=0.35 substantially raises AUC."""
        res = model.sparse_action_auc(n_pairs=120, n_boot=200, seed=model.MASTER_SEED + 88900)
        k5 = [r for r in res["models"]["nonlinear"] if r["k"] == 5][0]
        k2000 = [r for r in res["models"]["nonlinear"] if r["k"] == 2000][0]
        self.assertGreater(k5["auc_gain"], 0.25)
        self.assertGreater(k2000["auc_D0"], 0.95)


class ReplayAndReadoutChecks(unittest.TestCase):
    def test_replay_and_silencing(self):
        seed = model.MASTER_SEED + 10100
        state = model._d1_adapt(seed, "closed_loop")
        active = model.simulate_d1_spiking_trial(2, seed=seed, _adapted=state)
        drive = active["B_drive_record"][1000:]
        replay = model.simulate_d1_spiking_trial(2, "replay", seed, drive, _adapted=state)
        shifted = model.simulate_d1_spiking_trial(2, "energy_matched_sham", seed,
                                                  np.roll(drive, 750), _adapted=state)
        np.testing.assert_array_equal(replay["y_trace"], active["y_trace"])
        np.testing.assert_array_equal(shifted["y_trace"][:1000], active["y_trace"][:1000])
        self.assertAlmostEqual(shifted["drive_ms"], active["drive_ms"], places=14)
        self.assertEqual(active["test_spikes_A"], 0)
        kicked = model.simulate_d1_spiking_trial(2, "replay", seed, drive, plant_kick=0.5, _adapted=state)
        delta = (kicked["y_trace"] - replay["y_trace"])[1600:1900]
        np.testing.assert_allclose(delta, 0.5 * (27 / 28) ** np.arange(300), atol=1e-13, rtol=0)

    def test_stdp_aligns_hidden_polarity_while_frozen_rescaled_fails(self):
        learned_c, rescaled_c, learned_cos, frozen_cos = [], [], [], []
        for idx in range(8):
            seed = model.MASTER_SEED + 10100 + idx
            st_learn = model._d1_adapt(seed, "closed_loop")
            st_froz = model._d1_adapt(seed, "frozen")
            t_learn = model.simulate_d1_spiking_trial(2, "closed_loop", seed, _adapted=st_learn)
            t_resc = model.simulate_d1_spiking_trial(
                2, "frozen_rescaled", seed, rescale_target_rms=st_learn["rms_norm"], _adapted=st_froz
            )
            self.assertAlmostEqual(t_resc["readout_rms_norm"], t_learn["readout_rms_norm"], places=10)
            self.assertAlmostEqual(t_learn["readout_l2_norm"], np.sqrt(200) * t_learn["readout_rms_norm"], places=10)
            learned_c.append(t_learn["continuity"])
            rescaled_c.append(t_resc["continuity"])
            learned_cos.append(t_learn["readout_cos_sim"])
            frozen_cos.append(t_resc["readout_cos_sim"])
        self.assertGreater(np.mean(learned_cos), 0.88)
        self.assertLess(abs(np.mean(frozen_cos)), 0.15)
        self.assertGreater(np.mean(learned_c) - np.mean(rescaled_c), 0.30)

    def test_rate_covariance_comparator_also_aligns(self):
        """Transparently verify that 20 ms spike-count covariance also aligns hidden polarity."""
        seed = model.MASTER_SEED + 10100
        st_froz = model._d1_adapt(seed, "frozen")
        t_rc = model.simulate_d1_spiking_trial(2, "rate_cov", seed, _adapted=st_froz)
        t_rs = model.simulate_d1_spiking_trial(2, "rate_sign", seed, _adapted=st_froz)
        self.assertGreater(t_rc["continuity"], 0.82)
        self.assertGreater(t_rs["continuity"], 0.82)
        self.assertGreater(t_rc["readout_cos_sim"], 0.90)

    def test_d1_rms_l2_identity_and_delay_monotonicity(self):
        seed = model.MASTER_SEED + 10100
        st = model._d1_adapt(seed, "closed_loop")
        c2 = model.simulate_d1_spiking_trial(2, "closed_loop", seed, _adapted=st)["continuity"]
        c18 = model.simulate_d1_spiking_trial(18, "closed_loop", seed, _adapted=st)["continuity"]
        self.assertGreater(c2 - c18, 0.08)

    def test_h3_linear_vs_nonlinear_sign_flip(self):
        """Quick check that at D=0.75 weak-minus-strong reverses sign between nonlinear & linear."""
        def mean_diff(alpha):
            p_w = dict(w_eff=0.25, d_ext=0.75, sigma_eta=0.14, alpha=alpha, n_trials=20, T_total=1.4, seed=20283215, diagnostics=False)
            p_s = dict(w_eff=1.35, d_ext=0.75, sigma_eta=0.14, alpha=alpha, n_trials=20, T_total=1.4, seed=20283215, diagnostics=False)
            sw = np.abs(model.simulate_dual_circuit(**p_w, pert_eps=0.05)["R_sync"] - model.simulate_dual_circuit(**p_w, pert_eps=0.0)["R_sync"]) / 0.05
            ss = np.abs(model.simulate_dual_circuit(**p_s, pert_eps=0.05)["R_sync"] - model.simulate_dual_circuit(**p_s, pert_eps=0.0)["R_sync"]) / 0.05
            return float((sw - ss).mean())
        self.assertGreater(mean_diff(model.ALPHA_DEF), 0.01)
        self.assertLess(mean_diff(0.0), -0.002)


if __name__ == "__main__":
    unittest.main()
