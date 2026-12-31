# 只看五个时点，能否辨别两人是否能看到对方的动作？

**两人敲击行为的探索性二次分析 · Human tapping and sparse observation**

节拍分歧较大时，根据两人的敲击记录更容易区分屏幕上显示的是自己的手还是对方的手。**本文优先解读排除严重记录缺口后的 19 对。** 两视角等权时，五次抽样的排序 AUC 由 0.6260 升至 0.7379，增加 0.1119，95% 区间为 [0.0551, 0.1703]。原方案的 20 对结果也保留在下表。两行共享数据，不能算两次独立验证。

[ICET v2.5.2 表 4](https://github.com/598588465/ICET-3.0-Coupling-Identification-Takeover/blob/v2.5.2/English/ICET_v2.5.2_English.html)的 B1 实验用动作符号不一致的比例区分两个软件模块的强耦合与断开。本分析沿用评分方向，提出用真人敲击相位的前后半周定义动作符号。这里的 B1 是实验编号，与其他分析中的脑电指标 B1 含义不同。两组数据均只使用行为文件，未测脑内因果耦合或意识统一性。

[计算前约定 / Analysis plan](plan.md) · [全部 20 行汇总 / All results](group.csv) · [复算代码 / Code](behavior.py)

## 五次抽样，宽档 / Five samples, wide bins

|资料 / Study|条件 / Context|配对数 / Dyads|低 / Low AUC|高 / High AUC|高减低 / Gain [95% CI]|增益为正的配对数 / Positive|
|---|---|---:|---:|---:|---:|---:|
|2026 覆盖复核 / Coverage|合并 / Pooled|19|0.6260|0.7379|+0.1119 [0.0551, 0.1703]|16|
|2026 覆盖复核 / Coverage|第一视角 / 1P|19|0.6176|0.7692|+0.1516 [0.0945, 0.2082]|17|
|2026 覆盖复核 / Coverage|第二视角 / 2P|19|0.6344|0.7066|+0.0722 [0.0005, 0.1435]|13|
|2026 原方案 / Original|合并 / Pooled|20|0.6212|0.7234|+0.1021 [0.0446, 0.1622]|16|
|2026 原方案 / Original|第一视角 / 1P|20|0.6167|0.7589|+0.1421 [0.0854, 0.1998]|17|
|2026 原方案 / Original|第二视角 / 2P|20|0.6257|0.6878|+0.0621 [−0.0086, 0.1332]|13|
|2021 补充 / Additional|视觉 / Visual|14|0.6076|0.7049|+0.0973 [0.0211, 0.1791]|9|
|2021 补充 / Additional|听觉 / Auditory|14|0.5648|0.5876|+0.0228 [−0.0093, 0.0538]|8|

各列独立舍入，差值由未舍入的 AUC 计算。Columns are rounded independently. Gains use unrounded AUC values.

## 怎样计分

两人跟随不同节拍器敲击。2026 年比较看自己的手和看对方的手，第一、第二视角分别计分。2021 年另按视觉与听觉区分有无伙伴反馈。每条件 10 个漂移周期，取第 2 至 9 周期。按计划节拍相位差分档，小于 π/2 为低，其余为高。窄档另取小于 π/4 和不低于 3π/4 两端。

**时标。** 两批统一采用每周期 39.000 秒的名义网格，分析区间为 [39, 351) 秒。原研究描述 10 个周期共约 390 秒。2026 年作者[预处理脚本第 79 行](https://github.com/mattiaRosso92/Oscillatory_Dynamics_Joint_Action/blob/61873a733aa113f606734752552e66fdb73ffa63/Preprocessing_TapSwap_pipeline.m#L79)采用 39.008 秒的分段长度，[分析脚本第 46 行](https://github.com/mattiaRosso92/Oscillatory_Dynamics_Joint_Action/blob/61873a733aa113f606734752552e66fdb73ffa63/NeuralEntrainment_TapSwap_pipeline_v2.m#L46)写总长 390.080 秒。本表沿用事先约定的近似时标，未从逐次节拍事件重建实际相位。

**排序。** 在 1 毫秒网格上，相邻敲击间隔的前、后半段赋予不同符号。在同一对、同一视角或模态、同一分歧档内，从有与没有伙伴反馈的周期各独立无放回抽五个时点，比较两人符号不一致的次数。无伙伴反馈时次数更多记 1 分，平局记半分。对超几何分布求期望，等权比较 8 × 8 个周期组合。AUC 是排序得分的期望，0.5 为机会水平。它与分类准确率的含义不同。按对等权计算高减低，按整对有放回重抽 20,000 次，种子 20261231，报告百分位区间。

## 数据覆盖与结论边界

1. **时间戳重复。** 初跑误把同一毫秒重复视作整对无效，仅留下 3 对，初算增益 +0.1569 不用于推断。160 条 2026 年序列中有 29 条含共 34 个重复，未见时间逆序。看到初算后合并精确重复。保留重复并按右侧索引，配合整数组合数计算，复得相同的五点合并结果。
2. **长缺口。** 20 对都通过了首尾覆盖检查。其后发现一对在第二视角无伙伴反馈条件下，两路敲击时间戳分别跨越约 205 秒与 229 秒，对应的节拍器记录也提前结束。若把整段当成两个相邻真实敲击之间的一个动作周期，可能产生人为的相位关系。查看缺口后追加覆盖规则，任一与分析窗相交的敲击间隔达到半个名义漂移周期（19.5 秒），整对退出覆盖复核。因此 `2026-covered` 保留 19 对，`2026` 保留原方案 20 对供对照，`2021` 的 14 对均通过。此项复核属于事后修订，不能排除更短的漏记。
3. **敏感性。** 19 对合并视角时，改用 1 或 20 个时点，增益分别为 +0.0645 和 +0.1226，五点窄档为 +0.1575。20 对的对应增益为 +0.0588、+0.1113 和 +0.1421。第二视角五点宽档区间由跨零变为下界仅 +0.0005，对纳入规则敏感。2021 年视觉宽档方向一致，听觉宽档区间跨零，听觉窄档为 +0.0674 [0.0091, 0.1246]。辅助检验均未作多重校正。
4. **解释。** 这是在既知任务条件下对评分方法的迁移检查。分歧与周期内的时间同步变化，动作符号依赖下一次敲击，限于离线使用。一般节律牵引、注意和动作误差都可能贡献效应。原研究已分析节拍漂移与同步，本结果无法确定 ICET 独有的机制。

## English account

**Main finding.** With greater metronome discrepancy, a sparse observer could more readily rank trials by whether partners had visual access to each other's movements. We emphasize the 19 dyads that passed a post hoc coverage check. The mean AUC across perspectives rose from 0.6260 to 0.7379, a gain of 0.1119 [0.0551, 0.1703]. The original 20-dyad result is retained above. These analyses share observations. The label B1 refers to the computational experiment in Table 4 of ICET v2.5.2. This extension uses only tapping timestamps. It does not measure EEG, effective coupling within a brain or experiential unity.

**Method.** Each partner followed a different metronome. We compared viewing one's own versus the partner's hand separately by perspective in 2026, and the availability of visual or auditory feedback in 2021. We retained cycles 2–9 of 10 and used the planned 39.000-second grid for both cohorts, covering [39, 351) seconds. This approximates the nominal phase schedule. The 2026 authors' preprocessing script uses 39.008-second epochs and their analysis script lists a 390.080-second session, as linked above. We did not reconstruct actual phase from individual metronome events.

The two halves of each intertap interval had opposite binary signs on a 1-ms grid. Planned phase discrepancy below π/2 defined the low bin, with the remainder in the high bin. Narrow bins used values below π/4 and at least 3π/4. For each dyad, context and bin, the observer independently sampled five times without replacement within each feedback and control cycle. More sign mismatches in the control scored one, a tie one half. The AUC is the expected ranking score, with chance at 0.5. We integrated hypergeometric count probabilities and gave equal weight to all 8 × 8 cycle combinations. We averaged perspectives within dyad and resampled intact dyads 20,000 times with seed 20261231 for percentile intervals on the high-minus-low difference.

**Changes to the plan.** An initial implementation rejected repeated timestamps and retained only three dyads, giving a preliminary gain of +0.1569. We found 34 exact repeats in 29 of 160 series and no reversed timestamps. We then collapsed duplicates. Retaining tied timestamps with right-sided indexing and using integer combinations reproduces the pooled five-sample estimates.

All 20 dyads passed endpoint checks. A later inspection identified gaps of approximately 205 and 229 seconds in the two tapping series of one dyad during second-person control. Both metronome streams also ended early. Interpolating across such gaps can create artificial phase relations. We therefore added a post hoc check excluding an entire dyad if any intertap interval overlapping the analysis window reached half a nominal drift cycle (19.5 seconds). This left 19 dyads in 2026 and all 14 in 2021. Shorter recording gaps may remain. The local plan followed inspection of the source studies and file structure and was not publicly preregistered.

**Sensitivity and limits.** With one sample, twenty samples and five samples in narrow bins, the 19-dyad pooled gains were +0.0645, +0.1226 and +0.1575. The corresponding 20-dyad gains were +0.0588, +0.1113 and +0.1421. The second-person wide-bin interval crossed zero in the original sample and barely excluded it after the coverage check. In 2021 the visual estimate had the same direction. The auditory wide-bin interval included zero, while narrow bins gave +0.0674 [0.0091, 0.1246]. Secondary intervals are unadjusted. Phase discrepancy varies with cycle time. Interpolation requires a future tap, limiting the score to offline use. Ordinary rhythmic entrainment, attention or motor errors could contribute to these effects.

## 来源与运行 / Sources and reproduction

- [Rosso 等，2026](https://doi.org/10.1111/nyas.70314) · [Zenodo 20492602](https://zenodo.org/records/20492602) · [Condition order](https://github.com/mattiaRosso92/Oscillatory_Dynamics_Joint_Action/blob/61873a733aa113f606734752552e66fdb73ffa63/NeuralEntrainment_TapSwap_pipeline_v2.m#L58). CC BY 4.0. 取 `tapping_processed.mat` 前 681,674 字节，包含完整事件数组。Only the prefix containing complete event arrays is read. The source has behavioral records for 20 dyads. Its EEG analysis uses 18.
- [Rosso 等，2021](https://doi.org/10.1038/s41598-021-96054-8) · [Dataset_S1.mat](https://github.com/mattiaRosso92/2021_Modality-specific_attractor_dynamics-/blob/007baf186cb8c6e2a89fad14f8d55fa5843955a0/Dataset_S1.mat) · [Condition order](https://github.com/mattiaRosso92/2021_Modality-specific_attractor_dynamics-/blob/007baf186cb8c6e2a89fad14f8d55fa5843955a0/Script%20S1.m#L55). 2021 年样本单独计分。The studies are scored separately.
- 在本目录联网运行。程序仅在内存中读取原始数据，核验 SHA-256 后写回 `group.csv`。Requires network access. The script checks the source bytes against SHA-256 digests and writes only `group.csv`. Tested with Python 3.14.4, NumPy 2.5.5, SciPy 1.18.1 and requests 2.34.2.

~~~sh
python -m pip install numpy scipy requests
python -B behavior.py
~~~
