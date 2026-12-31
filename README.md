# ICET 3.0 · Coupling identification under input conflict and closed-loop takeover

## [完整中英文理论与检验资料 · Full theory and tests](research/README.md)

**[中文理论全文](research/THEORY.zh.md)　·　[Full theory in English](research/THEORY.en.md)　·　[中英文方法论文 PDF / Bilingual preprint](research/ICET-transfer.pdf)　·　[复核记录 / Checks](research/CHECKS.md)**

2026-12-31 · 本次更新区分意识形成、体验统一与主体延续。新论文推导跨任务报告的误差下界，并检验一种对时间尺度敏感的头皮脑电读数。所核公开数据尚不能直接判定三变量核心假说。

This update separates emergence, experiential unity and subject persistence. The companion preprint derives a cross-task error bound and checks a lag-sensitive scalp readout. The public data examined do not directly establish or refute the core hypothesis. The archived v2.5.2 release is unchanged.

## ICET 理论与证据补充稿 · Theory and evidence supplement

**[完整学说与证据边界](theory/README.md)** · [分叉容限的推导与反例](theory/tolerance/ICET_分叉容限命题.md) · [人体干预资料](theory/evidence/README.md) · [脑电预测结果](theory/validation/README.md) · [相近研究对照](theory/comparison/README.md)

2026-12-31 · [Theory and evidence](theory/README.md) covers development, experiential unity and subject continuity. The supplement includes a model-specific tolerance result, counterexamples and exploratory analyses of human data. The human datasets do not directly test co-experience. The archived v2.5.2 study below remains unchanged.

## 已归档的计算研究 · Track A v2.5.2

**输入冲突下的双模块耦合辨识与闭环接管**

李晟 / Sheng Li · Independent Researcher, Shenzhen, China · Track A v2.5.2 · 26 December 2026

