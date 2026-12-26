# 输入冲突下的双模块耦合辨识与闭环接管：信息因果涌现理论（ICET）的计算模型与体验报告预测

**Coupling Identification Under Input Conflict and Closed-Loop Takeover: Computational Models and Experience-Report Predictions of Information-Causal Emergence Theory (ICET)**

- **作者（Author）**：李晟（Sheng Li）
- **单位（Affiliation）**：独立研究者，中国深圳（Independent Researcher, Shenzhen, China）
- **版本与日期**：Preprint Manuscript `v2.5.1` · 2026 年 12 月 26 日（Zenodo 首发 DOI：[10.5281/zenodo.25647143](https://doi.org/10.5281/zenodo.25647143)）
- **开源代码与许可**：代码（`simulation/*.py`）采用 **MIT 许可**；正文、图件与数据采用 **CC BY 4.0**。仓库位于 [598588465/ICET-3.0-Coupling-Identification-Takeover](https://github.com/598588465/ICET-3.0-Coupling-Identification-Takeover)（仿真套件 `v2.5.0` 未改动，主种子 `20261215`，12/12 单测通过，SHA-256 校验清单一致）。
- **边界声明**：本文 Stage 1 计算结果检验软件模型中的同步、耦合辨识与闭环跟踪，不构成对主观体验或物理湿件的实证验证。

---

## 摘　要

内部有效耦合可能影响分布式系统在输入冲突下维持协调的能力。在裂脑研究、共同驱动同步与组织不变性等既有工作的基础上，信息因果涌现理论（ICET）提出一项聚焦假说，并给出两组可复现计算模型与一项待独立验证的人类体验预测。在双模块时延决策模型（实验 B1）中，本文解析证明了默认参数下无外力原点的横向线性稳定边界 $B^* \approx 0.59651$（与离散欧拉谱半径收敛一致）及零时延受迫均方误差上界（$B > 0.620$）。将反向冲突幅度 $D$ 从 $0$ 增至 $0.35$，强耦合与断联组的平均同步度差扩大 $0.4564$（95% CI $[0.4374, 0.4755]$），匹配线性对照（仅移除 $\tanh$ 项，$\alpha=0$）亦同向扩大 $0.2022$；单侧延迟干预（$353\text{ ms}$ 首响应）在两模型中完全一致，用于校验传递延迟与边权重，而单位冲突响应变化 $\Delta K$ 及微扰敏感度方向反转区分了这两个模型。进一步针对仅见离散动作符号的外部观察者（1,000 对轨迹）表明：在稀疏采样下（如 5 个随机时点），冲突探针将极端耦合辨别 AUC 从 $0.5986$ 提升至 $0.9953$（净增 $0.3967$）；但在密集观测下（2,000 点），零冲突基线已接近上限（$\text{AUC} = 0.9999$）。

在独立的 400 神经元脉冲控制网络（实验 D1）中，为模块 B 赋予解码器未知的随机置换感觉极性，以受时序依赖可塑性启发的成对乘性 STDP 投影构造线性读出。保留目标误差反馈并静默原模块后（$n=24$ 配对种子），$2\text{ ms}$ 单程延迟的平均跟踪得分为 $0.8138 \pm 0.0031$，$18\text{ ms}$ 降至 $0.6870 \pm 0.0073$；按学习后均方根幅度缩放的冻结随机读出仍失败（$0.3867 \pm 0.2443$）。需透明指出，忽略精细脉冲顺序的 $20\text{ ms}$ 分窗脉冲计数协方差读出在本任务中同样实现对齐并取得更高得分（$0.8556 \pm 0.0045$），因此本任务尚不能隔离精细脉冲时序的特异作用。未预录外扰（$+0.50$）出现后，实时闭环较同相回放显著降低了 $300\text{ ms}$ 窗口恢复误差（RMS $0.0995$ vs. $0.1090$）。最后，本文给出可预注册的逻辑回归交互预测：独立标定的跨侧传递强度将调节输入冲突与连贯体验报告之间的关系；该预测有待在新被试群体中实证检验。

**关键词**：信息因果涌现理论（ICET）；输入冲突；耦合辨识；时延稳定性；脉冲神经网络；STDP 读出；同相回放；体验报告预测

---

## Abstract

Internal effective coupling may govern how distributed systems maintain coordination under divergent inputs. Building on split-brain studies, common-input synchronization, and organizational invariance, Information-Causal Emergence Theory (ICET) formulates a focused computational and empirical framework. In a dual-module delayed decision model (Experiment B1), we prove the exact 2 ms transverse linear stability boundary at the unforced origin, $B^* \approx 0.59651$ (confirmed by discrete Euler spectral convergence), and a zero-delay forced mean-square error bound ($B > 0.620$). Raising input conflict $D$ from $0$ to $0.35$ widens the strongly coupled minus disconnected mean synchrony gap by $0.4564$ $[0.4374, 0.4755]$, versus $0.2022$ in a matched linear control (removing only the $\tanh$ term, $\alpha=0$). The first delayed unilateral response at 353 ms verifies signal transmission identically in both models, whereas incremental response nonlinearity $\Delta K$ and a perturbation-sensitivity sign flip separate them. For an observer seeing only binary action signs (1,000 paired trials), input conflict substantially improves coupling discrimination under sparse sampling (e.g., 5 timepoints: AUC $0.5986 \to 0.9953$, gain $+0.3967$), whereas dense sampling (2,000 points) already approaches ceiling at zero conflict ($\text{AUC} = 0.9999$).

In a separate 400-neuron LIF spiking controller (Experiment D1), pair-based multiplicative STDP produced a linear readout aligned with hidden per-seed sensory polarities. Under retained error feedback and silencing of Module A ($n=24$ paired seeds), 2 ms per-path delay achieved tracking score $0.8138 \pm 0.0031$, declining to $0.6870 \pm 0.0073$ at 18 ms. Matching the RMS/L2 norm of a frozen random readout did not recover tracking ($0.3867 \pm 0.2443$). Crucially, 20 ms binned spike-count covariance readouts ignoring fine spike order also aligned polarity and scored higher ($0.8556 \pm 0.0045$), showing that this task does not isolate fine spike-timing specificity. After an unseen $+0.50$ plant kick, closed-loop feedback reduced 300 ms recovery RMS deviation relative to aligned replay ($0.0995$ vs. $0.1090$). Finally, we specify a falsifiable, pre-registrable interaction model predicting that independently calibrated coupling moderates reported experiential unity under graded conflict—a hypothesis awaiting human empirical testing.

**Keywords**: Information-Causal Emergence Theory (ICET); Input Conflict; Coupling Identification; Delay Stability; Spiking Networks; Pair-Based STDP; Aligned Replay; Pre-Registrable Prediction

---

## 1. 学术渊源、代表性先例与定位边界

当两个决策模块在相同外部输入下作出一致选择时，外部观察者如何分辨这种一致来自内部因果交互，还是来自外部输入本就同源？在既有裂脑、神经同步、跨半球干预与意识统一研究的基础上，李晟提出信息因果涌现理论（ICET）综合假说，将共同输入在限定条件下掩盖内部断联的现象称为**同源锁步（homologous lockstep）**，聚焦检验如下待验预测：**独立标定的跨侧有效传递强度调节分级输入冲突与连贯体验报告曲线的斜率，并探索该关系能否跨任务预测闭环接管中的延迟容限**。表 1 列出本次文献检索中识别的代表性先例（含同期近邻预印本 Bobadilla-Suarez 2026 [41]）与术语边界（注：范围性筛选不宣称穷尽全球全部先例）。

**表 1　ICET 各组成主张的代表性公开先例、术语边界与本稿（v2.5.1）定位**

| 主张与模块 | 本次检索识别的代表性先例 | 术语界定与本稿增量定位 |
| --- | --- | --- |
| **T1 因果组织与“因果涌现”术语** | Chalmers (1995) 组织不变性 [1]；Tononi (2004, 2016) 与 IIT 4.0 (2023) [2–4]；Chang 等 (2020) 信息闭包理论 ICT [5]；Popiel 等 (2020) 临界涌现 [6]；Hoel 等 (2013) 有效信息因果涌现 [7]。 | 本文“涌现”指拟解释的高层次体验现象，**未计算** Hoel 等 (2013) 跨尺度有效信息（EI）；T1 保留为待检验理论前提，本文未作物理载体检验。 |
| **T2/T3 裂脑共同驱动、连接阈值与跨侧知觉** | Sperry (1977) 双侧重复输入致行为难辨 [8]；Sergent (1986) 冲突下皮层下协调 [9]；Pinto 等 (2017)、de Haan 等 (2020) 综述 [10, 11]；Genç 等 (2011)、Chiappini 等 (2022) 跨半球通路与双稳态知觉 [12, 13]；Acerbi 等 (2018) 线索可靠性与同源推断 [42]；Kraikivski (2022) 未连接双脑同刺激讨论 [44]；Bekir 等 (2026)、Santander 等 (2025, *PNAS*) [14, 15]；同期 Bobadilla-Suarez (2026) 物理强制一致条件 $P$ 及递归观察竞争模型 [41]。 | 共同驱动直觉与物理统一必要条件均有先例；与 [41]（聚焦重叠表征的超噪声双向纠错及量化分辨率）互补，本稿限定稀疏采样辨识增益，聚焦独立标定传递强度调节冲突斜率（区分相容多样性与互不相容冲突）。 |
| **B1 同步动力学与驱动差分析** | Wilson–Cowan (1972)、Wong–Wang (2006) 决策模型 [16, 17]；Teramae & Tanaka (2004) 共同噪声同步 [18]；Pecora & Carroll (1998) 主稳定函数 [19]；Mancilla 等 (2007)、Lowet 等 (2015, 2017) 耦合与驱动差 [20, 21, 43]；Pham 等 (2009) 随机收缩界 [22]；Bolhasani 等 (2017, *Phys. Rev. E*) 到达时差同步 [23]；R. Lautenbacher 等 (2024) 广义 FitzHugh–Nagumo 同步定理 3 [24]。 | 令 $r=D=\sigma=I_0=0$，变量代换 $\kappa=\sqrt{c\tau_m/\tau_a}$、$s=\kappa t/\tau_m$、$z_1=u$、$z_2=ca/\kappa$ 恢复 [24] 式 (11c)/(17) 定理 3（$2B>\alpha\beta-1 \Rightarrow B>0.62$）；本稿补上 2 ms 时延与慢适应精确边界、匹配线性对照及稀疏采样 AUC。 |
| **T4/D1 在线替代、STDP 与回放扰动** | Moravec (1977)、Chalmers (2012) 与 Wiley & Koene (2015) 渐进替换讨论 [25–27]；Bi & Poo (1998) 与 Gütig 等 (2003) 乘性 STDP [28, 29]；Hogri 等 (2015) 与 Buccelli 等 (2019) 闭环替代 [30, 31]；Zaaimi 等 (2023)、I. Grennan 等 (2025) 闭环/回放对照 [32, 33]；同期研究 Neukart (2026, *BioSystems* 269) 与 Pacheco Alvaro (2026a, 2026b) [34–36]。 | 静默、回放、延迟与扰动组合已有近邻方案；v2.5 在隐藏极性任务中定量比较成对 STDP、等范数冻结对照与 20 ms 计数协方差读出，并检验同相回放面对被控对象未见外扰的恢复差。 |

---

## 2. 理论命题与分层证据边界（T1–T4）

**表 2　ICET 3.0 四条理论命题与本稿证据范围（行为/状态、因果作用与主观体验严格分层）**

| 编号 | 命题名称 | 修订后精确表述（界定观察条件与失败边界） | 本稿 Stage 1 覆盖范围 |
| --- | --- | --- | --- |
| **T1** | 因果组织与载体（理论前提） | 假设意识从物质系统实现的细粒度闭环因果组织中涌现；检验跨载体等价须预先指定拟保持的状态、允许干预、时间分辨率与误差容限。 | **未检验**（待未来活体与清醒人类实验） |
| **T2** | $B_{\text{int}} \times D_{\text{ext}} \times \eta$ 耦合与分叉 | 内部有效耦合、外部信息源分叉与内源噪声共同影响分布式系统维持协调的能力。第一阶段聚焦固定噪声下的双变量 $B \times D$ 交互；三因素强命题另待 $B \times D \times \sigma$ 全因子检验。 | 模型内 $B \times D$ 扫描、零冲突噪声扫描与匹配线性对照（H1） |
| **T3** | 稀疏观测下的冲突辨识 | 在限定任务、信噪比与**稀疏行为观测**条件下，给两侧施加针对**同一对象/同一属性的互不相容差异输入**（区别于相容的特征多样性）有助于提高对内部有效耦合的辨别力；收益随采样密度、耦合间距与动力学模型变化。 | 零噪声同初史锁步校验与 1,000 对稀疏符号 AUC 检验 |
| **T4** | 在线闭环接管（候选条件） | 持续在线交互、有效读出对齐与较低反馈延迟是局部模块替代后维持任务跟踪与抗外扰恢复的功能条件；逐级渐进替代与主体延续另需独立实验与身份准则。 | 软件脉冲网络整模块切换、读出对照与外扰恢复（H2） |

---

## 3. 有时延和慢适应的双模块决策模型与稳定性结果

实验 B1 借鉴简化双稳态皮层决策动力学 [16, 17]，以状态 $u_i$ 的符号编码模块 $i \in \{1, 2\}$ 的二选一读出，$a_i$ 为慢适应变量。对 $i \neq j$，建立随机时滞微分方程（数值离散化与初态详见附录 B）：

$$\tau_m \, du_i = \left[-u_i + \alpha \tanh(\beta u_i) - c a_i + I_i(t) + B\bigl(u_j(t - r) - u_i\bigr)\right] dt + \sigma\sqrt{\tau_m}\, dW_i \tag{1}$$

$$\tau_a \, da_i = (u_i - a_i)\, dt, \qquad I_{1,2}(t) = I_0(t) \pm D\, q(t) \tag{2}$$

其中 $W_1, W_2$ 为独立标准布朗运动；默认参数（秒）$\tau_m = 0.020$、$\tau_a = 0.400$、$c = 0.28$、$\alpha = 1.6$、$\beta = 1.4$、$r = 0.002$、$\sigma = 0.14$；$I_0(t) = 0.65 \sin(2\pi \cdot 1.25 t)$，$q(t) = 0.90\,\text{sgn}[\cos(2\pi \cdot 0.625 t + 0.3)]$。记横截差 $x = u_1 - u_2$、$y = a_1 - a_2$。在无外力原点（$I_0 \equiv D \equiv \sigma \equiv 0$，$h_0 = \alpha\beta - 1 = 1.24$）作一阶横向线性化 [19]，特征方程为：

$$\bigl[\tau_m s - h_0 + B + B\exp(-rs)\bigr](1 + \tau_a s) + c = 0 \tag{3}$$

须注意沿共同模态在 $s = 0$ 处特征式取 $c - h_0 = -0.96 < 0$，正实轴上有正根，故以下结论严格限定于**无外力原点的横向线性稳定性**。

> **命题一（2 ms 时延与慢适应下无外力原点的精确横向稳定边界，完整证明见附录 C）**：在默认参数、$r = 2\text{ ms}$ 及 $0 \le B \le 1.5$ 下，无外力原点横向线性系统指数稳定当且仅当 $B > B^* \approx \mathbf{0.59650972}$（临界纯虚根对 $\pm i\omega$，$\omega \approx 5.56509\text{ rad/s}$，残差 $6.94\times 10^{-17}$）。显式欧拉增广状态谱半径穿过 1 的边界随步长 $\Delta t = 1, 0.5, 0.25\text{ ms}$ 依次为 $0.596812, 0.596661, 0.596585$，与连续解的绝对误差约减半（相邻比值 $2.0026$、$2.0013$），符合一阶收敛。
>
> **命题二（零时延全局同步充分界与受迫均方误差上界）**：令 $r = 0$，假定 $\alpha, \beta, c > 0$、$D \ge 0$、$T > 0$、初态具二阶矩且 $\mu = 1 + 2B - \alpha\beta > 0$（默认参数 $B > 0.620$）。取 $V = (\tau_m x^2 + c\tau_a y^2)/2$，由伊藤公式与柯西不等式得 $Q = \bigl(T^{-1}\int_0^T \mathbb{E}[x^2]\,dt\bigr)^{1/2}$ 满足：
> $$Q \le \frac{DA + \sqrt{D^2 A^2 + \mu\bigl(\sigma^2 + \mathbb{E}[V(0)]/T\bigr)}}{\mu} \tag{4}$$
> 其中 $A = \sup|q| = 0.9$；当 $D = \sigma = 0$ 时两侧从任意有限初态指数同步。

三个边界值各有确切适用范围：**0.620** 为零时延冻结适应及全局同步充分界；**0.595** 为零时延保留慢适应局部横向边界；**0.59651** 为 2 ms 时延保留慢适应局部横向边界；后文 $R = 0.70$ 仅为任务读数判据，不对应体验分裂阈值。

---

## 4. 实验 B1：冲突探针、单侧校验、匹配线性对照与稀疏观测辨识（H1）

取预热后（$t \ge 0.2\text{ s}$）状态计算同步度 $R = \exp\bigl\{-1.35\,\text{RMS}(x)/[\text{RMS}(u_1) + \text{RMS}(u_2)]\bigr\}$（双侧全零为 1，下界约 $0.259$）与异号占比 $P_{\text{split}}$（零单列）。图 1 展示 $25 \times 25$ 网格受迫响应（全网格方向增长率试次均值介于 $-6.24$ 至 $-2.49\text{ s}^{-1}$，说明强受迫下高冲突与负增长率可并存）。

![图 1：双决策模型受迫响应相图](simulation/figures/fig1_phase_diagram.png)
*图 1　双决策模型受迫响应（$25 \times 25$ 网格 $\times 16$ 条 $2\text{ s}$ 轨迹，$\sigma = 0.14$）。（A）平均同步度 $R$，虚线标示 $R = 0.70$。（B）异号时间占比 $P_{\text{split}}$，实线标示穿越窗 $|\bar{u}| < 0.6$ 内平均冻结斜率为零（窗口敏感性见附录 B）。*

在相同 30 份初态与噪声下扫描 4 组 $B \times 23$ 档 $D \in [0, 1.10]$（$2.2\text{ s}$，图 2 与表 3）。将 $D$ 从 $0$ 提至 $0.35$，非线性模型强耦合减断联平均同步度差扩大 **0.4564**（95% $t$ 区间 $[0.4374, 0.4755]$）；仅移除 $\tanh$ 项的匹配线性对照（$\alpha=0$）亦同向扩大 **0.2022**（$[0.1989, 0.2054]$），且线性 $D_{0.70}$ 同样随 $B$ 右移（若改判据为 $R=0.80$，非线性断联交点由 $0.092$ 移至 $0.041$，强耦合组由扫描内未穿越变为 $0.882$）。据此须明确两项关键辨识边界：

1. **单侧首响应校验传递，单位响应 $\Delta K$ 与微扰对照区分模型**：在 $350\text{ ms}$ 将 $u_1$ 增加 $0.05$，$353\text{ ms}$ 时模块 2 首次产生变化时自身状态与基线一致，故首响应 $B\cdot 0.05\cdot \Delta t/\tau_m$ 与 $\alpha$ 无关——非线性（$\alpha=1.6$）与线性（$\alpha=0$）在四档 $B$ 上均精确给出 $0, 0.000625, 0.001550, 0.003000$（最大浮点误差分别 $< 1.7\times 10^{-16}$ 与 $< 4.3\times 10^{-17}$，断联组全程为零）。两模型的真正区分落在扣除零冲突基线后的单位冲突响应 $K(D) = \text{RMS}_t[x_D(t) - x_0(t)] / D$：线性模型满足严格叠加 $\Delta K = K(0.35) - K(0.05) \equiv 0$（逐点差 $< 1.6\times 10^{-14}$），非线性模型在四档 $B$ 均呈显著幅值压缩（$\Delta K < 0$，表 3）。
2. **仅见离散动作符号的稀疏观测 AUC（表 4，1,000 对轨迹）**：在默认噪声 $\sigma=0.14$ 下比较 $B=0$ 与 $1.2$，仅向观察者提供两模块的二元动作符号（随机不放回抽取 $k$ 个时点计算异号率作为排序分数，5,000 次配对自助法估算 95% 区间）。当观察稀疏（$k=1$ 或 $5$）时，零冲突基线 AUC 仅为 $0.5260$ 与 $0.5986$，施加 $D=0.35$ 冲突探针后骤升至 **0.8460** 与 **0.9953**（净增 **+0.3200** 与 **+0.3967**）；而当观察密集至全窗（$k=2,000$）时，默认非线性模型在零冲突下已近满分（$\text{AUC} = 0.9999$）。此外，零噪声同初史检查证实确定性冲突（$D=0.35$）无需噪声即可将 $R$ 从 $(1, 1)$ 分离至 $(0.912, 0.302)$。因此，T3 的观察盲区与冲突增益必须明确限定于**稀疏行为观测或低信噪比/同初史条件**。

**表 3　实验 B1 非线性模型与匹配线性对照（$\alpha = 0$）配对统计汇总（$n = 30$，$[0, 1.10]$ 共 23 点）**

| $B$ | $R$ ($D=0$) | $R$ ($D=0.35$) | $P$ ($0.35$) | 非线性 $D_{0.70}$ | 线性 $D_{0.70}$ | 线性 $K$ | 非线性 $\Delta K$ [95% CI] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **0.00** | 0.847 ± 0.033 | 0.333 ± 0.037 | 72.91% | 0.092 | 0.122 | 1.6536 | −1.1026 [−1.6884, −0.5168] |
| **0.25** | 0.928 ± 0.011 | 0.726 ± 0.010 | 11.52% | 0.403 | 0.190 | 1.1339 | −0.4449 [−0.5019, −0.3879] |
| **0.62** | 0.952 ± 0.004 | 0.845 ± 0.005 | 5.46% | 0.868 | 0.291 | 0.7740 | −0.0482 [−0.0567, −0.0398] |
| **1.20** | 0.962 ± 0.002 | 0.905 ± 0.003 | 2.82% | 未穿越 (>1.10) | 0.446 | 0.5169 | −0.0036 [−0.0042, −0.0029] |

**表 4　仅观察二元动作符号时的极端耦合辨别 AUC（$B=0$ vs. $1.2$，$\sigma=0.14$，1,000 对轨迹，5,000 次配对自助法）**

| 每条轨迹抽样点数 $k$ | 非线性 $D=0$ AUC | 非线性 $D=0.35$ AUC | 非线性 AUC 增量 [95% 区间] | 匹配线性对照 AUC 增量 |
| --- | --- | --- | --- | --- |
| **1** | 0.5260 | 0.8460 | **+0.3200** [0.3030, 0.3365] | +0.0815 [0.0685, 0.0950] |
| **5** | 0.5986 | 0.9953 | **+0.3967** [0.3828, 0.4104] | +0.2293 [0.2103, 0.2481] |
| **20** | 0.7606 | 1.0000 | **+0.2394** [0.2224, 0.2569] | +0.3263 [0.3105, 0.3419] |
| **100** | 0.9419 | 1.0000 | +0.0581 [0.0490, 0.0679] | +0.2500 [0.2358, 0.2635] |
| **2,000（全窗）** | 0.9999 | 1.0000 | +0.0001 [0.0000, 0.0002] | +0.0657 [0.0568, 0.0743] |

![图 2：冲突与噪声扫描](simulation/figures/fig2_lockstep_and_noise.png)
*图 2　冲突探针与同源输入噪声扫描（$n = 30$，阴影/误差棒为逐点 95% $t$ 区间）。（A）主动递增冲突幅度 $D$，各耦合组曲线随 $B$ 提高而右移。（B）固定 $D = 0$ 扫描独立噪声 $\sigma$（两侧初态独立抽取）。*

---

## 5. 实验 D1：隐藏极性脉冲网络读出对齐、延迟退化与同相回放外扰检验（H2）

模块 A 与模块 B 各含 $N = 200$ 个漏积分发放（LIF）软件神经元（$\Delta t = 1\text{ ms}$，初态 $v \sim U(0, 0.5)$，突触迹 $s$ 初始为零；每步先读出再按 $v \leftarrow v + (\Delta t/15\text{ ms})(I - v)$、$s \leftarrow s - (\Delta t/8\text{ ms})s + 0.28\,\text{sp}$ 更新，阈值 1 复位至 0）。追踪目标 $f(t) = 0.80\sin(2\pi \cdot 1.5 t) + 0.30\cos(2\pi \cdot 3.1 t)$，误差 $e = f - Y$，被控对象 $\tau_p \dot{Y} = -Y + 0.14 k_{\text{fb}} u$（$\tau_p = 28\text{ ms}$，$k_{\text{fb}} = 24g$，$g \sim \mathcal{N}(1, 0.035^2)$，$Y$ 截断 $[-2.5, 2.5]$）。模块 A 具已知运动极性 $p_A$（前 100 个 $+1$、后 100 个 $-1$），而模块 B 每个试次独立赋予解码器未知的随机置换感觉极性 $p_B = \text{perm}(p_A)$。

在协同适配期 $[0, 1.0\text{ s})$（每路延迟 $\ell = 2\text{ ms}$），$200 \times 200$ 突触矩阵 $W_{BA}$ 初值 $U(0.008, 0.012)$（截断 $[0, 0.045]$），采用受 Bi & Poo (1998) 时序实验启发的乘性成对 STDP 规则 [28, 29]（对应 Gütig 等 2003 线性权重依赖 $\mu=1$，$\tau_+=\tau_-=20\text{ ms}$，$A_+=0.016$，$A_-=0.017$，同一步零时差脉冲不配对）。本文规定模块 B 的读出权重由 $W_{BA}$ 向 $p_A$ 线性投影得到：

$$w_{\text{read}} = \frac{W_{BA}\, p_A}{N \cdot 0.00095} \tag{5}$$

并令 $r_A = (3.8/N)(s_A \cdot p_A)$、$r_B = (3.8/N)(s_B \cdot w_{\text{read}})$。适配期 $I_A = 1.06 + 0.55 p_A\tanh(1.6 e) + 0.25\xi_A$、$I_B = 1.06 + p_B \zeta + 0.9 W_{BA}\text{sp}_A(t-\ell) + 0.22\xi_B$（$\zeta = 0.50\tanh[1.6 e(t-\ell)]$），$u = 0.58[r_A + r_B(t-\ell)]$。静默测试期 $[1.0, 2.5\text{ s})$ 对 A 施加 $-2.5 + 0.08\xi_A$（所有静默组 A 零脉冲），切断 A→B 突触，保留 B 的延迟误差通道并由 $u = r_B(t-\ell)$ 控制；在 $[1.15, 2.50\text{ s})$ 评估 $C = 0.5\max(0, \rho) + 0.5\exp[-\text{RMSE}/\text{RMS}(f)]$。参照既有闭环/回放设计 [32, 33, 36]，本稿并列测试九组无扰控制条件（表 5）与两组未见外扰条件（表 6）：

**表 5　实验 D1 无外扰配对对照结果（$n = 24$；明确区分读出向量逐元素 RMS 与欧氏 L2 范数）**

| 控制条件 | 得分 $C \pm \text{SD}$ | RMSE | 相关 $\rho$ | 余弦 / RMS (L2) | B 放电率 / 驱动均方 | 与 2 ms STDP 配对差 [95% CI] |
| --- | --- | --- | --- | --- | --- | --- |
| **完整 A 参照** | 0.8636 ± 0.0042 | 0.1912 | 0.9935 | −0.003 / 0.086 (1.22) | 24.35 Hz / 0 | 独立控制路径 |
| **2 ms STDP 闭环** | **0.8138 ± 0.0031** | 0.2675 | 0.9791 | +0.916 / 1.117 (15.79) | 23.926 Hz / 0.03825 | 基准（同/异群权重比 1.151） |
| **18 ms STDP 闭环** | 0.6870 ± 0.0073 | 0.3716 | 0.8262 | +0.916 / 1.117 (15.79) | 24.601 Hz / 0.06502 | STDP 减本组: **+0.1267** [0.1234, 0.1301] |
| **同相回放（无外扰）** | 0.8138 ± 0.0031 | 0.2675 | 0.9791 | +0.916 / 1.117 (15.79) | 23.926 Hz / 0.03825 | STDP 减本组: 0.0000 [0, 0] |
| **测试窗时移 750 ms** | 0.5006 ± 0.0037 | 0.5228 | 0.5724 | +0.916 / 1.117 (15.79) | 23.876 Hz / 0.03825¹ | STDP 减本组: **+0.3132** [0.3114, 0.3149] |
| **冻结 W（无学习）** | 0.3856 ± 0.2255 | 0.6177 | −0.0683 | −0.003 / 0.086 (1.22) | 26.491 Hz / 0.11441 | STDP 减本组: **+0.4282** [0.3332, 0.5232] |
| **冻结 W + 等范数缩放** | 0.3867 ± 0.2443 | 0.6265 | −0.0605 | −0.003 / 1.117 (15.79) | 26.594 Hz / 0.11517 | STDP 减本组: **+0.4271** [0.3241, 0.5300] |
| **20 ms 计数协方差** | **0.8556 ± 0.0045** | 0.2018 | 0.9900 | +0.996 / 1.000 (14.14) | 22.562 Hz / 0.02474 | 本组减 STDP: **+0.0419** [0.0395, 0.0442] |
| **20 ms 计数符号读出** | **0.8545 ± 0.0039** | 0.2034 | 0.9896 | +1.000 / 1.000 (14.14) | 22.689 Hz / 0.02537 | 本组减 STDP: **+0.0407** [0.0384, 0.0430] |

*¹ 测试窗内循环时移，程序检查容差 $10^{-14}$，本批 24 种子实测最大驱动均方绝对差为 $6.94\times 10^{-18}$。后两行采用冻结适配期 50 个 20 ms 窗中心化脉冲计数协方差 $Q = X_B^T X_A$ 沿 $p_A$ 投影并归一化至逐元素 $\text{RMS} = 1.0$（计数符号读出取其符号 $\pm 1$），不利用窗内精细脉冲顺序。*

**表 6　未预录被控对象外扰恢复对照（$t = 1.60\text{ s}$ 对 $Y$ 加 $+0.50$，完整 $300\text{ ms}$ 窗口 $[1.60, 1.90\text{ s})$，$n = 24$）**

| 受扰测试条件 | 全窗跟踪得分 $C \pm \text{SD}$ | 300 ms 相对无扰偏差 RMS [95% CI] | 配对比较与机制说明 |
| --- | --- | --- | --- |
| **STDP 2 ms 实时闭环（受扰）** | 0.8090 ± 0.0034 | **0.09954** [0.09774, 0.10134] | 回放减闭环配对差 **+0.00945 [0.00765, 0.01125]**；实时误差反馈主动压低偏差（图 3B 展示前 150 ms）。 |
| **同相回放（受扰）** | 0.8061 ± 0.0033 | 0.10899（精确 $0.5(27/28)^j$） | 无扰时与闭环逐点一致，但面对未预录外扰只能被动按被控对象时间常数衰减。 |

**对 STDP 与突触结构的准确结论**：表 5 清晰界定了两层事实：① 成对 STDP 能够自发学到与隐藏极性对齐的有效读出方向（余弦 $+0.916$，得分 $0.8138$），而单纯将未学习随机读出拉长到相同均方根/L2 范数（$1.117 / 15.79$）无法恢复跟踪（$0.3867$）；② 但两个忽略 20 ms 窗内精细脉冲顺序的计数共变读出（仅使用适配期脉冲计数与 $p_A$，离线一次拟合）同样学出更准确的方向（余弦 $+0.996$ 与 $+1.000$）并取得更高 2 ms 得分（$0.8556$ 与 $0.8545$）。此外，式（5）从 40,000 维权重到 200 维读出存在 39,800 维零空间，且静默后模块 B 仍保有外部目标误差通路。因此，**本任务证实的是读出方向对齐、延迟敏感性与实时反馈抗外扰优势，尚不能主张精细脉冲时序或唯一突触结构不可替代**。

![图 3：延迟扫描、2 ms 读出对照与未见外扰恢复](simulation/figures/fig3_d1_spiking_silencing.png)
*图 3　实验 D1 延迟扫描、2 ms 读出对照与未见外扰恢复（$n = 24$，阴影/误差棒为 95% $t$ 区间）。（A）STDP 闭环在 1–30 ms 单调退化（$0.8193 \to 0.5037$）；仅在 2 ms 实测的“冻结+等范数缩放”（红方块，$0.387$）与“20 ms 计数协方差”（青三角，$0.856$）严格绘作单点对照。（B）1.60 s 施加 $+0.50$ 状态外扰后前 150 ms 输出偏差轨迹。*

---

## 6. 从计算模型走向可预注册的人类体验报告预测

软件模型验证的只是同步、耦合辨识与闭环控制，尚不能证明主观体验统一性。将 ICET 推向可证伪意识科学假说的最短一步，是在独立人类被试中检验如下可预注册的逻辑回归交互模型：

$$\text{logit}\, U = \theta_0 + \theta_1 d + \theta_2 b + \theta_3 (b \times d) + \gamma^T Z \tag{6}$$

其中 $U$ 为限定时间窗内报告“单一连贯体验”的概率，$b$ 由独立校准任务中单侧输入引发的跨侧响应标定并报告重测信度（避免循环定义，参考跨半球通路与双稳态知觉个体差异及干预范式 [12, 13]），$d$ 为随机分级的**互不相容输入冲突**（要求两路信号在同一时间与参照系下对同一对象的同一属性提出不可同时满足的要求；并增设“特征差异大但逻辑相容，如红圆配蓝方”控制条件以防将内容多样性误作冲突；$b, d$ 均仅在训练集中心化），$Z$ 含刺激可靠性、同源推断协变量 [42] 及行为协变量。核心方向预期为 **$\theta_1 < 0$ 且 $\theta_3 > 0$**（仅 50% 阈值随 $b$ 右移不足以成立，因主效应 $\theta_2 b$ 亦可平移阈值而不改变冲突斜率）。

**模型区分与预注册约束**：须明确指出，正交互方向本身尚不足以唯一锁定 ICET 机制——例如稳态线性扩散耦合下两侧差值 $m = 2d/(1+c+2b)$，若仿照竞争观察模型 [41] 令 $\text{logit}\, U = a - k|m|$（$k > 0$），其混合偏导 $4k/(1+c+2b)^2$ 亦严格为正。因此预注册须预先约定：① 分开询问“内容连贯”“互不相容内容同时出现”、信心、动作与正确率（单独设立主体数量题项区分跨视野知觉绑定与主体分裂），并列报告有无行为协变量结果；② 在预先锁定的 $b$ 比例尺上至少覆盖 **3 档以上传递水平**，对重复测量设被试随机截距与 $d$ 的随机斜率，按未见被试留出法以平均对数损失比较完整曲线（主效应模型、式 6 线性交互、倒数斜率竞争模型及感觉可靠性/报告偏差模型）；③ 借由先导数据预先锁定最小有意义改善 $\delta$——区间上限低于 $\delta$ 则拒绝实用增益，方向稳定相反则反驳方向预测，跨过 $\delta$ 则待定；④ 借鉴对抗性协作分离采集与解释 [37]。与同期条件 $P$ [41] 的实质判别还可在“大信号传递等价、小信号量化不敏感区不同”的通道对照中展开；此外，式（6）尚未含独立噪声因子，且不重选阈值将冲突参数跨任务迁移至闭环延迟容限仍属开放问题。

---

## 7. 附录 A–C：微扰对照、数值方法与完整数学证明

### 附录 A　H3 微扰敏感度（含线性对照）与补充四分类学习基准

在 $1.4\text{ s}$ 轨迹 $[0.35, 0.45\text{ s})$ 施加反向微扰 $\pm 0.05$，测度 $S = |R_{\text{扰动}} - R_{\text{基线}}|/0.05$（图 4A，每档 40 对）。探索扫描中弱耦合组（$B=0.25$）最大均值位于 $D=0.75$（$0.03641$ vs. 强耦合 $0.01383$，邻点 $D=0.60$ 为 $0.03610$，峰位本身未独立复验）。固定 $D=0.75$ 在独立新种子（`20283215`，40 对，10,000 次配对自助法）复算并加入匹配线性对照（$\alpha=0$）：非线性模型弱减强为 **+0.02125**（$0.03490$ vs. $0.01366$，95% CI $[0.01844, 0.02401]$），而线性对照方向反转为 **−0.00661**（$0.02327$ vs. $0.02988$，$[-0.00688, -0.00633]$），两差之差 **+0.02786**（$[0.02492, 0.03072]$）。该方向反转属当前参数下的探索性发现，值得另选种子与波形复验。图 4B 补充 6-16-4 $\tanh$ 分类基准（同一教师、800 固定评估样本、每轮 64 样本、学习率 $0.28$、动量 $0.85$、预算 320 轮、达标线 85%，$n=20$）：KL 蒸馏 [38] $20/20$ 达标，REINFORCE [39] $9/20$ 达标、11 次右删失，320 轮限制平均等待时间分别为 $57.45$ 与 $299.50$ 轮（比值 $5.21$，配对自助区间 $[4.87, 5.60]$）。须注明两算法同时改变了反馈信息量与梯度更新规则，仅作补充工程基准而非意识证据。

![图 4：H3 微扰扫描与补充四分类学习曲线](simulation/figures/fig4_h3_security_distillation.png)
*图 4　附录 A 微扰敏感度扫描与补充四分类学习曲线（阴影为逐点 95% $t$ 区间）。（A）$B=0.25$ vs. $1.35$ 的微扰响应扫描（$n=40$）。（B）补充机器学习任务中 KL 蒸馏与 REINFORCE 准确率曲线（$n=20$）。*

### 附录 B　离散化、穿越窗口敏感性与增广方向增长率

实验 B1 采用 $\Delta t = 1\text{ ms}$ 显式 Euler–Maruyama 积分，$u$ 与 $a$ 同取步初值；$u$ 初值独立取自 $\mathcal{N}(0, 0.05^2)$（同初态检验令 $u_2=u_1$），负时刻常值延拓，$a$ 初值为零；预热 200 步，统计第 201 步至终点的步末值。增广延迟切向量 $[\delta u_k, \dots, \delta u_{k-d}, \delta a_k]$ 沿反对称初始方向传播，每 $20\text{ ms}$、预热结束及末步重归一化 [40]（与双轨迹中心差分核对误差 $< 10^{-5}$）。在穿越窗 $|\bar{u}| < w$ 内先逐试次平均冻结斜率 $[\alpha\beta\,\text{sech}^2(\beta\bar{u}) - 1 - 2B]/\tau_m$ 再平均非空试次（$D=0.20, \sigma=0.14, 1.8\text{ s}$, 每格 16 次, $B \in [0, 1.30]$ 步长 $0.05$），当 $w = 0.4 / 0.6 / 0.8$ 时三组 $(\alpha,\beta)$ 首次过零点为：LowGain $(1.4, 1.3, 0.410) \to 0.331 / 0.246 / 0.141$；Default $(1.6, 1.4, 0.620) \to 0.508 / 0.381 / 0.241$；HighGain $(1.8, 1.5, 0.850) \to 0.690 / 0.508 / 0.297$，可见该统计量依赖窗口宽度，不可作普适比例律。

### 附录 C　命题一（无外力原点横向稳定性）完整证明

记 $m = \tau_m = 0.020$、$a = \tau_a = 0.400$、$h = h_0 = 1.24$、$c = 0.28$，允许 $r \in [0, 0.002]$、$B \in [0, 1.5]$。横向线性方程为 $m\dot{x} = (h - B)x - B x(t-r) - cy$，$a\dot{y} = x - y$。在闭右半平面 $\text{Re}(s) \ge 0$ 上 $1 + as \neq 0$，将式（3）除以 $1 + as$ 得 $F(s) = ms - h + B + B\exp(-rs) + c/(1 + as)$。闭右半平面内任一根满足 $|ms| \le h + 2B + c$，故可在固定有限右半圆内追踪根数。$s = 0$ 为根当且仅当 $F(0) = 2B - h + c = 0$，即 $B = 0.48$；当 $B < 0.48$ 时 $F(0) < 0$ 且 $F(s) \to +\infty$（$s \to +\infty$），故必有正实根。

令 $s = i\omega$（$\omega > 0$），定义 $\text{sinc}(z) = \sin(z)/z$、$\text{sinc}(0) = 1$。取 $F(i\omega)$ 虚部除以 $\omega$ 得 $G(\omega, B) = m - Br\,\text{sinc}(r\omega) - ca/(1 + a^2\omega^2) = 0$；由此消去实部分式得 $H(B) = B[1 + \cos(r\omega) - (r/a)\,\text{sinc}(r\omega)] - (h - m/a) = 0$。由 $|\text{sinc}| \le 1$ 及 $Br \le 0.003$ 得 $ca/(1 + a^2\omega^2) \ge 0.020 - 0.003 = 0.017$，从而 $1 + a^2\omega^2 \le 0.112/0.017 < 6.59$，推出 $\omega < 6$；于是 $0 \le r\omega \le 0.012$，$\text{sinc}(r\omega) > 0$，故 $ca/(1 + a^2\omega^2) \le 0.020$，推出 $\omega > 5$。在 $\omega \in [5, 6]$ 上 $G(5) < 0 < G(6)$ 且因 $\text{sinc}$ 单调不增有 $\partial G/\partial \omega \ge 2ca^3\omega/(1 + a^2\omega^2)^2 > 0.0045$，故每个 $B$ 对应唯一 $\omega(B) \in (5, 6)$ 且 $0 \le d\omega/dB \le 0.002/0.0045 < 0.45$。此时 $H$ 中方括号介于 $1.994928$ 与 $2$ 之间，对 $B$ 求导余弦项负贡献至多 $1.5 \times 0.002 \times 0.012 \times 0.45$，故 $H'(B) > 1.99$，在 $[0.595, 0.597]$ 内存在唯一非零频虚轴交点 $B^* \approx 0.59650972$。在 $B = 0.55$ 与 $0.65$ 处将 $r$ 从 $0$ 连续增至 $2\text{ ms}$ 均满足 $H$ 严格非零（无虚轴穿越），由辐角原理右半平面根数保持与 $r=0$ 一致（由迹与行列式知 $B=0.55$ 失稳、$B=0.65$ 稳定）；再固定 $r = 2\text{ ms}$ 于 $(0.48, B^*)$ 与 $(B^*, 1.5]$ 延拓即证毕。

---

## 8. 作者贡献、复现说明与 AI 工具使用说明

- **作者贡献与伦理声明**：**李晟（Sheng Li，中国深圳）**提出 ICET 综合框架及核心研究问题，负责结果解释、伦理边界把关与全部稿件审定；本稿仅涉及纯计算仿真，后续动物与人类实验须严守 3R 原则、IRB 审查与知情同意，永久禁止非自愿侵入性人体试验与认知安全武器化。
- **AI 工具使用说明**：按目标期刊出版伦理透明要求披露——本研究在作者指导与全程审定下，使用了生成式 AI 工具协助推导核验、Python 仿真与单测编码、文献题录核校及文本编辑（包括 Antigravity 与 OpenAI Codex）；所有理论立场、数值复现验证与学术责任由唯一自然人作者李晟承担。
- **复现环境与校验清单**：在 `simulation/` 目录运行 `python -B -m unittest -v`（12 项单测）与 `python -B icet_simulation.py`（主种子 `20261215`；验证环境 Python 3.14.4、NumPy 2.5.5、SciPy 1.18.1、Matplotlib 3.11.2），生成全部 4 幅图、2 份 JSON 及批量校验文件 `results/manifest_sha256.json`。

---

## 参考文献（References）

1. Chalmers DJ (1995). Absent Qualia, Fading Qualia, Dancing Qualia. In *Conscious Experience*, pp. 309–328. https://consc.net/papers/qualia.html
2. Tononi G (2004). An information integration theory of consciousness. *BMC Neuroscience*, 5: 42. https://doi.org/10.1186/1471-2202-5-42
3. Tononi G, Boly M, Massimini M, Koch C (2016). Integrated information theory: from consciousness to its physical substrate. *Nat. Rev. Neurosci.*, 17: 450–461. https://doi.org/10.1038/nrn.2016.44
4. Albantakis L, Barbosa L, Findlay G, et al. (2023). Integrated information theory (IIT) 4.0. *PLOS Comput. Biol.*, 19(10): e1011465. https://doi.org/10.1371/journal.pcbi.1011465
5. Chang AYC, Biehl M, Yu Y, Kanai R (2020). Information Closure Theory of Consciousness. *Front. Psychol.*, 11: 1504. https://doi.org/10.3389/fpsyg.2020.01504
6. Popiel NJM, Khajehabdollahi S, Abeyasinghe PM, et al. (2020). The emergence of integrated information, complexity, and "consciousness" at criticality. *Entropy*, 22(3): 339. https://doi.org/10.3390/e22030339
7. Hoel EP, Albantakis L, Tononi G (2013). Quantifying causal emergence shows that macro can beat micro. *PNAS*, 110(49): 19790–19795. https://doi.org/10.1073/pnas.1314922110
8. Sperry RW (1977). Forebrain commissurotomy and conscious awareness. *J. Med. Philos.*, 2(2): 101–126. https://doi.org/10.1093/jmp/2.2.101
9. Sergent J (1986). Subcortical coordination of hemisphere activity in commissurotomized patients. *Brain*, 109(2): 357–369. https://doi.org/10.1093/brain/109.2.357
10. Pinto Y, Neville DA, Otten M, et al. (2017). Split brain: divided perception but undivided consciousness. *Brain*, 140(5): 1231–1237. https://doi.org/10.1093/brain/aww358
11. de Haan EHF, Corballis PM, Hillyard SA, et al. (2020). Split-Brain: What We Know Now and Why This is Important for Understanding Consciousness. *Neuropsychol. Rev.*, 30: 224–233. https://doi.org/10.1007/s11065-020-09439-3
12. Genç E, Bergmann J, Singer W, Kohler A (2011). Interhemispheric connections shape subjective experience of bistable motion. *Curr. Biol.*, 21(17): 1494–1499. https://doi.org/10.1016/j.cub.2011.08.003
13. Chiappini E, Sel A, Hibbard PB, et al. (2022). Increasing interhemispheric connectivity between human visual motion areas uncovers asymmetric sensitivity to horizontal motion. *Curr. Biol.*, 32(18): 4064–4070. https://doi.org/10.1016/j.cub.2022.07.050
14. Bekir S, et al. (2026; online Dec 2025). No disconnection syndrome after near-complete callosotomy. *Commun. Psychol.*, 4: 9. https://doi.org/10.1038/s44271-025-00377-5
15. Santander T, et al. (2025). Full interhemispheric integration sustained by a fraction of posterior callosal fibers. *PNAS*. https://doi.org/10.1073/pnas.2520190122
16. Wilson HR, Cowan JD (1972). Excitatory and inhibitory interactions in localized populations of model neurons. *Biophys. J.*, 12(1): 1–24. https://doi.org/10.1016/S0006-3495(72)86068-5
17. Wong KF, Wang XJ (2006). A recurrent network mechanism of time integration in perceptual decisions. *J. Neurosci.*, 26(4): 1314–1328. https://doi.org/10.1523/JNEUROSCI.3733-05.2006
18. Teramae J, Tanaka D (2004). Robustness of the noise-induced phase synchronization in a general class of limit cycle oscillators. *Phys. Rev. Lett.*, 93: 204103. https://doi.org/10.1103/PhysRevLett.93.204103
19. Pecora LM, Carroll TL (1998). Master stability functions for synchronized coupled systems. *Phys. Rev. Lett.*, 80: 2109–2112. https://doi.org/10.1103/PhysRevLett.80.2109
20. Mancilla JG, Lewis TJ, Pinto DJ, Rinzel J, Connors BW (2007). Synchronization of electrically coupled pairs of inhibitory interneurons in neocortex. *J. Neurosci.*, 27(8): 2058–2073. https://doi.org/10.1523/JNEUROSCI.2715-06.2007
21. Lowet E, Roberts M, Hadjipapas A, Peter A, van der Eerden J, De Weerd P (2015). Input-dependent frequency modulation of cortical gamma oscillations shapes spatial synchronization and enables phase coding. *PLOS Comput. Biol.*, 11(2): e1004072. https://doi.org/10.1371/journal.pcbi.1004072
22. Pham QC, Tabareau N, Slotine JJ (2009). A contraction theory approach to stochastic incremental stability. *IEEE Trans. Autom. Control*, 54(4): 816–820. https://doi.org/10.1109/TAC.2008.2009619
23. Bolhasani E, Azizi Y, Valizadeh A, Perc M (2017). Synchronization of oscillators through time-shifted common inputs. *Phys. Rev. E*, 95: 032207. https://doi.org/10.1103/PhysRevE.95.032207
24. Lautenbacher R, et al. (2024). Sufficient synchronization conditions for resistively and memristively coupled oscillators of FitzHugh–Nagumo-type. *Discover Appl. Sci.*, 6: 198. https://doi.org/10.1007/s42452-024-05791-8
25. Moravec H (1977). Intelligent Machines: How to get there from here and what to do afterwards. CMU Robotics Archive. https://frc.ri.cmu.edu/~hpm/project.archive/general.articles/1977/smart
26. Chalmers DJ (2012). The Singularity: A Reply. *J. Conscious. Stud.*, 19(7–8): 141–167. https://consc.net/papers/singreply.pdf
27. Wiley K, Koene RA (2015). The fallacy of favoring gradual replacement mind uploading over scan-and-copy. https://arxiv.org/abs/1504.06320
28. Bi GQ, Poo MM (1998). Synaptic modifications in cultured hippocampal neurons: dependence on spike timing, synaptic strength, and postsynaptic cell type. *J. Neurosci.*, 18(24): 10464–10472. https://doi.org/10.1523/JNEUROSCI.18-24-10464.1998
29. Gütig R, Aharonov R, Rotter S, Sompolinsky H (2003). Learning input correlations through nonlinear temporally asymmetric Hebbian plasticity. *J. Neurosci.*, 23(9): 3697–3714. https://doi.org/10.1523/JNEUROSCI.23-09-03697.2003
30. Hogri R, Bamford SA, Taub AH, et al. (2015). A neuro-inspired model-based closed-loop neuroprosthesis for the substitution of a cerebellar learning function in anesthetized rats. *Sci. Rep.*, 5: 8451. https://doi.org/10.1038/srep08451
31. Buccelli S, Bornat Y, Colombi I, et al. (2019). A neuromorphic prosthesis to restore communication in neuronal networks. *iScience*, 19: 402–414. https://doi.org/10.1016/j.isci.2019.07.046
32. Zaaimi B, et al. (2023). Closed-loop optogenetic control of the dynamics of neural activity in non-human primates. *Nat. Biomed. Eng.* (https://pmc.ncbi.nlm.nih.gov/articles/PMC7614485/)
33. Grennan I, et al. (2025). Phase-dependent closed-loop deep brain stimulation of the fornix provides bidirectional manipulation of hippocampal theta oscillations. *Brain Stimulation*. https://doi.org/10.1016/j.brs.2025.04.019
34. Neukart F (2026). A multiscale dynamical framework for continuity-preserving brain replacement. *BioSystems*, 269: 105958. https://doi.org/10.1016/j.biosystems.2026.105958
35. Pacheco Alvaro (2026a). Becoming an Old Part: Incorporation, Causal Handover and Survival through Gradual Neural Replacement. Zenodo preprint. https://zenodo.org/records/24432789
36. Pacheco Alvaro (2026b). Preservation or Compensation?: A Protocol for Testing Whether an Artificial Substitute Takes Over a Neural Component's Causal Contribution. Zenodo preprint. https://zenodo.org/records/24432812
37. Cogitate Consortium, et al. (2025). Adversarial testing of global neuronal workspace and integrated information theories of consciousness. *Nature*, 642: 133–142. https://doi.org/10.1038/s41586-025-08888-1
38. Hinton G, Vinyals O, Dean J (2015). Distilling the knowledge in a neural network. https://arxiv.org/abs/1503.02531
39. Williams RJ (1992). Simple statistical gradient-following algorithms for connectionist reinforcement learning. *Machine Learning*, 8: 229–256.
40. Benettin G, Galgani L, Giorgilli A, Strelcyn JM (1980). Lyapunov characteristic exponents for smooth dynamical systems and for Hamiltonian systems. Part 2. *Meccanica*, 15: 21–30. https://doi.org/10.1007/BF02128237
41. Bobadilla-Suarez S (2026). Unity requires physically enforced agreement. PsyArXiv (2026-11-17) / arXiv:2612.19061. https://doi.org/10.31234/osf.io/dkqep_v1
42. Acerbi L, Dokka K, Angelaki DE, Ma WJ (2018). Bayesian comparison of explicit and implicit causal inference strategies in multisensory heading perception. *PLOS Comput. Biol.*, 14(7): e1006110. https://doi.org/10.1371/journal.pcbi.1006110
43. Lowet E, Roberts MJ, Peter A, Gips B, De Weerd P (2017). A quantitative theory of gamma synchronization in macaque V1. *eLife*, 6: e26642. https://doi.org/10.7554/eLife.26642
44. Kraikivski P (2022). A Dynamic Mechanistic Model of Perceptual Binding. *Mathematics*, 10(7): 1135. https://doi.org/10.3390/math10071135
