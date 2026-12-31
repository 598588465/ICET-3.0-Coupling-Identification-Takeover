# ICET 研究证据与复算资料

**[中文理论正文](THEORY.zh.md)** · **[Theory in English](THEORY.en.md)** · [返回首页](../README.md)

理论全文围绕形成、统一和延续展开。这里集中列出[第三节的定量预测](THEORY.zh.md#三-统一体验)所涉及的数据与计算。[第七节](THEORY.zh.md#七-证据与检验)另列尚未完成的检验。

[中英合订本 · Bilingual PDF](ICET-Full-bilingual.pdf) · [中文终稿 PDF](ICET-Full-zh.pdf) · [English PDF](ICET-Full-en.pdf)

The full account covers emergence, unity and persistence. The data here relate to [section 3](THEORY.en.md#3-experiential-unity). [Section 7](THEORY.en.md#7-evidence-and-tests) separates proposed tests from completed studies.

ICET 预测，在其他条件可比时，增强内部有效因果耦合能提高维持统一体验的外部信息分叉容限。要直接检验这一点，既要确认内部耦合的变化，也要问参加者两项内容是否共同出现在同一次体验里。

**目前核查的公开人体数据还缺少这样的直接检验。** 下表列出已经回答的较小问题，以及各项结果的适用范围。

## 人体数据告诉了我们什么

| 问题 | 研究结果 | 资料 |
| --- | --- | --- |
| 脑电指标能提高行为预测准确性吗？ | 五项主任务中，加入所测指标后平均 Brier 误差均未下降。这些行为标签没有直接测量体验统一性。 | [五项任务的结果](../theory/validation/README.md) |
| 脑电读数能稳定地代入简化模型吗？ | 在新增的 28 人中，主设定有 19 人读数为负。改用较短和较长延迟后分别为 0 人和 9 人。这个读数对延迟设置敏感。 | [结果](analysis/results.json) · [第二套算法](analysis/recheck_sensor.py) |
| 两人节拍的差异能帮助辨别他们看到了谁的动作吗？ | 排除严重记录缺口后保留 19 对。合并两个视角，分类 AUC 增加 0.1119。这里测量的是动作和视觉反馈。 | [行为分析与复算](behavior/README.md) |
| 现有资料能直接回答核心问题吗？ | 本次筛查的九项资料中，尚未核实有一项能同时满足全部条件。 | [逐项筛查](DATASETS.md) · [早期人体干预资料](../theory/evidence/README.md) |

## 两项数学结果各自说明什么

1. **容限怎样变化。** 在指定的双模块模型中，耦合增强使模块能够在更大的恒定输入差下保持协调。时序反例说明，只用平均分歧会遗漏重要变化。见[模型推导与反例](../theory/tolerance/ICET_分叉容限命题.md)。
2. **跨任务预测能容许多大误差。** 在任务间条件匹配、各任务内报告规则稳定等假定下，可以给出报告预测误差的下界。论文中的构造概率用于说明数学性质。见[预印本](https://doi.org/10.5281/zenodo.25830829) · [双语 PDF](ICET-transfer.pdf) · [HTML 源文件](ICET-transfer.html) · [推导复核](analysis/recheck_bounds.py)。

<details>
<summary>如何理解两个版本中的 U、p 和 Q</summary>

[计算研究 v2.5.2](https://doi.org/10.5281/zenodo.25649852) 第 6 节用 U 表示报告单一连贯体验的概率。后续理论稿区分潜在的共同体验概率 U 和可判定试次中的肯定报告率 p，两者之间的关系取决于报告误差和试次筛选。双模块的协调概率另记为 Q。原稿的检验沿用原定义。

容限位移、统计交互项、跨任务迁移和跨物理载体迁移须分别检验。误差下界同样适用于满足假定的其他理论。

</details>

## 如何复核

[复算命令与逐项检查](CHECKS.md) · [本目录文件校验值](SHA256SUMS) · [早期模型与证据](../theory/README.md) · [论文发布时的资料快照](https://github.com/598588465/ICET-3.0-Coupling-Identification-Takeover/tree/2adf3b55246abb191d5c7947dd8dfa4dd7d77aee/research)

不同程序复算的是同一批资料。尚无独立实验室重复或外部同行评审。

<details>
<summary>English guide to the evidence and reproduction files</summary>

The available human studies do not directly test the prediction that stronger effective internal coupling increases tolerance for divergent inputs while preserving co-experience.

- [Five behavioral tasks](../theory/validation/README.md) showed no decrease in mean Brier error after adding the EEG proxy. In a [separate sensor analysis](analysis/results.json), 19 of 28 additional participants had a negative reading at the primary lag. The counts were 0 and 9 at the shorter and longer lags.
- [Tapping behavior](behavior/README.md) improved classification of visual feedback by 0.1119 AUC in 19 pairs after a coverage check. [Nine candidate sources](DATASETS.md) were screened for direct evidence. None was confirmed to meet all criteria in this search.
- [Model coordination](../theory/tolerance/ICET_分叉容限命题.md) and the [bound on report prediction error](https://doi.org/10.5281/zenodo.25830829) address different outcomes. The bound assumes matched conditions and stable reporting rules within tasks. The examples use constructed probabilities.
- In [v2.5.2](https://doi.org/10.5281/zenodo.25649852) §6, U was a report probability. In this account U refers to latent co-experience, p to affirmative reports on judgeable trials and Q to model coordination. Tolerance, a regression interaction and generalization to new tasks and substrates require separate tests.
- [Reproduction instructions](CHECKS.md) document calculations using separate implementations on shared data. There is no external laboratory replication or peer review.

</details>

<details>
<summary>署名与使用许可 · Authorship and licensing</summary>

理论由李晟提出。AI 参与整理、翻译、推导、编程和复核。资料均为二次分析，不含个人级数据。此目录手稿、图和原创汇总沿用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，本目录原创 Python 代码采用仓库 [MIT 许可条文](../LICENSE)。第三方数据和文献遵循各自条款。

Sheng Li proposed ICET. AI assisted with editing, translation, derivations, programming and checks. This supplement contains secondary analyses and no participant-level records. Original text, graphics and summaries are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original Python code in this directory uses the [MIT terms](../LICENSE). Third-party works retain their own terms.

</details>