[English PDF](https://github.com/598588465/ICET-3.0-Coupling-Identification-Takeover/releases/download/v2.5.2/ICET_v2.5.2_English.pdf) · [中文原稿 v2.5.1](ICET_v2.5_输入冲突下的双模块耦合辨识与闭环接管.pdf) · [复现包 Full ZIP](https://github.com/598588465/ICET-3.0-Coupling-Identification-Takeover/releases/download/v2.5.2/ICET_3.0_Track_A_v2.5.2.zip) · [发行说明 Release notes](https://github.com/598588465/ICET-3.0-Coupling-Identification-Takeover/releases/tag/v2.5.2)

[**引用本版 Cite v2.5.2**](https://doi.org/10.5281/zenodo.25649852) · [最新版本 Latest version](https://doi.org/10.5281/zenodo.25647142) · [English HTML source](English/ICET_v2.5.2_English.html)

## What does ICET predict?

ICET proposes that internal effective causal coupling, external informational divergence and endogenous noise jointly predict a system’s capacity to sustain unified experience. The stronger claim is that a calibrated model should retain predictive power across tasks and physical substrates.

This study tests coordination, coupling identification and feedback recovery in two software models. Section 6 proposes a human study of coherence reports. The study has not been preregistered or conducted. Experiential unity, the full three-way interaction and cross-substrate prediction remain open questions.

**核心假说**　系统维持统一体验的能力，可以通过内部有效因果耦合、外部信息分叉和内源噪声之间的定量关系加以预测。该关系能否跨任务和物理载体保持预测力，仍待独立检验。本文提供计算模型结果和一项人类体验报告的检验方案。

## Changes in v2.5.2

- Adds the English edition and four reproducible English figures. Simulation equations, seeds and numeric results are unchanged.
- Clarifies the coupling conditions, the distinction between feedback and replay, and the competing observer example.
- Restores the full recovery curve in the English Figure 3 and keeps its legend clear of the control data.
- Standardizes the archived JSON files on LF line endings and provides separate checksums for the English edition.

The Chinese source files are preserved for comparison. Their first-release DOI refers to [v2.5.0](https://doi.org/10.5281/zenodo.25647143). Use [v2.5.1](https://doi.org/10.5281/zenodo.25647442) to cite that specific revision, or the [series DOI](https://doi.org/10.5281/zenodo.25647142) for all versions.

**Citation**　Li, S. (2026). *Coupling Identification Under Input Conflict and Closed-Loop Takeover: Computational Models and Experience-Report Predictions of Information-Causal Emergence Theory (ICET)*. Track A, v2.5.2. Zenodo. [10.5281/zenodo.25649852](https://doi.org/10.5281/zenodo.25649852).

**Licensing and assistance**　Code is licensed under MIT. The manuscript, figures and data are licensed under CC BY 4.0. See [LICENSE](LICENSE). Antigravity and OpenAI Codex assisted with analysis checks, code, testing, literature checks, translation and editing. Sheng Li is the sole author.

## Summary of Main Computational Results (v2.5)

1. **Experiment B1 (Delayed Adaptive Decision Model)**:
   - Exact 2 ms transverse stability boundary at the unforced origin: `B* ≈ 0.59651` (confirmed by discrete Euler spectral radius convergence: `0.596812 → 0.596661 → 0.596585`).
   - Raising conflict `D` from `0` to `0.35` widens the strongly coupled minus disconnected synchrony gap by `0.4564 [0.4374, 0.4755]` versus `0.2022 [0.1989, 0.2054]` in a matched linear control (`alpha = 0`).
   - The first delayed unilateral kick response at `353 ms` verifies signal transmission identically in both models (`alpha = 1.6` and `alpha = 0`; code tolerance `1e-13`, observed max error `< 1.7e-16`), whereas incremental response nonlinearity `ΔK` and an H3 perturbation-sensitivity sign flip (`+0.02125` nonlinear vs. `−0.00661` linear at `D = 0.75`) separate them.
   - **Sparse Binary Action-Sign Observer AUC (1,000 paired trials)**: under sparse sampling (`k = 5` timepoints), `D = 0.35` increases coupling discrimination AUC from `0.5986` to `0.9953` (`+0.3967 [0.3828, 0.4104]`), whereas dense sampling (`k = 2,000`) is already near ceiling at `D = 0` (`0.9999`).
2. **Experiment D1 (400-Neuron LIF Spiking Controller, `n = 24` paired seeds)**:
   - Pair-based multiplicative STDP (Bi & Poo 1998; Gütig et al. 2003 `mu = 1`, zero-lag omitted) produced a linear readout aligned with hidden per-seed sensory polarities (`cos = +0.916`, per-element RMS `1.117`, L2 norm `15.79`), yielding 2 ms tracking score `0.8138 ± 0.0031` and declining to `0.6870 ± 0.0073` at 18 ms.
   - Matching the RMS/L2 norm of a frozen random readout did not recover tracking (`0.3867 ± 0.2443`).
   - In the same task, 20 ms binned spike-count covariance (`0.8556 ± 0.0045`) and sign (`0.8545 ± 0.0039`) readouts ignoring fine intra-bin spike order also aligned polarity and scored higher, showing this task does not isolate fine spike-timing specificity.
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
python -B english_figures.py
```

All 6 generated outputs (`4 PNG + 2 JSON`) and their batch SHA-256 checksums are recorded in `simulation/results/manifest_sha256.json`.

The English figure script uses the archived numeric arrays and writes to English/figures/. The four figures use DejaVu Sans, 300 dpi and 8.0 × 2.95 inch canvases. See the [English manifest](English/manifest.json). Library versions and fonts can change PNG bytes. Run **python verify_archive.py** on the original download before regenerating files.

## Repository Layout
- `English/` — English v2.5.2 paper, HTML source, figures and checksums
- `verify_archive.py` — Checks both file manifests
- `ICET_v2.5_输入冲突下的双模块耦合辨识与闭环接管.pdf` — Original Chinese v2.5.1 preprint PDF (portable relative-path build)
- `ICET_v2.5_输入冲突下的双模块耦合辨识与闭环接管.html` — Editable HTML source (uses relative `simulation/figures/*.png` paths)
- `ICET_v2.5_输入冲突下的双模块耦合辨识与闭环接管.md` — Editable Markdown source
- `.zenodo.json` — Automated Zenodo DOI archival metadata (`Publication / Preprint`, author `Li, Sheng`)
- `simulation/icet_simulation.py` — Complete reproducible v2.5 simulation suite (`MASTER_SEED = 20261215`)
- `simulation/test_icet.py` — 12 automated regression & mechanistic unit tests
- `simulation/results/` — Summary JSON, per-trial detailed JSON, and SHA-256 manifest
- `simulation/figures/` — 4 publication figures (300 DPI PNG)
- `CITATION.cff`, `requirements.txt`, `LICENSE`
