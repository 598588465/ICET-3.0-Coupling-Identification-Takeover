# ICET 资料筛选附录 · ICET dataset screening appendix

2026-12-31 · [中文](#zh) · [English](#en)

<a id="zh"></a>

## 中文

### 研究问题和判据

在内源噪声相近时，内部有效因果耦合较强的系统，能否在外部信息分叉较大时仍维持统一体验？这里的“共同在场”指同一观察者在指定时刻体验到至少两项可区分的内容，并感到它们同属当下的一次体验。例如，一个人可以同时看见嘴动、听见声音，也清楚地觉察两者不同步。

本附录定向筛查公开人类研究。下表区分已查阅的数据、说明和论文，并不表示对每项资料都重做了原研究。**在所核材料中，没有一项同时满足以下四项要求。** 这只限制本批资料能回答的问题。

- **B，内部有效因果耦合。** 在限定时窗内分别干预两侧，测量彼此有方向、带符号的纠偏作用。刺激条件、相干性、分类准确率均不能单独标定 B。
- **D，外部信息分叉。** 事先指定同一待判属性上的线索差异并分级操纵。单一画面可用于比较内部状态，但不足以估计容限。强度、时距或标签差异须有依据才能转换为 D。
- **η，内源噪声。** 控制外部输入及历史后，独立估计内部随机变动，区分传感器误差、外加噪声与模型遗漏。下列资料均未核实到符合这一要求且可与其余三项配对的标定。
- **U，统一体验。** 以指定时刻的共同在场报告为观测依据，另测各内容的可见度，区分先后、单项和不确定，并校准报告误差。两项答对、判为同源、融合成一个对象、报告混合或同时按键，各有不同含义。

### 逐项核对

|资料与原始来源|核对到的记录|能回答的问题及限制|
|---|---|---|
|1 · Davidson 等，[eLife](https://doi.org/10.7554/eLife.60031) · [OSF 数据](https://osf.io/hs7fn/) · [实验程序](https://github.com/Davidson-MJ/Run_4TargPFI/blob/df59dd8d9ddc8cb91b7341689f3887aab3bfabf0/supportfiles/ComputeCatchTrials.m#L4)|知觉填充任务中，四个周边目标各对应一键。目标完全消失时按住，重现时松开。另有物理移除目标的对照。核对了按键资料和程序。|可研究多处消失报告的重合及物理移除后的反应。未按键可能包含漏报或反应延迟。移除数量改变了可见内容，没有标定 D 容限。缺少双向 B 和直接的 U 报告。|
|2 · Reteig 等，[论文](https://doi.org/10.1371/journal.pone.0262718) · [OpenNeuro ds001810](https://doi.org/10.18112/openneuro.ds001810.v1.1.0) · [NEMAR on001810](https://nemar.org/dataset/on001810) · [任务程序](https://github.com/lcreteig/AB-tDCS/blob/master/task/mainTask.sce)|快速字母流中先后辨认两个目标。事件表给出目标间隔及两次正误。核对了刺激前后事件和部分 EEG 波形。|可比较两种经颅直流电刺激极性下的顺序辨认。极性不能确定 B 的变化，目标间隔没有标定为 D，两个答案正确也可能源于先后体验。缺直接 U。|
|3 · 双侧运动皮层刺激，[OpenNeuro ds004024](https://doi.org/10.18112/openneuro.ds004024.v1.0.1) · [NEMAR on004024](https://nemar.org/dataset/on004024)|档案含静息 EEG、单脉冲刺激和双侧初级运动皮层配对刺激。核对了清单、头文件及原始波形片段。|可研究通路扰动反应。脉冲间隔是刺激协议参数。即使取得运动通路有效连接读数，也缺少同一任务中的分级 D 和 U，无法建立知觉通路 B 与 U 的对应。|
|4 · Yilmaz 等，[论文](https://doi.org/10.1167/jov.26.1.14) · [OSF](https://osf.io/fqyxb/) · [对比度数据](https://osf.io/download/h928c/)|行为研究。两眼对比度高低组合下，分别按键报告叠加、斑块、行波和瞬时转换。抽查了事件表、字段说明和汇总表。|能区分多种过渡体验。松键还包含其他体验和不确定，不能统一编码为交替。对比度既改变强度又可能改变可见度。未测 EEG 或 B，对比度组合未标定为 D，叠加报告不能独立判定 U。|
|5 · Laukkonen 等，[论文 niae028](https://doi.org/10.1093/nc/niae028) · [OSF 项目](https://osf.io/eudt7/) · [数据子项目](https://osf.io/yhr6b/)|双眼竞争的混合知觉报告区块中，受试者用不同按键区分混合与稳定知觉。所查数据子项目提供试次级汇总，含按键次数和稳态视觉诱发电位指标。|可核对汇总指标。该表没有连续波形与逐时按键序列。混合可包括两图的局部片段，不能确定 U。闪烁频率与试次长短未标定为 D，缺独立 B。|
|6 · Helfrich 等，[论文](https://doi.org/10.1371/journal.pbio.1002031) · [Data S1](https://doi.org/10.5061/dryad.b0r5q)|双稳态点阵任务比较同相与反相交流电刺激。公开表含横向运动报告的时长占比与 γ 相干性。|横向和纵向运动都可以构成统一知觉。相干性不提供带符号的双向 B，固定显示不提供 D 梯度，运动方向不测 U。|
|7 · Bevilacqua 等，[论文](https://doi.org/10.1016/j.isci.2023.107064) · [数据表](https://doi.org/10.5281/zenodo.7969185)|视觉区 V1 与 MT 的双位点刺激、运动方向辨别及连接指标。与第 3 项的双侧运动皮层研究相互独立。|可研究通路方向及辨别阈值。自适应难度未标定为 D，连接指标未验证为所需 B，任务不问 U。公开表间缺少可靠的一一对应关系，不按行序配对。|
|8 · Baker 与 Richard，[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC6553697/) · [数据](https://doi.org/10.6084/m9.figshare.7262201)|重复呈现随时间改变对比度的刺激。档案为左倾与右倾条纹分别设响应列。两图均可见时按较显眼的一幅，等显著时同时按两键。|可研究相同输入下反应的一致性。双按只标记等显著的混合感知。单按仍可包含显著性不等的共同可见，无法据此恢复全部共同在场。没有 B 或直接 U，外加扰动与内部 η 须区分。|
|9 · Tan 与 Zhou，[ScienceDB 记录](https://doi.org/10.57760/sciencedb.psych.01100)|仅核对公开元数据。摘要描述视觉与嗅觉竞争、EEG 频率标记及随吸气追踪的气味报告。|具有跨感觉绑定研究价值。未核实原始逐次文件、指令或 B、D、η 的联合标定，无法确认是否测量 U。此项暂不纳入直接检验。|

### 解读范围

上述资料可以分开研究多目标可见度、刺激后的通路反应和知觉竞争。来自不同参与者或任务的指标不能拼接成同一观察时窗内的 B、D、η 和 U。检验容限应先确定报告标准和时窗，独立核实 B 与 η，再量出多个 D 水平下报告概率如何变化。未能构成这种检验，对理论本身不作正反判定。

<a id="en"></a>

## English

### Research question and criteria

At comparable levels of endogenous noise, can systems with stronger internal causal coupling sustain unified experience at greater levels of external input divergence? Here, *co-presence* means that at a specified instant an observer experiences at least two distinguishable contents as belonging to the same current experience. For example, an observer can see a mouth move and hear a voice together while noticing a delay between them.

This targeted screen covers public human studies. The table distinguishes data inspections from reviews of documentation or papers. It does not imply that every original analysis was replicated. **None of the materials reviewed established all four requirements together.** This finding concerns the scope of the available evidence.

- **B, internal effective causal coupling.** Perturb each side separately and estimate the signed corrective effect in each direction within a stated time window. Stimulation condition, coherence and classification accuracy alone cannot calibrate B.
- **D, external input divergence.** Specify how cues differ along a common task attribute and manipulate that difference across levels. A fixed display can help compare internal states but cannot identify a tolerance curve. Mapping intensity, lag or category differences to D requires justification.
- **η, endogenous noise.** Estimate internal variability independently after controlling for input and history. Separate it from sensor error, externally imposed noise and omitted dynamics. No study below provided a verified calibration meeting this requirement paired with the other three measures.
- **U, unified experience.** Obtain a time-specific report of co-presence, assess individual visibility separately, distinguish succession, single contents and uncertainty, and calibrate reporting error. Correct identification of both targets, judgments of common origin, perceptual fusion, mixture reports and concurrent key presses each have different meanings.

### Study-level assessment

|Study and original sources|Records checked|Interpretation and limitations|
|---|---|---|
|1 · Davidson et al., [eLife](https://doi.org/10.7554/eLife.60031) · [OSF data](https://osf.io/hs7fn/) · [task code](https://github.com/Davidson-MJ/Run_4TargPFI/blob/df59dd8d9ddc8cb91b7341689f3887aab3bfabf0/supportfiles/ComputeCatchTrials.m#L4)|In perceptual filling-in, observers held a separate key for each of four peripheral targets while it was completely invisible and released it on reappearance. Control events physically removed targets. Button records and task code were inspected.|The task measures overlap in reported disappearances and responses to physical removals. Missing presses can reflect omissions or latency. Removing targets changes available content without calibrating D tolerance. Bidirectional B and direct U reports are missing.|
|2 · Reteig et al., [paper](https://doi.org/10.1371/journal.pone.0262718) · [OpenNeuro ds001810](https://doi.org/10.18112/openneuro.ds001810.v1.1.0) · [NEMAR on001810](https://nemar.org/dataset/on001810) · [task code](https://github.com/lcreteig/AB-tDCS/blob/master/task/mainTask.sce)|Observers identified two successive targets in a rapid letter stream. Event tables encode lag and accuracy for each target. Checks covered pre- and post-stimulation events and a subset of EEG waveforms.|Sequential identification can be compared across transcranial direct current stimulation polarities. Polarity does not establish a change in B. Lag was not calibrated as D. Two correct answers can follow successive experiences. Direct U reports are missing.|
|3 · Bilateral motor cortex stimulation, [OpenNeuro ds004024](https://doi.org/10.18112/openneuro.ds004024.v1.0.1) · [NEMAR on004024](https://nemar.org/dataset/on004024)|The archive includes resting EEG, single-pulse stimulation and paired stimulation of the two primary motor cortices. Checks covered the manifest, header information and a sample of the raw signal.|These data permit study of pathway responses. Interpulse timing is a stimulation parameter. Even a valid motor connectivity estimate would lack a paired perceptual task with graded D and U reports linking perceptual B to U.|
|4 · Yilmaz et al., [paper](https://doi.org/10.1167/jov.26.1.14) · [OSF](https://osf.io/fqyxb/) · [contrast data](https://osf.io/download/h928c/)|This behavioral study varied high and low contrast across the eyes. Four keys distinguished superimposition, piecemeal perception, traveling waves and immediate transitions. Checks sampled event tables, field descriptions and summary tables.|No press could also mean other percepts or uncertainty. It cannot be coded uniformly as alternation. Contrast changes strength and may alter visibility. There was no EEG or B measure. Contrast combinations were not calibrated as D. Superimposition alone cannot establish U.|
|5 · Laukkonen et al., [paper niae028](https://doi.org/10.1093/nc/niae028) · [OSF project](https://osf.io/eudt7/) · [data component](https://osf.io/yhr6b/)|In dedicated mixed-report blocks, participants distinguished mixed from stable percepts with separate keys. The inspected data component provided trial summaries, including button counts and steady-state visual evoked potential measures.|The table supports checks of summary measures. It lacks continuous waveforms and time-resolved button sequences. Mixed percepts can include fragments of both images and do not identify U. Flicker rate and trial length were not calibrated as D. Independent B is missing.|
|6 · Helfrich et al., [paper](https://doi.org/10.1371/journal.pbio.1002031) · [Data S1](https://doi.org/10.5061/dryad.b0r5q)|A bistable dot display was viewed during in-phase and antiphase alternating current stimulation. Public tables include time spent reporting horizontal motion and gamma coherence.|Either motion direction can form a unified percept. Coherence lacks signed bidirectional B, the fixed display provides no D gradient, and motion direction does not measure U.|
|7 · Bevilacqua et al., [paper](https://doi.org/10.1016/j.isci.2023.107064) · [tables](https://doi.org/10.5281/zenodo.7969185)|Dual-site stimulation of visual areas V1 and MT, motion discrimination and connectivity measures. This study is independent of the bilateral motor study in row 3.|The study addresses pathway direction and discrimination thresholds. Adaptive difficulty was not calibrated as D, connectivity measures were not validated as the specified B, and the task did not ask about U. Records across tables could not be linked reliably by row order.|
|8 · Baker and Richard, [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6553697/) · [data](https://doi.org/10.6084/m9.figshare.7262201)|Stimuli with time-varying contrast were presented repeatedly. Separate columns record left- and right-tilted gratings. When both were visible, observers selected the more prominent grating or held both buttons if equally salient.|The design addresses response consistency for repeated input. Dual presses mark equally salient mixtures. A single press may hide unequal co-visibility, so the full set of joint experiences cannot be recovered. B and direct U are absent. External perturbations must be distinguished from internal η.|
|9 · Tan and Zhou, [ScienceDB record](https://doi.org/10.57760/sciencedb.psych.01100)|Public metadata only. The abstract describes visual and olfactory rivalry, EEG frequency tagging and inhalation-linked odor reports.|Relevant to crossmodal binding. Trial files, instructions and joint calibration of B, D and η were not verified. Whether the study measured U remains undetermined. Excluded from direct testing pending verification.|

### Scope of inference

These studies address multiple-target visibility, pathway responses to stimulation and perceptual competition separately. Measures from different participants or tasks cannot be assembled into a joint observation of B, D, η and U in one window. A tolerance test requires a prespecified report criterion and time window, independent checks on B and η, and measurements of how report probability varies across D levels. The lack of a qualifying test here provides no verdict on the hypothesis.
