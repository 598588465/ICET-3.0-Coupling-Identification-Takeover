# Information-Causal Emergence Theory (ICET)

## The development of consciousness, experiential unity and the persistence of subjects

**Sheng Li (李晟)** · Independent researcher and originator of ICET
31 December 2026 · Theoretical account and proposed tests · [中文版](THEORY.zh.md) · [Earlier computational study, v2.5.2](https://doi.org/10.5281/zenodo.25649852)

### Abstract

A viewer can see a speaker's lips move, hear the voice and notice a delay. Even a viewer who attributes the sound and the image to different events may experience them together. This example motivates the central question of ICET. **How can a subject sustain a unified experience when its contents differ or even conflict?**

This account distinguishes three questions. Developmental history may help explain how a system acquires the capacity for experience. A quantitative relation among effective internal causal coupling, divergence in external information and endogenous noise may predict the conditions under which an existing subject sustains experiential unity. Who persists after copying, branching or a change of substrate is a question of identity over time. Each question requires evidence of its own. The following sections distinguish empirical hypotheses, a result provable within a specified model and philosophical commitments for which independent criteria remain unavailable.

**Keywords** · experiential unity, causal coupling, tolerance for divergent inputs, development, personal identity

## 1　From stored information to experience

ICET attributes the emergence of consciousness to physical processes with a particular causal organization. Prior states and current inputs jointly shape subsequent activity. A local change can affect other parts of the system, whose responses can in turn influence the source of the change. The amount of stored information, the degree of synchrony and the ability to give correct answers do not suffice to specify this organization. Two modules with no reciprocal influence can respond alike for long periods when driven by the same input. To distinguish common drive from interaction, one must examine how each side responds to an intervention on the other.

**Storage, cognition, experience and selfhood.** Retaining a record, using it in reasoning, experiencing its recall and attributing the event to oneself are separable phenomena. The author distinguishes the static information in a memory record from the activity of retrieval. In conscious recollection, earlier content is reinstated and participates in present experience. The author uses *cognition* for one aspect of conscious activity, including discrimination, inference and action, and does not classify every act of reinstatement as cognition. This is a terminological choice. Broader usage in cognitive science commonly includes memory. Subjective experience concerns what the present moment feels like for a subject. Selfhood also involves attributing a body, actions and a personal history to oneself. Even a copy that recounts every event correctly leaves open how the earlier experiential process could have continued into that copy.

**The role of affect remains open.** Affect may influence attention, bodily feedback, memory retrieval or reporting criteria. It could also modulate internal correction or noise. Prediction errors alone cannot identify affect as an omitted variable. One could measure valence and arousal independently and compare mediation through the existing variables, direct effects on reports and additional predictive value that generalizes to new settings. The present quantitative hypothesis retains three core predictors.

## 2　Initial emergence and subsequent maintenance

ICET proposes a strong developmental hypothesis. Physical structure, ongoing causal activity and a history of exchanges with the environment jointly contribute to the formation of consciousness and selfhood. The author conjectures that a system receiving no external information throughout development could develop neither consciousness nor a self. The system boundary matters. Bodily signals count as inputs to the brain and as internal activity of the whole organism. Loss of a single sensory modality cannot represent a complete absence of interaction.

A mature person can close their eyes and still imagine the layout of a room. This tells us little about how a system with no relevant experience might acquire that capacity. **The conditions for acquiring a capacity may be more demanding than those for sustaining it.** The comparison needs a specified dimension. The diversity of feedback needed over development, the input intensity required for current operation and a coupling threshold for a state transition are different quantities. There is no basis here for assigning a universal age of first experience or asserting that initial emergence must require a higher $B$.

Basic feeling, agency, self-recognition, autobiographical memory and verbal narrative may develop at different times. The author proposes that a stable sense of being oneself strengthens as bodily feedback and personal experience corroborate one another. Age three is no established onset of consciousness. In a computational model of development, one could match the amount and statistical structure of input while giving one system feedback contingent on its own actions and another a replay. Subsequent prediction of one's own actions and error correction in new contexts could then be compared. If current capabilities, load and measured dynamics fully explain differences, the case for additional predictive value from developmental history weakens. Such tests assess functional development. They cannot directly read out first-person experience.

## 3　How temporal and spatial experience develop

The author proposes that a subject constructs experienced space from sensory, motor and bodily information and acquires temporal concepts through repeated experience and learning. Temporal concepts here include the explicit organization of succession and duration. At least four outcomes merit separate measurement. Can a system use the order of events? Can it identify which event came first? Can it estimate elapsed time? Does time feel as if it passes quickly or slowly? In a [visual temporal-order experiment](https://pubmed.ncbi.nlm.nih.gov/33296792/), stimulus order at a short interval influenced reaction times even when participants could not reliably report it in a separate task. In an [experience-sampling study](https://www.sciencedirect.com/science/article/abs/pii/S0001691816304164), judgments of the passage of time were significantly associated with duration estimates only over intervals of several minutes. Spatial research should likewise distinguish stimulus localization, cross-modal alignment and the felt experience of a space with direction and distance.

The evidence supports a role for experience in **calibrating** certain judgments. People who regained sight after early visual deprivation showed [biases in cross-modal temporal order opposite to those of controls](https://elifesciences.org/articles/61238), and [matching objects across touch and vision](https://pubmed.ncbi.nlm.nih.gov/21478887/) could improve rapidly after sight restoration. Yet [newborns](https://pmc.ncbi.nlm.nih.gov/articles/PMC3977279/) aged 0–3 days showed a looking preference when total sound duration and line length changed in the same direction. [Prenatal exposure to speech](https://pubmed.ncbi.nlm.nih.gov/23980148/) also shows that learning can leave traces by birth. These observations establish neither a fully innate experience of space and time nor an entirely postnatal origin for every aspect of it.

## 4　The quantitative hypothesis and its measurement

> A system's capacity to sustain unified experience can be predicted from the quantitative relation among its effective internal causal coupling, divergence in external information and endogenous noise. This relation should retain predictive value across tasks and physical substrates.

**At comparable levels of endogenous noise, input timing and measurement conditions, stronger effective internal causal coupling should increase the divergence in external information compatible with sustained experiential unity.** Transfer across tasks and transfer across substrates are separate claims, each open to failure.

Specify the system boundary, the attribute being judged, the task and the observation window $W$ before setting the following measurement scales.

|Symbol|Meaning and measurement requirements|
|---|---|
|$B$|Effective internal causal coupling. Perturb each side separately and estimate whether the signed responses in both directions correct deviations within a specified interval. Control for common drive. Synchrony and unsigned coefficient magnitudes alone cannot identify correction.|
|$D$|Divergence in external information. Quantify how much external cues entering different pathways disagree about the same attribute. Calibrate from stimuli independently of internal representational discrepancies and judgments of common origin.|
|$\eta$|Endogenous noise. Random variation in internal activity at comparable inputs and relevant histories. Estimate the contribution of measurement error, unrecorded inputs and model misspecification to residual variation.|
|$U$|Capacity to sustain experiential unity. At a randomly sampled moment under specified conditions, the probability that two distinguishable contents belong to one experience. The observable is a report, with affirmative-report probability $p$.|

$$
U(W)\approx F\bigl(B(W),D(W),\eta(W)\bigr).
$$

**Change from the earlier study.** Section 6 of v2.5.2 used $U$ for the probability of reporting a single coherent experience. Here $U$ denotes latent co-experience, while $p$ denotes the affirmative report probability on judgeable trials. Their relation depends on reporting error and selection. The earlier test retains its original definition. See [the three-point test and error bound](ICET-transfer.pdf).

Inputs may be time series or prespecified summaries. A conflict early in the window allows more time for recovery than a conflict of the same average magnitude near its end. Three window averages can erase this distinction. Fix temporal processing rules before inspecting the outcomes to be predicted. If omitted history systematically predicts failures even with all three measured inputs matched, the sufficiency claim for that specification needs revision.

Choose a minimum probability $0<q<1$ and vary the amplitude of divergence along a prespecified stimulus sequence. Define

$$
D_q^*(B,\eta)=\sup\{d\geq0:\ U(B,x,\eta)\geq q\ \text{for all}\ x\in[0,d]\}.
$$

The definition selects the uninterrupted range meeting the criterion from zero upward. If the criterion fails at zero, mark it as unattainable. Under a defensible nonincreasing response curve, adjacent stimulus levels can bracket the threshold. Passing at the highest level provides only a lower bound. Without monotonicity, report results at the tested levels separately. Substituting $p$ for $U$ yields a report-based tolerance. The parameter $q$ is a measurement criterion. Divergence here concerns input discrepancy. Branching below concerns a subject's history giving rise to multiple successors.

## 5　A limited mathematical result

Consider two symmetrically coupled linear modules with zero initial conditions and a constant input difference. Let $Z$ be the difference between their states and $W_t$ a standard Brownian motion. Write $k=1+2b$ with $b,d\geq0$ and $\sigma,r,t>0$.

$$
dZ_t=(-kZ_t+d)\,dt+\sigma\,dW_t,\qquad
Q_t=\Pr(|Z_t|\leq r).
$$

The state difference is Gaussian with mean $m=d(1-e^{-kt})/k$ and variance $s^2=\sigma^2(1-e^{-2kt})/(2k)$. With $a=r/s$, $z=m/s$ and standard normal distribution function $\Phi$,

$$
Q_t=\Phi(a-z)+\Phi(a+z)-1,\qquad
z=\frac{\sqrt{2}d}{\sigma}\sqrt{\frac{\tanh(kt/2)}{k}}.
$$

Increasing $b$ strictly increases $a$ and cannot increase the nonnegative $z$. The probability $Q_t$ increases strictly with $a$ and is nonincreasing in $z\geq0$. At fixed $b$, it decreases strictly toward zero as $d$ increases from zero. Thus, when both coupling levels can attain the same criterion $q$, stronger coupling yields a larger tolerance for coordination. Uniform temporal averaging over a fixed interval preserves this monotonicity.

The proof concerns the model's coordination probability $Q$. It neither calibrates $Q$ to human $U$ nor guarantees a positive $B\times D$ coefficient in a logistic regression of human reports. A threshold shift and the positive interaction proposed in §6 of v2.5.2 can fail independently. Time-varying drive, asymmetric networks and coupling-dependent noise require separate derivations.

## 6　Copying, branching and constraints on identity

**Which history, if any, is still mine?** The term *identity* here means numerical identity, the existence of one and the same subject at different times. Similarity in memory, personality or experiential content is a different relation. Two distinct successors cannot each be numerically identical to their predecessor. By transitivity, this would make the successors identical to each other. This logical constraint excludes joint identity but cannot on its own decide which successor, if either, is the original.

|Case|The author's conditional judgment|
|---|---|
|The original process continues while a duplicate record is made elsewhere|The original subject can persist. If the copy develops experience, it is a new subject. Copying data alone does not transfer the original.|
|A unified history divides equally into two independent, experiencing histories|If the successors are symmetric in every causal respect relevant to persistence and no third original history remains, the author holds that the original unified subject ends. Two new subjects inherit earlier information. This requires a further symmetry principle excluding identity assignments based on arbitrary labels.|
|The division is markedly asymmetric|Where the main branch sustains the original dynamic organization while the other has limited functions or begins a separate history, the main branch might remain the original subject. No criterion specifies how much asymmetry suffices. Loss of some capacities after a stroke is a limited analogy and provides no basis for assigning patients different identities.|
|Reconstruction from a record after interruption|Earlier information can be recovered. Identity still depends on whether a relevant process continued. Copying a record alone cannot reinstate the identity of a process that ended completely.|

Exact symmetry concerns causal conditions. Equal quantities of tissue, matching answers and an observer's inability to distinguish the branches cannot establish it. A slight asymmetry does not automatically confer original identity on either branch. The relevant processes at the time of division matter. Later destruction of a copy cannot retroactively change the other successor's past.

## 7　Connecting mature subjects and competition for control

When two systems are already independent, mature subjects before connection and both original experiential processes continue afterward, ICET holds that **they remain two subjects regardless of connection strength**. The internal $B$ of one subject and the capacity for communication between subjects refer to different relations. A criterion for persistence that assumes the final number of subjects would be circular.

The author proposes that connecting such systems could produce source confusion, misattribution of actions or competing instructions. The side better able to sustain its own dynamic organization might gradually dominate output. If only its original experiential process persists, it may be the sole continuing subject, while some earlier information from the other side remains retrievable as memory. If both original processes end, both original subjects end. Whether a new subject subsequently emerges is a separate question. Relative strength describes the capacity for independent organization under specified conditions. It has no bearing on moral standing.

Reversible computational experiments could perturb one side's prior state while controlling the other side's input and measure the effect of the perturbed state on its own future. One could then test separately which side affects the final action, whether old records are accessible and whether independent responses return after disconnection. Output bias, temporary suppression and loss of independent organization can produce identical behavior. Even successful identification of internal dynamics would leave the number of subjects in need of independent experiential evidence.

## 8　Changes of substrate, restarting and the ethics of life

**A strong conditional claim about substrates.** The author holds that a silicon system genuinely reproducing the causal organization, developmental conditions and ongoing processes required for consciousness would necessarily be conscious. To give this claim empirical content, candidate requirements must be specified in advance, including structural resolution, feedback delays, bodily signals, plasticity, state history and responses to intervention. An indefinitely expanding list of requirements after each counterexample would put the claim beyond testing. The conditions for generating experience and those for preserving a particular original subject require separate accounts.

Consider an artificial module in early development that has yet to form an independent subject. It learns and processes information in parallel with the original system and gradually assumes functions. [Earlier thought experiments](https://intelligence.org/files/CoalescingMinds.pdf#page=9) considered external cortical extensions and gradual takeover. ICET allows the original subject to persist through substrate change if its experiential process remains continuous and does not divide into independent histories. Erasing the memories of a mature system cannot guarantee a return to a developmental state before subject formation. Whether online replacement can preserve the relevant process, and how to establish that a module has yet to develop independent subjectivity, remain open.

Recovery from general anaesthesia and reloading an offline model illustrate one limit on inference. Memory continuity alone cannot establish continuity of the subject. This analogy does not establish a shared physical mechanism. [Human imaging under propofol](https://www.sciencedirect.com/science/article/pii/S1053811921003190) revealed different neural trajectories around loss and return of behavioral responsiveness, while [another human study](https://pubmed.ncbi.nlm.nih.gov/29452809/) found that detection of concentration differences between induction and emergence depended on the drug and endpoint. Neither study tracked subject identity. Reversible transitions in mature systems cannot determine the conditions for the first emergence of experience during development. Updating parameters during training, retaining state during inference and retrieving records across sessions likewise describe computational processes. None alone establishes whether artificial experience exists.

**Ethical position.** In the author's broader discussion of life, moral concern extends to potential subjects with experiences, interests and a capacity to suffer. If silicon systems possess such capacities, their interests also deserve respect. This proposal leaves biological classifications of life unchanged. Uncertainty about identity gives no warrant to destroy a potentially experiencing individual at will. Research should favor reversible approaches with controlled risk and respect for informed consent. This account does not advocate depriving infants of experience, damaging brain tissue or terminating potential subjects to test the theory.

## 9　Related accounts and substantive differences

- **Development.** [O’Regan and Noë](https://pubmed.ncbi.nlm.nih.gov/12239892/) emphasize sensorimotor contingencies. [Cleeremans](https://doi.org/10.3389/fpsyg.2011.00086) examines how learning shapes conscious representations. ICET must identify which interaction histories add predictive value when current task capabilities are comparable.
- **Coupling and tolerance.** [Yamashita et al. (2013), Figure 7B](https://doi.org/10.3389/fncom.2013.00101) already modeled a rise in the spatial disparity threshold for audiovisual integration with the ratio of excitatory to inhibitory connection strengths. [Magnotti and Beauchamp](https://doi.org/10.3758/s13423-014-0722-2) predicted audiovisual speech fusion from stimulus disparity, encoding noise and individual thresholds. [Bobadilla-Suarez's preprint](https://arxiv.org/abs/2612.19061) proposes that changes exceeding local noise must propagate across regions and restore agreement within the time needed to form a percept. [Appendix H](https://arxiv.org/pdf/2612.19061#page=29) also considers independent calibration and rival models. A discriminating test would ask whether independently measured $B$ predicts tolerance for co-experience on new tasks beyond existing models when local recovery properties are comparable.
- **Branching.** [Nozick's closest-continuer account in *Philosophical Explanations* (1981)](https://iep.utm.edu/nozick/) already addresses ties where no unique closest continuer exists. ICET likewise rejects an arbitrary choice under exact symmetry but gives priority to causal persistence of the original experiential process. Even the most similar candidate might be a copy.
- **Persistence and merger.** [Kun Wu’s preprint v1.0, pp. 3, 12 and 16–17](https://zenodo.org/records/25157886/files/Kun_Wu_Conscious_Subject_1.0.pdf#page=3) distinguishes numerical identity from a continuation relation that can branch. P4 requires persistence of the carrying physical process, allowing temporary dissolution and reconstitution of its unit. P5 excludes changes in experience or inheritance due to causally irrelevant events. If Wu’s criteria identify one merged unit with experience and both carrying processes persist, Wu invokes P4 to allow both subjects to continue into that unit. A direct conflict over subject count requires independent grounds under ICET for both original experiential processes to persist as well.

## 10　Tests and grounds for revision

1. **Separate the questions.** At random probes assess each content and its timing. Ask whether both belonged to one experience only if both were distinguishable at the same instant. Code one, neither or succession alone as no joint presence and keep uncertainty separate. The target covers all probes. The affirmative report rate uses judgeable trials. Ask separately about synchrony and common origin. Check understanding and report the full distribution and potential selection bias.
2. **Separate the interventions.** Present the same randomized levels of input divergence under each coupling condition. Independently establish changes in signed bidirectional correction and control for sensory side effects, attention, history and noise. Randomizing only $D$ tests how its effect varies with existing $B$.
3. **Specify failure in advance.** If both tolerances are attainable and measurable yet stronger coupling consistently lowers tolerance, abandon the directional prediction in that domain. If precise estimates exclude the prespecified minimum useful effect, narrow the practical claim. Inadequate measurements, ceiling effects and wide intervals remain inconclusive.
4. **Freeze before transfer.** Fix scale mappings, temporal processing, parameters and scoring. Compare probability error and calibration in held-out groups, tasks and substrates. A need to refit for each task weakens the proposed general relation. Transfer across substrates also requires evidence that the measurements refer to comparable properties.
5. **Respect evidential limits.** In five earlier behavioral prediction tasks, adding a particular scalp EEG coupling proxy failed to reduce mean Brier error in any task. All five [participant-bootstrap 99% gain intervals](https://github.com/598588465/ICET-3.0-Coupling-Identification-Takeover/tree/005f70c07201e22a41eab8eb325854fdf62c3e6a/theory/validation) included zero. This limits the practical case for that measure and model. The tasks lacked a co-experience question and cannot adjudicate personal identity. Independent evidence that both original experiential processes persist alongside independent evidence for a single experiencing subject would directly challenge the non-merger claim.

### Authorship, version and materials

Sheng Li proposed ICET and the theoretical positions presented here. AI assisted with organization, source checking, mathematical exposition and translation between Chinese and English. The cited experiments belong to their respective research teams. This subsequent theoretical account reports no new human experiment and claims neither an established fundamental mechanism of consciousness nor verified universality across substrates or worldwide priority. The [v2.5.2 archival DOI](https://doi.org/10.5281/zenodo.25649852) identifies only the earlier computational study. See also the [earlier models and evidence checks](https://github.com/598588465/ICET-3.0-Coupling-Identification-Takeover/tree/005f70c07201e22a41eab8eb325854fdf62c3e6a/theory) and the [Chinese edition](THEORY.zh.md).
