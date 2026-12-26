# ICET 3.0 (v2.5.1) — Coupling Identification Under Input Conflict and Closed-Loop Takeover

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25647143.svg)](https://doi.org/10.5281/zenodo.25647143)
[![License: MIT / CC BY 4.0](https://img.shields.io/badge/License-MIT%20(Code)%20%2F%20CC%20BY%204.0%20(Paper)-00776E.svg)](LICENSE)

**输入冲突下的双模块耦合辨识与闭环接管：信息因果涌现理论（ICET）的计算模型与体验报告预测**

- **Author**: 李晟 (Sheng Li), Independent Researcher, Shenzhen, China
- **Version**: `v2.5.1` (2026-12-26; initial Zenodo DOI: [10.5281/zenodo.25647143](https://doi.org/10.5281/zenodo.25647143))
- **Citation (APA)**: Li, S. (2026). *Coupling Identification Under Input Conflict and Closed-Loop Takeover: Computational Models and Experience-Report Predictions of Information-Causal Emergence Theory (ICET)*. Zenodo. https://doi.org/10.5281/zenodo.25647143
- **Licenses**:
  - Code (`simulation/*.py`): **MIT License**
  - Manuscript, Figures & Simulation Outputs (`*.pdf`, `*.html`, `*.md`, `*.png`, `*.json`): **CC BY 4.0**
- **AI Assistance Disclosure**: Under author direction and approval, Antigravity (Google DeepMind) and OpenAI Codex assisted with mathematical verification, Python implementation/testing, bibliographic checks, and manuscript editing. All theoretical framing, interpretation, and scholarly responsibility rest solely with Li Sheng.

### What's New in `v2.5.1` (Theoretical & Bibliographic Refinement; Simulation Suite `v2.5.0` Unchanged)
- Added official Zenodo DOI archival reference (`10.5281/zenodo.25647143`) and citation metadata.
- Added comparative discussion & verified citations for **Bobadilla-Suarez (2026)** (*Unity requires physically enforced agreement*, PsyArXiv `doi:10.31234/osf.io/dkqep_v1` / `arXiv:2612.19061`), **Acerbi et al. (2018)**, **Lowet et al. (2017)**, and **Kraikivski (2022)**.
- Tightened the operational definition of conflict `D` to distinguish **mutually incompatible demands on the same object/attribute** from **compatible feature diversity** (e.g., red circle + blue square), requiring a compatible-diversity control arm.
- Strengthened Section 6 pre-registration criteria to test **≥3 pre-specified levels of independently calibrated `b`** on a fixed scale, distinguishing linear interaction `θ3 bd` from reciprocal-slope linear-coupling competitors (`−2k/(1+c+2b)`) and main-effect threshold shifts.

## Summary of Main Computational Results (v2.5)

1. **Experiment B1 (Delayed Adaptive Decision Model)**:
   - Exact 2 ms transverse stability boundary at the unforced origin: `B* ≈ 0.59651` (confirmed by discrete Euler spectral radius convergence: `0.596812 → 0.596661 → 0.596585`).
   - Raising conflict `D` from `0` to `0.35` widens the strongly coupled minus disconnected synchrony gap by `0.4564 [0.4374, 0.4755]` versus `0.2022 [0.1989, 0.2054]` in a matched linear control (`alpha = 0`).
   - The first delayed unilateral kick response at `353 ms` verifies signal transmission identically in both models (`alpha = 1.6` and `alpha = 0`; code tolerance `1e-13`, observed max error `< 1.7e-16`), whereas incremental response nonlinearity `ΔK` and an H3 perturbation-sensitivity sign flip (`+0.02125` nonlinear vs. `−0.00661` linear at `D = 0.75`) separate them.
   - **Sparse Binary Action-Sign Observer AUC (1,000 paired trials)**: under sparse sampling (`k = 5` timepoints), `D = 0.35` increases coupling discrimination AUC from `0.5986` to `0.9953` (`+0.3967 [0.3828, 0.4104]`), whereas dense sampling (`k = 2,000`) is already near ceiling at `D = 0` (`0.9999`).
2. **Experiment D1 (400-Neuron LIF Spiking Controller, `n = 24` paired seeds)**:
   - Pair-based multiplicative STDP (Bi & Poo 1998; Gütig et al. 2003 `mu = 1`, zero-lag omitted) produced a linear readout aligned with hidden per-seed sensory polarities (`cos = +0.916`, per-element RMS `1.117`, L2 norm `15.79`), yielding 2 ms tracking score `0.8138 ± 0.0031` and declining to `0.6870 ± 0.0073` at 18 ms.
   - Matching the RMS/L2 norm of a frozen random readout did not recover tracking (`0.3867 ± 0.2443`).
   - **Transparent Comparator**: 20 ms binned spike-count covariance (`0.8556 ± 0.0045`) and sign (`0.8545 ± 0.0039`) readouts ignoring fine intra-bin spike order also aligned polarity and scored higher, showing this task does not isolate fine spike-timing specificity.
   - Within-test-window 750 ms circular time-shifted replay (code tolerance `1e-14`, observed max `drive_ms` diff `6.94e-18`, firing rate `23.876 vs. 23.926 Hz`) dropped to `0.5006 ± 0.0037`.
   - After an unseen `+0.50` plant kick at `1.60 s`, closed-loop feedback reduced 300 ms recovery deviation RMS relative to aligned replay (`0.09954` vs. `0.10899`; paired diff `0.00945 [0.00765, 0.01125]`).
3. **Pre-Registrable Human Prediction**:
   - `logit U = θ0 + θ1 d + θ2 b + θ3 (b × d) + γ^T Z` (`θ1 < 0`, `θ3 > 0`), awaiting independent human testing.

## Reproduction

Verified environment: `Python 3.14.4`, `numpy==2.5.5`, `scipy==1.18.1`, `matplotlib==3.11.2` (see `requirements.txt`).

```bash
cd simulation
python -B -m unittest -v
python -B icet_simulation.py
```

All 6 generated outputs (`4 PNG + 2 JSON`) and their batch SHA-256 checksums are recorded in `simulation/results/manifest_sha256.json`.

## Repository Layout
- `ICET_v2.5_输入冲突下的双模块耦合辨识与闭环接管.pdf` — Final typeset v2.5 preprint PDF (portable relative-path build)
- `ICET_v2.5_输入冲突下的双模块耦合辨识与闭环接管.html` — Editable HTML source (uses relative `simulation/figures/*.png` paths)
- `ICET_v2.5_输入冲突下的双模块耦合辨识与闭环接管.md` — Editable Markdown source
- `.zenodo.json` — Automated Zenodo DOI archival metadata (`Publication / Preprint`, author `Li, Sheng`)
- `simulation/icet_simulation.py` — Complete reproducible v2.5 simulation suite (`MASTER_SEED = 20261215`)
- `simulation/test_icet.py` — 12 automated regression & mechanistic unit tests
- `simulation/results/` — Summary JSON, per-trial detailed JSON, and SHA-256 manifest
- `simulation/figures/` — 4 publication figures (300 DPI PNG)
- `CITATION.cff`, `requirements.txt`, `LICENSE`
