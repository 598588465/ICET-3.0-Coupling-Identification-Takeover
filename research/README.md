# ICET　信息因果涌现理论 / Information-Causal Emergence Theory

李晟 · Sheng Li · [ORCID](https://orcid.org/0009-0001-2110-3469) · 2026-12-31 · Research supplement 1.0

**[中文完整理论](THEORY.zh.md)　|　[Complete theory in English](THEORY.en.md)　|　[中英文方法论文 / Bilingual preprint](ICET-transfer.pdf)**

> 一个系统维持统一体验的能力，可以通过其内部有效因果耦合、外部信息分叉和内源噪声之间的定量关系加以预测，并且这种关系能够跨越不同任务及物理载体保持可预测性。

在内源噪声、时序、可见度等条件可比时，ICET 预测更强的内部双向纠偏能力能提高维持统一体验的外部分叉容限。听见声音并看见口型，即使知道两者不同步，仍可能属于同一次体验。判断两者是否同源、能否同时答对两道题、两个系统的行为是否协调，都不足以代替这个问题。

ICET proposes that the ability to sustain experiential unity can be predicted from effective internal causal coupling, divergence of external information and endogenous noise. It predicts transfer across tasks and physical substrates. At comparable noise, timing and visibility, stronger internal corrective coupling should allow greater input divergence. Perceiving a mismatch between a voice and moving lips can coexist with experiencing both together.

## 读者指南 / Reading guide

|问题 / Question|可核查的材料 / Material|证据边界 / Scope|
|---|---|---|
|怎样形成意识，主体能否复制、分支、融合或更换载体？ / Emergence and persistence|[中文](THEORY.zh.md) · [English](THEORY.en.md)|十节完整论述。发育、身份与伦理主张有不同证据要求。 / Ten sections distinguish development, identity and ethics.|
|两项任务至少要容许多大偏差？ / How much transfer error is unavoidable?|[PDF](ICET-transfer.pdf) · [HTML source](ICET-transfer.html) · [数学复核 / Proof checks](analysis/recheck_bounds.py)|条件定理和反例。构造概率不来自实验。 / Conditional results and synthetic examples.|
|是否已有足够的公开人类资料？ / Are suitable public human data available?|[九项资料逐项核查 / Nine candidate sources](DATASETS.md)|在本次筛查范围未核实到同时满足四项条件的直接资料。不能据此断言这类数据不存在。 / None verified in this targeted screen.|
|头皮读数能否直接套入简化模型？ / Is the simple scalp mapping stable?|[汇总 / Results](analysis/results.json) · [独立实现 / Second implementation](analysis/recheck_sensor.py)|28 人新增波形中，主设定有 19 人读数为负，短、长延迟为 0 和 9 人。有限记录的结果对设置敏感。 / The sign depends on lag. No direct test of unity.|
|两人动作是否更容易辨别？ / Does conflict aid feedback classification?|[双人敲击行为 / Tapping](behavior/README.md)|排查覆盖缺口后保留 19 对，视觉合并视角 AUC 增量 +0.1119。未估计脑内因果作用。 / Behavioral ranking only, no EEG or subjective endpoint.|
|怎样复算？ / How can I check this?|[检验说明 / Audit and commands](CHECKS.md) · [文件摘要 / Checksums](SHA256SUMS)|同一批源数据的独立算法复算。未获外部实验室重复或同行评审。 / Separate implementations on shared data. No external replication or peer review.|

## 与原研究的关系 / Relation to earlier work

[原计算研究 v2.5.2](https://doi.org/10.5281/zenodo.25649852) 第 6 节的 U 是报告概率。本稿以 U 表示潜在共同在场概率，p 表示可判定试次的肯定报告概率。新稿单列两者的联系条件，保留原研究的符号与检验历史。跨任务报告误差界要求稳定的任务内报告规则。它也适用于符合相同假设的其他理论，不构成全球唯一性证明。模型容限命题、统计交互项、跨任务迁移和跨物理载体迁移须分别检验。

In [v2.5.2](https://doi.org/10.5281/zenodo.25649852) §6, U was a report probability. Here U refers to latent co-experience and p to affirmative reports among judgeable trials. The relationship requires additional assumptions. The bound applies to any account meeting the stable-report and matching assumptions. It confers no claim of exclusive priority. Tolerance, a regression interaction, transfer to other tasks and transfer to other substrates require separate tests.

[此前的模型、反例与五项预测结果 / Earlier evidence](https://github.com/598588465/ICET-3.0-Coupling-Identification-Takeover/tree/005f70c07201e22a41eab8eb325854fdf62c3e6a/theory)　·　[原始归档 / Archived release](https://github.com/598588465/ICET-3.0-Coupling-Identification-Takeover/releases/tag/v2.5.2)

理论由李晟提出。AI 参与整理、翻译、推导、编程和复核。资料均为二次分析，不含个人级数据。此目录手稿、图和原创汇总沿用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，本目录原创 Python 代码采用仓库 [MIT 许可条文](../LICENSE)。第三方数据和文献遵循各自条款。

Sheng Li proposed ICET. AI assisted with editing, translation, derivations, programming and checks. This supplement contains secondary analyses and no participant-level records. Original text, graphics and summaries are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original Python code in this directory uses the [MIT terms](../LICENSE). Third-party works retain their own terms.
