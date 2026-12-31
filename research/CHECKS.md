# 逐项复核与复算 / Checks and reproduction

2026-12-31 · [研究目录 / Contents](README.md) · [SHA-256](SHA256SUMS)

这里的独立检查指分别编写的算法和分开进行的文稿复核。参与复核的 AI 会话使用同一模型、工作环境和同一批源资料。没有独立实验室重复、外部同行评审或正式查重报告。计算前的本地约定不构成公开预注册。

Independent checks here mean separately implemented calculations and distinct manuscript reviews. AI sessions shared a model, environment and underlying data. There is no external laboratory replication, peer review or formal plagiarism report. Local analysis plans were not publicly preregistered.

## 理论终稿 / Final theoretical text

[中文](ICET-Full-zh.pdf)和[英文](ICET-Full-en.pdf)各 32 页。[合订本](ICET-Full-bilingual.pdf)以同一页码配对两种语言，先中文后英文。两版正文均含七章、24 个问题。附录保留变量、数学证明、思想实验的条件和文献对照。第 20 页的五项结果取自[群体计分表](../theory/validation/proxy_scores.csv)，第 25 页示例使用人为设定的报告率。定稿指本版文本及排版。科学命题的证据状态见第七章。

The Chinese and English volumes each have 32 pages. The combined volume pairs the two editions by printed page number, Chinese first. Each covers seven chapters and 24 questions. The appendices retain definitions, derivations, conditions for thought experiments and comparisons with earlier work. Page 20 uses the first five rows of the [group scores](../theory/validation/proxy_scores.csv). The report rates on page 25 are illustrative. Finality refers to the text and layout. Chapter 7 discusses the status of the evidence.

## 按文件核验 / Checks by file

下列十节文稿审读记录对应[发布时的版本](https://github.com/598588465/ICET-3.0-Coupling-Identification-Takeover/tree/2adf3b55246abb191d5c7947dd8dfa4dd7d77aee/research)。当前中英文正文按七节展开，补入作者讨论中的思想实验及其限定条件，文末保留九项展开阅读、原有公式及文献。检验建议与已有结果分列，思想实验不计为新增实验。论文 PDF、程序和结果文件沿用发布时的版本。

The ten-section review below refers to the linked publication snapshot. The seven-section edition incorporates the author’s thought experiments and qualifications. Proposed tests are separate from completed findings. Nine expandable sections retain the equations and original sources. The paper, code and result files are unchanged.

- **THEORY.zh.md · THEORY.en.md**　两次通读比对十节主张、数学条件和来源。核对双模块模型的正态解、容限单调性及边界，保留旧稿的正交互检验，明列 U 的含义变化。核对完全对称分支的额外假定、Wu 的承载过程延续与主体数判断。 / Cross-read all ten sections, equations and references. Checked the Gaussian model, tolerance conditions, the earlier interaction test, the revised U, symmetric branching and the distinction between a carrying process and subject count.
- **DATASETS.md**　第二轮回查九项资料的证据范围。已修正双眼竞争资料中等显著时可双按、混合报告区块的按键规则。第九项仅核到元数据。 / Rechecked evidence levels and key instructions, including dual responses at equal salience. Item nine remains metadata only.
- **ICET-transfer.html · ICET-transfer.pdf**　对照源文、两套推导、人级汇总和引文，检查两种语言表格、11 页排版及链接。第 1–5 页中文，第 6–10 页英文，第 11 页共用来源。 / Compared source, equations, aggregates, references and translated tables. Inspected all eleven rendered pages. The last page is shared.
- **analysis/bounds.py · recheck_bounds.py**　分数运算、达到常数界的例子、不能达到的例子、反序反例、十万组合成检验。消元与显式潜变量两种规划在 136 组随机点集上最大差约 2.22 × 10⁻¹⁶，另查 96 组区间。共用 SciPy/HiGHS。 / Exact examples, 100,000 synthetic tests and two LP formulations using the same solver. The largest gap was about 2.22 × 10⁻¹⁶ in 136 comparisons, with 96 additional interval checks.
- **analysis/plan.zh.md · get_eeg.py**　原约定保留字节摘要。固定 NEMAR 清单并校验元数据，按范围获取 80 个脑电前缀共 790,273,472 字节。一段因触发间长间隔超过初版 24 MB 下载限制，放宽传输上限后全部纳入，未改时窗。前缀无源站独立整段摘要，记录合并摘要用于复算。 / Original plan digest preserved. Pinned manifest and verified metadata. Retrieved 80 prefixes totaling 790,273,472 bytes. One exceeded the initial 24 MB transport cap. Raising that cap restored coverage without changing windows. Prefixes have a combined reproduction digest, not full-file source checksums.
- **analysis/sensor_test.py · recheck_sensor.py · results.json**　逐时中心化与全试次对差积独立复算。80 次访问共核对 5,997 个状态事件，720 个字母流触发直接核对。每段第十个触发恰在前缀之外，以时标和长度核对。主分析 28 人 559 窗，已用 12 人 240 窗分列。同队列，不能算两次独立实验。 / Centering and pairwise differences agreed. Verified 5,997 status events including 720 stream onsets. The last onset per visit was checked against prefix length and event time. The 28 additional participants and 12 earlier participants belong to the same study.
- **analysis/frequency.py · verify.py**　事后固定窗，单频删除用离散傅里叶、正余弦最小二乘及独立试次差投影复算。原始及分别去除 46、48、50、52、54 Hz 后，负值人数为 19、20、20、14、14、14。独立复算中位数最大差小于 10⁻¹²。频率处理会改变协方差。 / Post hoc Fourier removal, least squares and a separate trial-difference projection agreed on all six counts. Median differences were below 10⁻¹². Frequency processing changes covariance.
- **behavior/plan.md · behavior.py · group.csv · README.md**　核对条件顺序、两组资料摘要、重复时间戳及长缺口。按临界时刻积分、无放回递推和周期对求和，复核全部 20 行至七位小数。原方案 20 对与事后覆盖复核 19 对并列。 / Checked source order, digests, duplicates and coverage. Independent change-point integration, without-replacement recursion and cycle comparisons reproduced all 20 rows at seven decimals. Coverage screening was post hoc.
- **README.md · CHECKS.md · SHA256SUMS**　对照原表与程序输出，检查相对链接及文件清单。摘要清单排除其自身。 / Summary claims checked against tables and program outputs. Check relative links and file coverage. The checksum list excludes itself.

## 在 research 目录运行 / Run from research

Python 3.14.4 · NumPy 2.5.5 · SciPy 1.18.1 · requests 2.34.2. Use a fresh environment. Do not use Python optimization flags. Keep the raw cache outside the repository.

~~~sh
python -m pip install numpy scipy requests
python -B analysis/verify.py
python -B analysis/get_eeg.py --cache ../../icet-eeg-cache
python -B analysis/verify.py --cache ../../icet-eeg-cache
python -B analysis/recheck_sensor.py --cache ../../icet-eeg-cache --qc
python -B analysis/frequency.py --cache ../../icet-eeg-cache
python -B behavior/behavior.py
~~~

前两个检验程序可从 [NEMAR 清单](https://data.nemar.org/on001810/v1.0.0/manifest.json)定位源文件。脑电采集脚本需联网，之后的复核可离线。行为程序重新获取公开行为资料并覆盖本地 group.csv，建议在副本运行。源码固定随机种子与取整规则。请保留所有设置，勿选择最显著者替代主结果。

The EEG downloader uses the linked manifest. Later EEG checks run offline. Run the behavioral script on a copy as it fetches public data and rewrites group.csv. Seeds and rounding are in the code. Report all settings and keep the planned endpoint separate from exploratory checks.
