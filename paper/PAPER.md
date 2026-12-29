---
title: "The Ontology of Learners: Types of Learning, History Boundaries and Collective Repair"
author: "PIATRA . INSTITUTE"
date: "December 2026"
---

## Abstract

When parts of a system train together and later acquire a fresh task, what kind of learner has formed, which components must retain a shared history, and what separates historical coupling from active self-repair? We prove two formal obstructions that break any one-dimensional ladder of learner types: state-augmentation equivalence collapses finite meta-learning stacks into a single fixed transition kernel without interventions isolating meta-states, and monotone score rescalings reverse plasticity curvature while bounded scores exclude sustained positive acceleration. Replacing the ladder with a six-axis operational ontology yields an intervention-defined taxonomy of five learner types bounded at endogenous valuation and phenomenal experience. Recombining trained roles across independent histories while holding fresh-task evaluation fixed determines a unique finest sufficient partition $\pi_* = \bigvee_{\sigma: a_\sigma \ne 0} \sigma$, which can jump to the whole collective while every local marginal or every proper subgroup remains stationary. With at most $k$ donors per assembly, noiseless recovery holds on $\mathcal{V}_{k-1}$ and fails on $\mathcal{V}_k$, and worst-case error amplification obeys $A_k(1/b) \le K(\rho, k) \le A_k(1/B) \le A_k(0)$, attaining the lower bound if and only if $\operatorname{lcm}(1, \dots, k)$ divides $b$. Conversely, a split penalty $g$ on an $r$-state component forces prediction error $e$ to satisfy $1 - 1/r - g \ge \frac{4(\sqrt{2}-1)}{r} e$. For exchangeable collectives, signed independent-mixture variation $\mathcal{C}(P)$ tracks acquisition and split detectability linearly, separates functional regeneration ($\lceil \log_2 \binom{n}{r} \rceil$ bits) from prior identity ($1/r!$), and separates connected majority repair ($(3\rho - \rho^3)/2$) from every cut ($\rho$). No inference of consciousness follows.

## 1. Who learned?

Two laboratories train identical multi-component teams. A single member from the first team can be swapped with its counterpart from the second without changing any individual test score. After the exchange, however, the reassembled team can no longer learn a mapping it has never seen. What did the swap destroy?

One explanation is a learned private convention. Another is a division of labor in which each role learned where the others store information. A third is that replacement broke a communication interface used only when reading out answers. Telling these possibilities apart requires stating what is exchanged, which phase of a fresh task is perturbed, and what counts as learning.

The motivating puzzle comes from Levin's question about who owns an association in a distributed biological system [@levin2025]. When an action and a delayed reward occur in distant tissues, the learned relation need not sit inside either site alone. Pigozzi, Goldstein, and Levin examined a related direction in simulated gene regulatory networks, where associative conditioning altered a measure of causal emergence [@pigozzi2025]. That observation invites a prospective question: when does an organization formed during one learning episode expand what a collection of parts can learn next, and when does that collection deserve classification as a distinct type of learner?

Discussions of learner types often climb a single intuitive ladder: first a system learns, then it learns how to learn, then it preserves plasticity, improves plasticity, and accelerates that improvement, eventually arriving at a collective that "learns to be." That narrative conflates three distinct questions. The first asks which internal mechanisms can be altered by experience. The second asks which historical pairings among components must remain intact for fresh acquisition to succeed. The third asks whether the system actively repairs the organization needed to learn again after damage.

We answer all three questions within one formal framework. First, two elementary obstructions collapse any one-dimensional learning ladder, leading to a six-axis operational space and an intervention-defined taxonomy of five learner types stopped explicitly at endogenous valuation and subjectivity. Second, requiring acquisition scores to stay invariant across every substitution background produces a unique finest history boundary on the partition lattice, which can jump to the whole collective while every individual marginal or every proper subgroup remains stationary. Third, when each assembly draws on at most $k$ independent donors, an exact divisibility criterion determines when balanced sampling attains the minimax worst-case error factor, while a sharp converse bounds state predictability from an observed split penalty. Fourth, signed independent-mixture variation ties exchangeable collective learning to linear split detectability, separates functional regeneration from historical identity, and isolates active internal repair strictly above every separated cut. All results concern finite interventions, exact expectations, and mathematical constructions; no new animal, human, or language-model data are reported.

## 2. An operational ontology and taxonomy of learners

### 2.1 Why a single ladder of learner types collapses

Consider a candidate learning system with internal state $s \in \mathcal{S}$, admissible experiences $d \in \mathcal{D}$, an update kernel $U(\mathrm{d}s' \mid s, d)$, and a response kernel $R(\mathrm{d}y \mid s, x)$ to probes $x$. A deterministic update is a point mass, and $s$ includes every piece of memory carried into subsequent tasks. An experimental protocol fixes a time clock, admissible interventions, a fresh-task distribution, a resource budget $B$, and a bounded scoring rule taking values in $[0, 1]$. Write $P_t(B)$ for the expected gain on a fresh task acquired with budget $B$ after prior history length $t$.

A tempting taxonomy arranges learners along a five-step hierarchy: (1) a system learns from data, (2) learns how to learn, (3) preserves its ability to learn across continued experience, (4) increases its ability to learn, and (5) accelerates the rate at which its ability to learn increases. Each step echoes a genuine research program. Bateson's logical categories separate changes in response from changes in the set of alternatives from which responses are selected [@bateson1972]. Recent cross-disciplinary synthesis defines learning broadly as environment-driven change in behavioral potential [@lovden2026]. Machine learning formalizes fast adaptation through bilevel meta-learning [@finn2017], higher-order meta-learning through nested population updates [@lu2023], plasticity degradation through loss of trainability in continual deep networks [@dohare2024], and supervised update rules through compositional categories [@fong2019].

Nevertheless, assembling these phenomena into a single linear hierarchy fails for two elementary mathematical reasons.

**Proposition 1 (Collapse of the naive learning ladder).** *(a) State-augmentation equivalence: Let a finite $L$-level adaptive stack evolve on states $(\theta, \phi_1, \dots, \phi_L)$ according to $\theta' = U_{\phi_1}(\theta, d)$ and $\phi_j' = M_j(\theta, \phi_1, \dots, \phi_L, d)$ for $1 \le j \le L$, with response kernel $R(\mathrm{d}y \mid \theta, \phi_1, \dots, \phi_L, x)$. Then there exists a single fixed transition kernel $\widetilde{U}$ on the concatenated state $z = (\theta, \phi_1, \dots, \phi_L)$ whose input-output distribution over every finite sequence of experiences and probes is identical. (b) Scale-dependence and boundedness of plasticity curvature: Let $P_0, P_1, P_2 \in (0, 1)$ satisfy $P_0 < P_1 < P_2$. Then there exist strictly increasing smooth bijections $\psi_+, \psi_- : [0, 1] \to [0, 1]$ such that $\psi_+(P_2) - 2\psi_+(P_1) + \psi_+(P_0) > 0$ and $\psi_-(P_2) - 2\psi_-(P_1) + \psi_-(P_0) < 0$. In addition, if a sequence $P_0, P_1, \dots, P_T \in [0, 1]$ satisfies $P_{t+1} - P_t \ge 0$ and $P_{t+2} - 2P_{t+1} + P_t \ge c > 0$ for all $0 \le t \le T - 2$, then $T \le \lfloor \sqrt{2 / c} \rfloor + 1$.*

*Proof.* For part (a), define $\widetilde{U}$ as the joint product transition sending $z = (\theta, \phi_1, \dots, \phi_L)$ and $d$ to $(U_{\phi_1}(\theta, d), M_1(z, d), \dots, M_L(z, d))$, and define $\widetilde{R}(\mathrm{d}y \mid z, x) = R(\mathrm{d}y \mid \theta, \phi_1, \dots, \phi_L, x)$. Induction on time shows that the induced law on trajectories $(d_1, x_1, y_1, \dots, d_T, x_T, y_T)$ is unchanged. For part (b), set $u_i = P_i$ and choose $\psi_+(u) = u^\alpha$ and $\psi_-(u) = 1 - (1 - u)^\alpha$ with $\alpha \ge 1$; both are strictly increasing smooth bijections of $[0, 1]$ fixing $0$ and $1$. Then $\psi_+(u_2) - 2\psi_+(u_1) + \psi_+(u_0) = u_2^\alpha(1 - 2(u_1/u_2)^\alpha + (u_0/u_2)^\alpha) > 0$ for large $\alpha$ because $0 < u_0/u_2 < u_1/u_2 < 1$, whereas $\psi_-(u_2) - 2\psi_-(u_1) + \psi_-(u_0) = (1 - u_1)^\alpha(2 - ((1 - u_2)/(1 - u_1))^\alpha - ((1 - u_0)/(1 - u_1))^\alpha) < 0$ for large $\alpha$ because $(1 - u_0)/(1 - u_1) > 1$. For the horizon bound, summing the second-difference inequality twice from $P_1 - P_0 \ge 0$ gives $P_k - P_0 \ge \frac{1}{2} c k (k - 1)$ for every $k \le T$. Since $P_T - P_0 \le 1$, we have $T(T - 1) \le 2/c$, hence $(T - 1)^2 < 2/c$ and $T \le \lfloor \sqrt{2/c} \rfloor + 1$. $\square$

Part (a) shows that input-output trajectories alone cannot establish recursion depth. A bilevel meta-learner and a single-level learner on an augmented state are observationally indistinguishable unless the experiment can intervene on an identified meta-state $\phi$, for instance by freezing $\phi$ while allowing $\theta$ to continue updating on fresh tasks. Similarly, backpropagation is a differentiation algorithm inside one implementation class rather than a rank in an ontology of learners. Part (b) shows that "accelerating improvement in plasticity" is not an invariant property of behavior. On $(0, 1)$, the trajectory $t^2$ accelerates, its square root $t$ is linear, and its fourth root $t^{1/2}$ decelerates, even though all three represent the same monotone ordering of performance. Any claim about persistence, growth, or curvature of $P_t(B)$ is therefore meaningful only relative to a declared score scale, clock, task distribution, and finite interval.

### 2.2 The six-axis operational space and mutual independence

Rather than ranking learners on one axis, we characterize a candidate system at time $t$ by a six-component operational profile $\mathcal{L}(t) = (I_t, A_t, L_t, M_t, P_t, V_t)$. Each axis corresponds to a specific experimental question and a specific contrast within a declared protocol (Table 1).

| Axis | Operational question | Experimental contrast |
| :----------------------- | :----------------------------------------- | :------------------------------------------------------- |
| Individuation ($I_t$) | Whose past matters together for new learning? | Role-preserving donor exchanges across independent histories |
| Autonomy ($A_t$) | What actively sustains the capacity to learn? | Perturbation recovery with versus without internal repair |
| Learning ($L_t$) | Does experience improve future responses? | Informative exposure versus matched uninformative control |
| Meta-learning ($M_t$) | Can experience alter how updates occur? | Freeze or perturb an identified meta-state $\phi$ vs. free update |
| Plasticity ($P_t$) | How much can be acquired right now? | Fresh-task gain curve $P_t(B)$ at fixed adaptation budget $B$ |
| Valuation ($V_t$) | Who determines what counts as improvement? | Externally imposed probe rewards vs. internally maintained targets |

Table: The six-axis operational ontology of learners. Exact theorems in this paper address individuation, learning, plasticity, and operational repair (autonomy); valuation constrains interpretation.

We assume neither that every axis reduces to a single scalar nor that the axes form a progression in which higher levels imply lower ones. Four minimal constructions establish that these axes can separate cleanly.

**Proposition 2 (Mutual separation of operational axes).** *Within the protocol class of Section 2.1, the operational axes separate in all four of the following ways: (i) autonomy without learning: a system can recover exponentially from arbitrary state perturbations while exhibiting zero informative-minus-control gain on every task; (ii) collective individuation without local change: a multi-role system can shift its history boundary from singletons to the whole group while every individual role's marginal state distribution remains stationary; (iii) historical coupling without autonomy: a multi-role system can exhibit a maximal swap penalty while possessing zero repair capacity after damage; and (iv) joint learning without a history boundary: a multi-role collective can require every member to acquire a fresh task while surviving every donor exchange without loss.*

*Proof.* For (i), let $s_{t+1} = (1 - \alpha) s_t + \alpha s_*$ with $0 < \alpha < 1$, ignoring the experience $d$, and let $R(\cdot \mid s, x)$ output a fixed constant. Every perturbation decays geometrically to $s_*$, whereas $S^{\mathrm{informative}}$ and $S^{\mathrm{control}}$ have identical distributions, giving zero gain. Construction (ii) is proved by Theorem 2 (the relay of Section 4.2) and Section 4.3 (the even-$n$ parity convention). Construction (iii) is realized by the three-role convention of Section 4.1 with no update rule between episodes: swapping $A$ removes all gain ($v(A|BC) = 0$ versus $v(ABC) = 1/2$), yet deleting a role's convention bit leaves no recovery mechanism. For (iv), fix a deterministic public convention shared identically across all training runs (or assign sensor $i$ permanently to channel $i$ in the model of Section 7.1). All $n$ roles remain indispensable to predict the fresh target $B = \prod_{j=1}^n W_j$, yet the trained state distribution $P$ is a point mass, so $P_\pi = P$ for every partition $\pi$ and every exchange preserves full acquisition. $\square$

### 2.3 An intervention-defined taxonomy of learner types

Proposition 1 rules out an observational hierarchy of nested minds, and Proposition 2 shows that the six axes vary independently. Still, empirical and engineering work benefits from a disciplined classification of concrete learning regimes. Grounded in the interventions of Table 1, we define five operational types of learners and separate them from two further hypotheses that lie beyond the present experimental frame (Table 2).

| Type / Stage | Operational label | Identifying intervention | Formal witness in this paper |
| :----------------- | :------------------------------------- | :-------------------------------------------------- | :--------------------------------------- |
| Type I | Fixed-rule state learner | Informative vs. control exposure at fixed $U$ | Direct-example single-role baseline |
| Type II | Intervenably distinct meta-learner | Freeze vs. adapt meta-state $\phi$ on fresh tasks | Proposition 1(a) intervention criterion |
| Type III | Plasticity-preserving / stabilizing learner | Fresh-task curve $P_t(B)$ over continual horizons | Declared-scale $P_t(B)$ tolerance and curvature |
| Type IV | History-bounded collective learner | Donor exchanges yielding $\pi_* > \bot$ on fresh tasks | Theorems 1, 2, 7, 8, and 9 |
| Type V | Regenerative / self-repairing collective | Damage, erasure, or cut tests without re-teaching | Proposition 4 and Theorems 10 and 11 |
| Stage VI | Endogenously valuing learner | Internal target selection independent of observer | Epistemic boundary (Section 2.4) |
| Stage VII | Subject of experience | Phenomenal valence and conscious affect | Epistemic boundary (Section 2.4) |

Table: Intervention-defined taxonomy of operational learner types (Types I–V) and the epistemic boundary separating them from endogenous valuation (Stage VI) and subjective experience (Stage VII).

Each operational type adds a concrete experimental distinction rather than a speculative grade of intelligence. A Type I learner modifies its parameters or memory $\theta$ under a fixed update rule $U$; standard stochastic gradient descent on a fixed architecture sits here. A Type II learner carries a physically or architecturally separable meta-state $\phi$ whose adaptation measurably improves subsequent fresh-task acquisition when compared against a control in which $\phi$ is frozen [@finn2017; @lu2023; @bateson1972]. A Type III learner preserves or restores fresh-task acquisition capacity $P_t(B)$ over extended nonstationary horizons on a declared score scale, resisting the plasticity collapse documented in continual deep networks [@dohare2024].

Types IV and V shift the ontology from a single pre-identified entity to a composite system whose very boundary as a learner can arise from experience. A Type IV learner is a multi-role collective whose fresh-task acquisition depends on keeping components from the same training history together ($\pi_* > \bot$), even when individual parts (Section 4.2) or proper subgroups (Section 4.3) show zero marginal change. A Type V learner goes further: when damaged or perturbed, internal dynamics sustain the learned organization above a persistence threshold (Section 8.1), regenerate full functional learning capacity from surviving parts despite losing prior assignment identity (Section 8.2), or restore reliability through connected internal repair strictly above what any separated cut can achieve (Section 8.3).

### 2.4 The epistemic boundary: endogenous valuation and subjectivity

The phrase "learning to be" has been used to discuss at least three distinct phenomena: acquiring a collective learning capacity, maintaining that capacity autonomously, and instantiating a subject of experience [@levin2025]. Conflating these hypotheses leads directly to overclaiming.

Across theoretical biology and cognitive science, multiple traditions analyze how an agent sustains itself and defines its own boundary. Autopoiesis characterizes living systems by self-producing organizational closure [@varela1974], while free-energy formulations cast persistence as maintaining an attracting statistical boundary [@friston2013]. Information-theoretic individuality tracks temporal persistence across system-environment splits [@krakauer2020]. Causal emergence [@hoel2013], computational closure [@rosas2024], causal discovery of agents [@kenton2023], and aligned error correction through component turnover [@cortespoza2026] each formalize macro-level organization using distinct dynamical or interventional criteria. In gene regulatory network models, associative conditioning can raise causal emergence [@pigozzi2025; @pigozzi2026corr], and in reinforcement learning agents early causal emergence has been reported to correlate with final task reward [@pigozzi2026rl].

Two recent theoretical analyses sharpen the limit of any purely external test. Baltieri and Suzuki compare mathematical frameworks for agency along three dimensions: individuality, normativity, and interactional asymmetry [@baltieri2024]. Abel and colleagues argue that every attribution of agency is fundamentally frame-dependent, resting on an observer's choice of system decomposition, environment boundary, and reference frame [@abel2025]. Amir, van Vugt, and Fraser model how collective agency can arise from preference-based representations over simulated self- and other-oriented experiences [@amir2026]. At a deeper phenomenal level, Solms argues that consciousness is rooted in affective regulation of homeostatic uncertainty rather than in cognitive computation alone [@solms2019].

Our framework accepts frame-dependence explicitly. An experiment declares a role decomposition $N$, an allowed family of exchanges or cuts, and a probe scoring rule $S_a$. Under that declared frame, Types IV and V are mathematically decidable: Theorems 1 through 11 determine which shared histories are necessary for fresh acquisition, how accurately those boundaries can be recovered from limited donors, and whether connected internal repair strictly beats every blocked cut. What these tests cannot establish are Stages VI and VII. Holding the probe fixed externally cannot certify that the collective selected its own objective or generated endogenous normativity (Stage VI). Nor does maintaining a regulatory variable, correcting internal parity errors, or exhibiting a positive split penalty demonstrate felt valence or phenomenal consciousness (Stage VII). A drop in the measured boundary between stimuli is equally compatible with a dormant competency, and a built-in error-correcting rule can pass every Type V test without inventing its own goal.

## 3. History boundaries on the partition lattice

### 3.1 Donor recombination and acquisition versus expression

Let $N = [n] = \{1, \dots, n\}$ index a fixed set of named roles, and let $X = (X_i)_{i \in N} \sim P$ be their joint state after a training history. Draw independent copies $X^{(1)}, X^{(2)}, \dots$ from the same history-generating process; we call each independent run a donor. For any partition $\pi$ of $N$, assemble a composite system by taking all roles within each block $B \in \pi$ from a single donor and assigning distinct independent donors to distinct blocks. The resulting recombined law is the block-marginal product

$$P_\pi = \bigotimes_{B \in \pi} P_B, \qquad P_B = \operatorname{Law}(X_B).$$

The intact assembly corresponds to the single-block partition $\top = \{N\}$, and the fully exchanged assembly corresponds to the singleton partition $\bot = \{\{1\}, \dots, \{n\}\}$. Recombination preserves every individual role marginal $P_{\{i\}}$ and alters only between-block dependence, including dependence induced by shared external conditions during training; practical experiments must therefore stratify or randomize external conditions across runs.

Such block-marginal products appear in population genetics as recombination operators [@baake2016], and restricting attention to role-preserving exchanges parallels the specification of admissible interventions in causal abstraction [@chalupka2016; @rubenstein2017; @geiger2022]. At two roles, comparing matched and crossed pairings shares the algebra of cross-pairing tests for point processes [@albert2015]. More broadly, rearranging trained group members and testing transfer across partners has rich empirical precedent in transactive memory [@moreland1996; @lewis2005; @argote2018], animal collective learning [@collet2023], joint-policy correlation [@lanctot2017], symmetry-breaking conventions in zero-shot coordination [@hu2020], and few-shot partner adaptation [@nekoei2023]. Our goal is not to claim priority for partner swaps, but to isolate fresh acquisition from expression and characterize the exact partition-lattice object determined across all backgrounds.

For each probe $a$ in a finite probe family, draw a fresh task $\tau$ independently of all donors and clone an assembled initial state $x$ into two branches. The informative branch receives informative task examples; the control branch receives a matched uninformative exposure such as examples with independently randomized labels. Both branches receive the same update budget and are evaluated on fresh inputs from $\tau$ through identical assessment channels. Define

$$f_a(x) = \mathbb{E}\bigl[S_a^{\mathrm{informative}} - S_a^{\mathrm{control}} \mid x\bigr], \qquad v_a(\pi) = \int f_a \, \mathrm{d}P_\pi.$$

When scores lie in $[0, 1]$, we have $f_a(x) \in [-1, 1]$. Because randomized labels can actively harm performance, empirical protocols should include a no-update branch and unadapted baselines to distinguish genuine acquisition from control degradation. To separate acquisition from joint expression during testing, the cleanest design uses a fixed local reader that reports a memory written during acquisition with incoming channels closed, paired with a companion experiment that swaps roles only at test time. For non-clonable biological or human learners, $v_a(\pi)$ is defined as the difference of randomized group means under exchangeable assignment and no cross-group contamination. The formalism requires substituted states to remain well-defined; if a swap destroys a physical interface, the measured contrast includes that interface break.

### 3.2 Sufficiency across all substitution backgrounds

Order the finite partition lattice $\mathcal{P}(N)$ by refinement, writing $\sigma \le \pi$ when every block of $\sigma$ is contained in a single block of $\pi$. The meet $\pi \wedge \rho$ consists of all nonempty block intersections, and the join $\pi \vee \rho$ is the transitive closure of the union of their equivalence relations. For a vector of probe scores $v(\pi) = (v_a(\pi))_a$, use the supremum norm $\|u\|_\infty = \max_a |u_a|$.

Testing only whether $v(\pi) = v(\top)$ fails to yield a unique boundary because pairwise compatibilities can mask one another. On three roles, let $v(\rho) = 1$ whenever at least two roles share a donor ($|\rho| < 3$) and $v(\bot) = 0$. Every two-block partition matches $v(\top) = 1$, yet the meet of any two distinct two-block partitions is $\bot$, which drops the score to $0$. Sufficiency must therefore hold across every substitution background.

Define the split cost of a partition $\pi$ across all backgrounds by

$$C_v(\pi) = \max_{\rho \in \mathcal{P}(N)} \|v(\rho) - v(\rho \wedge \pi)\|_\infty.$$

We call $\pi$ sufficient for $v$ if $C_v(\pi) = 0$, meaning that separating histories across the boundaries of $\pi$ has zero effect even when arbitrary other exchanges $\rho$ are already present. The finest sufficient partition is the history boundary of the probe family.

**Theorem 1 (History boundary).** *Every profile $v$ on $\mathcal{P}(N)$ admits a unique Möbius expansion*

$$v(\rho) = \sum_{\sigma \le \rho} a_\sigma, \qquad a_\rho = v(\rho) - \sum_{\sigma < \rho} a_\sigma.$$

*A partition $\pi$ is sufficient for $v$ if and only if $\pi \ge \pi_*$, where*

$$\pi_* = \bigvee_{\sigma:\; a_\sigma \ne 0} \sigma$$

*(with the empty join equal to $\bot$). Adding probes can only coarsen $\pi_*$. Split cost is also subadditive under meets: $C_v(\pi \wedge \lambda) \le C_v(\pi) + C_v(\lambda)$ for all $\pi, \lambda \in \mathcal{P}(N)$.*

*Proof.* The triangular recursion $a_\rho = v(\rho) - \sum_{\sigma < \rho} a_\sigma$ uniquely determines the coefficients $(a_\sigma)$ by induction on block count. For any fixed $\pi$ and any $\rho \in \mathcal{P}(N)$, a partition $\sigma$ satisfies $\sigma \le \rho \wedge \pi$ if and only if $\sigma \le \rho$ and $\sigma \le \pi$. Hence

$$v(\rho \wedge \pi) = \sum_{\sigma \le \rho} a_\sigma \mathbf{1}\{\sigma \le \pi\}.$$

By uniqueness of the expansion, $v(\rho) = v(\rho \wedge \pi)$ holds for all $\rho \in \mathcal{P}(N)$ if and only if $a_\sigma = a_\sigma \mathbf{1}\{\sigma \le \pi\}$ for every $\sigma$, which holds precisely when $\sigma \le \pi$ for every $\sigma$ with $a_\sigma \ne 0$, equivalently $\pi \ge \pi_*$. Adding probes takes the union of active supports $\{\sigma : a_\sigma \ne 0\}$, which can only enlarge the join. For subadditivity, the triangle inequality gives for every $\rho \in \mathcal{P}(N)$,

$$\|v(\rho) - v(\rho \wedge \pi \wedge \lambda)\|_\infty \le \|v(\rho) - v(\rho \wedge \pi)\|_\infty + \|v(\rho \wedge \pi) - v((\rho \wedge \pi) \wedge \lambda)\|_\infty \le C_v(\pi) + C_v(\lambda).$$

Taking the maximum over $\rho$ yields $C_v(\pi \wedge \lambda) \le C_v(\pi) + C_v(\lambda)$. $\square$

Algebraically, Theorem 1 specializes the diagonalization of meet shifts on finite lattices [@puschel2021]; the highest coefficient $a_\top$ is the probe expectation paired with Streitberg's partition-lattice interaction measure [@streitberg1990; @liu2023], and partition-valued functionals also arise in global cooperative games [@alonsomeijide2024]. Our exact enumeration over all 32 binary profiles on $\Pi_3$ confirms all 160 partition-profile sufficiency equivalences and all 800 subadditivity triples directly.

**Corollary 1 (Complete and incomplete probes).** *On a finite state space, if the probe family includes all event indicators, then $\pi$ is sufficient if and only if $P = P_\pi$. Any restricted probe family yields a history boundary refining this full-distribution boundary.*

*Proof.* Taking $\rho = \top$ shows that sufficiency of $\pi$ for all event indicators forces $\int f \, \mathrm{d}P = \int f \, \mathrm{d}P_\pi$ for every indicator $f$, hence $P = P_\pi$. Conversely, if $P = P_\pi$, then every block marginal $P_B$ factors as $\bigotimes_{C \in \pi} P_{B \cap C}$, so $P_\rho = P_{\rho \wedge \pi}$ for every $\rho$. Restricting the probe family shrinks the active support and refines the join. $\square$

Two practical remarks follow immediately. First, exact boundaries are sensitive to estimation noise. If an estimate $\hat{v}$ satisfies $\|\hat{v} - v\|_\infty \le \eta$, then $|C_{\hat{v}}(\pi) - C_v(\pi)| \le 2\eta$ for every $\pi$. When the minimum nonzero split cost obeys a known gap $\gamma > 4\eta$, thresholding at $\gamma / 2$ recovers the exact sufficient partitions; without such a gap, near-sufficient partitions need not possess a unique finest element (for example, $v(\rho) = \epsilon(\mathbf{1}\{1 \sim_\rho 2\} + \mathbf{1}\{1 \sim_\rho 3\})$ gives cost $\epsilon$ for either pair alone and $2\epsilon$ for their meet), so empirical reports should give minimal partitions at a declared tolerance alongside uncertainty bounds. Second, for a scalar gain, the whole-team directional advantage

$$D(v) = v(\top) - \max_{\rho \ne \top} v(\rho) > 0 \qquad (n \ge 2)$$

implies $\pi_* = \top$, whereas the converse fails whenever components interfere and splitting improves performance. Comparing $D(v)$ before and after joint training is far more informative than testing post-training advantage alone.

### 3.3 Realizability by genuine learning tasks

Linear combinations on the partition lattice raise a natural objection: could arbitrary score tables $v(\pi)$ fail to correspond to genuine learning experiments? The next lemma shows that no nontrivial algebraic obstruction exists inside $(0, 1)$.

**Lemma 1 (Realizability).** *Every scalar profile $v : \mathcal{P}(N) \to (0, 1)$ is twice the expected accuracy gain of a finite donor-recombination experiment with independent donors, a fresh random binary target, and a fixed local readout.*

*Proof.* Assign every role of a given donor the same uniformly random integer tag in $[M]$, chosen independently across donors. For an assembly with donor partition $\pi$, the observed partition $\eta$ of equal tags is always a coarsening of $\pi$, defining a stochastic transition matrix $H_M(\pi, \eta)$. Because the probability of any accidental tag collision between distinct donors is at most $\binom{n}{2} / M$, we have $H_M \to I$ as $M \to \infty$. Thus for $M$ sufficiently large, $H_M$ is invertible and $w = H_M^{-1} v$ lies strictly in $(0, 1)$ coordinatewise. During informative acquisition of a fresh fair bit $T$, the assembly inspects the tag pattern $\eta$, stores $T$ with probability $w(\eta)$, and otherwise stores an independent fair coin; during control acquisition it always stores a fair coin. The fixed local reader outputs the stored bit. Its control accuracy is $1/2$ and its informative accuracy is $\frac{1}{2} + \frac{1}{2}(H_M w)(\pi) = \frac{1}{2} + \frac{1}{2} v(\pi)$, so twice the expected gain equals $v(\pi)$. $\square$

Lemma 1 is deliberately artificial. Its role is defensive: it ensures that linear counterexamples and minimax witnesses constructed on $\mathcal{P}(N)$ represent achievable experimental tables, while illustrating why behavioral swap profiles alone cannot rule out an arbitrary tag-matching mechanism.

## 4. Collective emergence invisible to parts and subgroups

### 4.1 A three-role convention with zero top interaction

A teacher $A$ and two recipients $B, C$ share a binary convention drawn by a single fair coin per training run; the convention dictates whether two transmitted symbols keep or swap meanings. A fresh task is $y = z \oplus T$, where $T \in \{0, 1\}$ is an independent fair bit and $\oplus$ denotes addition modulo $2$. From one labeled example, $A$ infers $T$ and sends it encoded under $A$'s convention to one recipient chosen uniformly from $\{B, C\}$. That recipient decodes the symbol using its own convention and stores the resulting bit. At test time, that recipient alone labels a new input with no further communication. The control branch replaces the example's label with an independent fair bit.

An intact sender-recipient pair achieves accuracy $1$ in the informative branch, whereas a mismatched pair scores $1/2$. The control scores $1/2$ in every assembly. Exact enumeration over all donor bit assignments yields

$$v(\pi) = \frac{1}{4}\bigl(\mathbf{1}\{A \sim_\pi B\} + \mathbf{1}\{A \sim_\pi C\}\bigr)$$

and the complete score table in Table 3.

| Donor partition | Informative accuracy | Control accuracy | Gain $v(\pi)$ |
| :-------------- | :------------------: | :--------------: | :-----------: |
| $ABC$ | 1 | 1/2 | 1/2 |
| $AB \mid C$ | 3/4 | 1/2 | 1/4 |
| $AC \mid B$ | 3/4 | 1/2 | 1/4 |
| $A \mid BC$ | 1/2 | 1/2 | 0 |
| $A \mid B \mid C$ | 1/2 | 1/2 | 0 |

Table: Exact accuracies and acquisition gains for the three-role binary convention across all five partitions of $\{A, B, C\}$.

Here $a_{AB|C} = a_{AC|B} = 1/4$ and $a_\top = 0$, yet the join gives $\pi_* = ABC$ and $D(v) = 1/4$. A whole-team history boundary therefore does not require a nonzero highest-order interaction $a_\top$. Restricting assessment to recipient $B$ alone collapses the boundary to $AB \mid C$, confirming that the same trained ensemble has different boundaries under different probes. Giving $A$ two independent outgoing conventions (one shared with $B$ and one with $C$) produces the exact same score table, showing that the probe table does not uniquely identify the internal joint distribution.

### 4.2 A relay with stationary local marginals and a common-cause confound

Consider $m + 1$ roles arranged along a path with $m \ge 1$ links. Link $i$ carries two endpoint signs $L_i, R_i \in \{-1, 1\}$, initially independent and fair across all links. Each link has an independent exponential clock of rate $\lambda > 0$. At its first tick, link $i$ synchronizes by copying $L_i$ to $R_i$, after which both signs stay fixed. A role's local state at the probe consists solely of its incident signs, with no event flags or logs.

To acquire the fresh binary task above, the first role encodes $T$ as a sign and passes it down the path; link $i$ multiplies the traveling sign by $L_i R_i$, and the final role stores the received sign and answers privately. The control passes an independent fair sign. Any role given a direct local example can always learn the task with gain $1/2$.

**Theorem 2 (Collective growth with stationary local marginals).** *At every time $t \ge 0$, the marginal state distribution of every single role is unchanged. For the relay probe,*

$$v_t(\pi) = \frac{1}{2}\bigl(1 - e^{-\lambda t}\bigr)^m \mathbf{1}\{\pi = \top\}.$$

*Consequently $\pi_*(0) = \bot$ and $\pi_*(t) = \top$ for every $t > 0$. For $m \ge 2$, the intact gain $v_t(\top)$ accelerates on $0 < t < \log(m)/\lambda$ and decelerates for $t > \log(m)/\lambda$.*

*Proof.* At every time, each individual sign $L_i$ or $R_i$ is marginally fair, and the two signs incident to an interior role belong to independent links, so every role's local distribution remains uniform on $\{-1, 1\}$ or $\{-1, 1\}^2$. On a single link inside one donor block, $\mathbb{E}[L_i R_i] = 1 - e^{-\lambda t}$, whereas any link crossing a donor boundary has $\mathbb{E}[L_i R_i] = 0$ by independence and symmetry. Because link histories are mutually independent within each donor, the products $L_i R_i$ remain independent across links even when donors recur along the path. Informative accuracy is $(1 + \mathbb{E}\prod_{i=1}^m L_i R_i)/2$, control accuracy is $1/2$, and every proper partition $\pi \ne \top$ cuts at least one link, giving the displayed formula. Applying Theorem 1 gives $\pi_*(t) = \top$ for all $t > 0$. Setting $u = e^{-\lambda t}$, differentiating twice yields

$$\frac{\mathrm{d}^2}{\mathrm{d}t^2} v_t(\top) = \frac{1}{2} m \lambda^2 u (1 - u)^{m - 2}(m u - 1),$$

which is strictly positive for $u > 1/m$, i.e. $0 < t < \log(m)/\lambda$, and strictly negative thereafter. $\square$

Theorem 2 separates collective emergence from both individual improvement and meta-learning. Every link adapts at a strictly decreasing rate under a fixed update rule, yet their conjunction generates an interval of positive curvature in collective gain without any hierarchy of learned optimizers. For $m = 4$ links ($5$ roles), the intact gain accelerates up to $\lambda t = \log 4 \approx 1.3863$, reaching $v_t(\top) = 81/512 \approx 0.1582$ at the inflection point (Figure 1A). Meanwhile, the jump from $\bot$ to $\top$ at $t = 0$ highlights the need for a detection scale: reaching split penalty $\epsilon \in (0, 1/2)$ requires time

$$t_\epsilon = -\lambda^{-1}\log\bigl(1 - (2\epsilon)^{1/m}\bigr) = \lambda^{-1}\log m + O_\epsilon(1).$$

At $\epsilon = 0.05$, the scaled detection delay $\lambda t_{0.05}$ increases from $0.3801$ at $m = 2$ to $0.8263$ at $m = 4$, $1.3859$ at $m = 8$, and $2.0096$ at $m = 16$. An exact history boundary can therefore exist long before finite-sample experiments can detect it.

![Left: analytic relay gain for $m = 4$ links showing positive curvature on $0 < \lambda t < \log 4$ while direct local learning stays constant at $1/2$ and every proper split scores $0$. Right: mean-field persistence drift $(\mathrm{d}p/\mathrm{d}t)/\alpha = (1 - p)p^4 - (\delta/\alpha)p$ (Section 8.1) at $\delta/\alpha = 0.08$ (below the threshold $27/256$, showing unstable and stable positive roots as open and filled circles) versus $\delta/\alpha = 0.13$ (global decay to zero).](figures/relay_persistence.pdf){width=100%}

The relay also exposes an exact common-cause confound. Replace directional copying ($L_i \to R_i$) by an external broadcast that, at each link's first clock tick, writes a fresh fair sign simultaneously to both endpoints. At every fixed checkpoint $t$, the joint distribution of all $2m$ signs is identical to that of the copying model, so no complete panel of donor recombinations at time $t$ can tell the two mechanisms apart. Separating internal interaction from a shared exogenous cause requires an earlier intervention: perturbing $L_i$ before the clock rings moves $R_i$ in the copying relay but leaves $R_i$ fair under the broadcast device. Donor recombination identifies whose histories must stay paired without determining how those histories were generated.

### 4.3 Subgroup-invisible learning in an even-$n$ parity convention

In the relay, single-role marginals stay stationary, but adjacent pairs of roles become correlated. Can a collective acquire a fresh learning capacity while leaving the joint distribution of every proper subgroup completely unchanged?

Let $n \ge 2$ be even, and let a fair sign $H \in \{-1, 1\}$ specify a convention shared across training and subsequent tasks. Each site $i \in [n]$ holds one binary memory $X_i \in \{-1, 1\}$. Conditional on $H = h$, consider the distribution

$$P_h(x) = 2^{-n}\left(1 + h\rho \prod_{i=1}^n x_i\right), \qquad 0 \le \rho \le 1, \quad x \in \{-1, 1\}^n.$$

This state arises from a single noisy calibration step. Initialize $X_1, \dots, X_n$ as independent fair signs. A teacher reports whether $\prod_{i=1}^n X_i$ matches $H$, flipping the verdict independently with probability $(1 - \rho)/2$. On a negative verdict, one designated site flips its sign; the verdict and all temporary signals are then erased. Because flipping one sign bijects the two parity classes, the post-calibration law conditional on $H = h$ is exactly $P_h$.

Summing out any single coordinate $x_j$ kills the product term $\prod_{i=1}^n x_i$, so every proper subset of $n - 1$ or fewer sites has independent fair signs both before and after training, even conditional on $H$. Pooled over $H$, even the full joint state $X$ is uniform on $\{-1, 1\}^n$. Our exact rational script verifies all one-site deletions and pooled laws for $n \in \{2, 4, 6, 8\}$ across $\rho \in \{0, 1/3, 3/5, 1\}$ (32 conditional laws total).

Now present a fresh fair target $B \in \{-1, 1\}$. The informative example is $Y = HB$, while the control is an independent fair sign; the collective stores $Y$ alongside its calibrated signs and predicts $B$ without further feedback. Given $(X, Y)$, the predictor $Y \prod_{i=1}^n X_i$ is Bayes optimal with informative accuracy $(1 + \rho)/2$ and gain $G = \rho / 2$ over the control accuracy $1/2$. By contrast, every proper subset of sites scores $1/2$ even when given $Y$, and every multi-donor assembly scores $1/2$ even when all donors trained under the identical convention $H$, because every proper block marginal is uniform. Here learning lives exclusively in the $n$-way parity relation across the entire collective; Section 7.3 derives its exact signed-mixture cost and Section 8.3 uses three such tracks to separate active internal repair from every blocked cut.

## 5. Finite-donor identification and sharp error amplification

### 5.1 Rank threshold and random-coloring recovery

Estimating $v(\pi)$ across all partitions requires up to $n$ independent training histories in a single trial. In practice, an experimentalist may only be able to combine at most $k < n$ independent donors in any single assembly, while repeating experiments across many fresh draws. Which unobserved profiles can be recovered from accessible entries $\{v(\pi) : |\pi| \le k\}$, and how much does measurement noise amplify?

For a partition $\sigma \in \mathcal{P}(N)$, define its rank $\operatorname{rk}(\sigma) = n - |\sigma|$, the number of equality constraints in a spanning forest of its blocks. Write $\mathcal{V}_d$ for the subspace of scalar profiles whose Möbius expansion in Theorem 1 satisfies $a_\sigma = 0$ whenever $\operatorname{rk}(\sigma) > d$. Notice that $\mathcal{V}_d$ restricts the interaction order of the measured score rather than the parameter count of the underlying system. Any score that decomposes as a sum of functions over subsets of at most $d + 1$ roles lies in $\mathcal{V}_d$, though the converse fails: a product of two disjoint pair equalities has rank $2$ on four roles. The three-role convention of Section 4.1 lies in $\mathcal{V}_1$, whereas the $m$-link relay of Section 4.2 has rank $m$.

**Theorem 3 (Rank threshold and sampling formula).** *For $1 \le k < n$, the accessible entries $\{v(\pi) : |\pi| \le k\}$ uniquely determine every $v \in \mathcal{V}_{k-1}$. On $\mathcal{V}_k$, they need not even determine the history boundary $\pi_*$. Specifically, for any target $\rho \in \mathcal{P}(N)$ and $1 \le q \le k$, color the blocks of $\rho$ independently and uniformly with $q$ colors and merge like-colored blocks to form a random coarsening $\rho_q$. Then for every $v \in \mathcal{V}_{k-1}$,*

$$v(\rho) = \sum_{q=1}^k \frac{(-1)^{k-q} q^{k-1}}{(q - 1)!(k - q)!}\,\mathbb{E} v(\rho_q).$$

*Proof.* For a basis indicator $\zeta_\sigma(\pi) = \mathbf{1}\{\sigma \le \pi\}$, the event $\sigma \le \rho_q$ occurs if and only if all blocks of $\rho$ lying inside each block of $\sigma \vee \rho$ receive the same color. Under uniform independent $q$-coloring, this probability is $q^{-(|\rho| - |\sigma \vee \rho|)}$. Because each equality constraint in $\sigma$ merges at most two blocks, the exponent satisfies $0 \le |\rho| - |\sigma \vee \rho| \le \operatorname{rk}(\sigma) \le k - 1$. By linearity, $g(1/q) = \mathbb{E} v(\rho_q)$ is a polynomial in $1/q$ of degree at most $k - 1$. At $t = 0$, only terms with $|\sigma \vee \rho| = |\rho|$ (that is, $\sigma \le \rho$) survive, so $g(0) = \sum_{\sigma \le \rho} a_\sigma = v(\rho)$. Lagrange interpolation at the nodes $t_q = 1/q$ ($1 \le q \le k$) evaluated at $t = 0$ has weights

$$L_q(0) = \prod_{\substack{1 \le j \le k \\ j \ne q}} \frac{-1/j}{1/q - 1/j} = \frac{(-1)^{k-q} q^{k-1}}{(q - 1)!(k - q)!},$$

giving the displayed formula.

For failure on $\mathcal{V}_k$, select $k + 1$ roles and let $u(\pi)$ be the indicator that those $k + 1$ roles come from $k + 1$ distinct donors. Then $u(\pi) = 0$ whenever $|\pi| \le k$, matching the identically zero profile on all accessible entries. Inclusion-exclusion over pair equalities among the $k + 1$ roles writes $u$ as a linear combination of $\zeta_\sigma$ supported on those $k + 1$ roles, every such $\sigma$ having $\operatorname{rk}(\sigma) \le k$, so $u \in \mathcal{V}_k$. Every pair among the $k + 1$ roles carries coefficient $-1$, so the boundary of $u$ joins all $k + 1$ roles while the zero profile has boundary $\bot$. Subtracting a small positive multiple of $u$ from a positive constant yields the same ambiguity with nonnegative monotone scores. $\square$

The injectivity portion of Theorem 3 is the partition-lattice instance of the geometric-lattice incidence rank theorem of Dowling and Wilson [@dowling1975]. The coloring proof adds an explicit experimental estimator requiring only $k$ randomized assignment schemes per target $\rho$, even when the full partition lattice is large.

### 5.2 Sharp amplification and the divisibility criterion

Suppose every accessible observation $v(\pi)$ ($|\pi| \le k$) is measured to within deterministic absolute error $\epsilon$. For an inaccessible target $\rho$ with $b = |\rho| > k$ blocks, define the worst-case amplification factor

$$K(\rho, k) = \max\Bigl\{|v(\rho)| : v \in \mathcal{V}_{k-1},\; \max_{|\pi| \le k} |v(\pi)| \le 1\Bigr\}.$$

By finite linear programming duality (splitting signed reconstruction weights $w_\pi = w_\pi^+ - w_\pi^-$), $K(\rho, k)$ equals the minimum $\ell_1$-norm $\sum_{|\pi| \le k} |w_\pi|$ over all exact linear estimators $v(\rho) = \sum_{|\pi| \le k} w_\pi v(\pi)$ valid on $\mathcal{V}_{k-1}$. If $v^*$ attains the maximum, then $\pm \epsilon v^*$ both match zero observations within $\epsilon$, so no nonlinear estimator can achieve a smaller worst-case error than $K(\rho, k)\epsilon$. By Lemma 1, centering at $1/2$ with small $\epsilon$ realizes these adversarial profiles as genuine learning experiments.

For $1 \le q \le k$, define the reciprocal-node Lagrange basis and Lebesgue function

$$L_q(t) = \prod_{\substack{1 \le j \le k \\ j \ne q}} \frac{t - 1/j}{1/q - 1/j}, \qquad A_k(t) = \sum_{q=1}^k |L_q(t)|.$$

Let $M_k = \operatorname{lcm}(1, \dots, k)$ and $B = M_k \lceil b / M_k \rceil$. We first establish a compact simplex extremum lemma that drives both the finite-donor lower bound below and the exact signed-mixture norm in Section 7.1.

**Lemma 2 (Elementary symmetric extremum on a capped support).** *Let $e_j(p) = \sum_{1 \le i_1 < \dots < i_j} p_{i_1} \cdots p_{i_j}$ denote the $j$-th elementary symmetric polynomial. Over probability vectors $p$ supported on at most $k$ coordinates, the extrema of $F(p) = \sum_{j=1}^k c_j j! e_j(p)$ are attained at uniform vectors supported on $q$ coordinates for some $1 \le q \le k$. If those uniform values strictly alternate as $(-1)^{k-q}$ (or $(-1)^{k-q+1}$) for $1 \le q \le k$, then only uniform vectors can attain $|F(p)| = 1$.*

*Proof.* This specializes the simplex extremum principle for symmetric multiaffine polynomials [@kovacec2012; @acevedo2025]. Fix all coordinates of $p$ except two positive entries $x, y$ with fixed sum $s = x + y$. By symmetry and multiaffinity, $F$ reduces to $a + b x (s - x)$ for constants $a, b$. On $x \in [0, s]$, this quadratic is monotonic on $[0, s/2]$ and symmetric about $s/2$, so any interior extremizer with $x \ne y$ must satisfy $b = 0$. Hence merging $(x, y) \mapsto (s, 0)$ preserves the value of $F$. Repeating merges whenever two positive entries differ reaches a uniform vector on some $q \le k$ coordinates without changing $F$, proving the first claim. Now suppose $|F(p)| = 1$ at a nonuniform vector $p$ on $r \le k$ positive coordinates under strict alternation. Because $p$ is a global extremizer, every unequal pair $(x, y)$ has $b = 0$. Averaging the largest and smallest positive entries $(x_{\max}, x_{\min}) \mapsto (\frac{s}{2}, \frac{s}{2})$ keeps $F$ fixed while strictly reducing $\sum p_i^2$ by $\frac{1}{2}(x_{\max} - x_{\min})^2$; iterating converges to the uniform $r$-point vector with the same value $F(p) = \pm 1$. Yet merging one unequal pair first to reach support $r - 1$ and then averaging to uniformity preserves $F(p)$ at the uniform $(r - 1)$-point vector as well, contradicting strict alternation between adjacent support sizes. $\square$

**Theorem 4 (Sharp finite-donor amplification and divisibility).** *For every target partition $\rho$ with $b > k$ blocks,*

$$A_k(1/b) \le K(\rho, k) \le A_k(1/B) \le A_k(0).$$

*Equality $K(\rho, k) = A_k(1/b)$ holds if and only if $M_k$ divides $b$. When $M_k \mid b$, the balanced design that for each $q \in \{1, \dots, k\}$ assigns exactly $b/q$ target blocks uniformly at random to each of $q$ donors, combined with weights $L_q(1/b)$, is minimax optimal. For fixed $k$, $K(\rho, k) = A_k(1/b) + O_k(b^{-2})$ as $b \to \infty$.*

*Proof.* *Lower bound.* Pick one representative role from each of the $b$ blocks of $\rho$. For any partition $\pi \in \mathcal{P}(N)$, let $p(\pi)$ be the probability vector giving the fractions of these $b$ representatives falling in each block of $\pi$. The polynomials $b_j(t) = \prod_{\ell=1}^{j-1}(1 - \ell t)$ ($1 \le j \le k$, with $b_1 \equiv 1$) have distinct degrees $0, \dots, k - 1$ and form a basis of polynomials of degree at most $k - 1$. Let $h$ be the unique polynomial of degree at most $k - 1$ satisfying $h(1/q) = \operatorname{sgn} L_q(1/b) = (-1)^{k-q}$ for $1 \le q \le k$, expand $h(t) = \sum_{j=1}^k c_j b_j(t)$, and define $v(\pi) = \sum_{j=1}^k c_j j! e_j(p(\pi))$. For a uniform vector $p$ on $q$ points, $j! e_j(p) = (q)_j / q^j = b_j(1/q)$, so $v(\pi) = h(1/q) = (-1)^{k-q}$. By Lemma 2, $|v(\pi)| \le 1$ whenever $|\pi| \le k$. At the target $\rho$, $p(\rho)$ is uniform on $b$ points, so $v(\rho) = h(1/b) = \sum_{q=1}^k (-1)^{k-q} L_q(1/b) = A_k(1/b)$ because $L_q(1/b)$ alternates in sign as $(-1)^{k-q}$ for $b > k$. Finally, $j! e_j(p(\pi))$ is the probability that $j$ representatives sampled independently with replacement land in $j$ distinct blocks of $\pi$; repeated picks contribute zero, and for any fixed distinct $j$-tuple the distinct-block indicator expands by inclusion-exclusion into equality indicators $\zeta_\sigma$ of rank at most $j - 1 \le k - 1$. Hence $v \in \mathcal{V}_{k-1}$, proving $K(\rho, k) \ge A_k(1/b)$.

*Upper bound.* Place the $b$ target blocks uniformly without replacement into $B$ slots, of which $B/q$ carry each of $q$ colors ($1 \le q \le k$, all dividing $B$ by definition of $M_k$), and merge blocks receiving the same color into a random coarsening $\widetilde{\rho}_q$. We claim that $\mathbb{E} v(\widetilde{\rho}_q)$ is a polynomial in $1/q$ of degree at most $k - 1$ whose value at $1/B$ is $v(\rho)$. By linearity, test a basis indicator $\zeta_\sigma$ with $\operatorname{rk}(\sigma) \le k - 1$, which enforces a partition $\tau$ on the $b$ target blocks with $\operatorname{rk}(\tau) = |\rho| - |\sigma \vee \rho| \le k - 1$. Draw independent uniform slots $J_1, \dots, J_b \in [B]$ and condition on all $J_i$ being distinct; the conditioning probability is $(B)_b / B^b$, independent of $q$. Expanding the indicator of distinct slots by inclusion-exclusion over slot-coincidence partitions $\alpha$ gives terms weighted by $B^{-\operatorname{rk}(\alpha)}$. Conditional on slot coincidences along $\alpha$, the distinct $\alpha$-blocks receive independent uniform slots (allowing further collisions), whose colors are independent uniform on $[q]$. The color constraints required by $\tau$ then hold with probability $q^{-(|\alpha| - |\alpha \vee \tau|)}$, where $0 \le |\alpha| - |\alpha \vee \tau| \le \operatorname{rk}(\tau) \le k - 1$. Summing over $\alpha$ produces a single polynomial in $1/q$ of degree at most $k - 1$ valid for every divisor $q$ of $B$. Setting $q = B$ assigns each slot a unique color, so distinct slots yield distinct colors and $\widetilde{\rho}_B = \rho$. Interpolating at $t = 1/B$ from $q = 1, \dots, k$ therefore yields $v(\rho) = \sum_{q=1}^k L_q(1/B) \mathbb{E} v(\widetilde{\rho}_q)$, proving $K(\rho, k) \le A_k(1/B)$. On $0 \le t \le 1/k$, every factor $|t - 1/j| = 1/j - t$ is nonincreasing, so $A_k(1/B) \le A_k(0)$. For fixed $k$, $0 \le 1/b - 1/B < M_k / b^2$ and $A_k$ is Lipschitz on $[0, 1/k]$, giving $K(\rho, k) = A_k(1/b) + O_k(b^{-2})$.

*Necessity of divisibility.* Suppose $K(\rho, k) = A_k(1/b)$, and let $(w_\pi)_{|\pi| \le k}$ be an optimal weight vector with $\sum |w_\pi| = A_k(1/b)$. Pairing $w$ with the dual extremizer $v^*$ above gives $A_k(1/b) = v^*(\rho) = \sum w_\pi v^*(\pi) \le \sum |w_\pi| |v^*(\pi)| \le A_k(1/b)$, forcing $|v^*(\pi)| = 1$ whenever $w_\pi \ne 0$. By the strict-alternation clause of Lemma 2, every active partition $\pi$ must induce a uniform vector $p(\pi)$ on $q$ nonempty classes, which requires $q \mid b$. Letting $W_q = \sum_{\pi : |\operatorname{supp} p(\pi)| = q} w_\pi$ (zero if no such $\pi$ exists), applying the exact reconstruction to each $j! e_j(p(\cdot)) \in \mathcal{V}_{k-1}$ gives $\sum_{q=1}^k W_q b_j(1/q) = b_j(1/b)$ for $1 \le j \le k$. Because $(b_j)$ is a basis, this uniquely forces $W_q = L_q(1/b) \ne 0$ for every $1 \le q \le k$, so every $q \in \{1, \dots, k\}$ must divide $b$, i.e. $M_k \mid b$. $\square$

The asymptotic iid factor $A_k(0) = \sum_{q=1}^k \frac{q^{k-1}}{(q-1)!(k-q)!} = \frac{1}{k!}\sum_{q=1}^k \binom{k}{q} q^k$ connects Theorem 4 directly to minimal-deviation polynomials on the simplex [@xu2004] and Janson's finite exchangeability constants [@janson2021], which reappear as the exact collective norm $\kappa_n$ in Section 7. Two immediate corollaries settle the two-donor case completely and show that internal splitting of target blocks never helps.

**Corollary 2 (Two donors).** *For any target $\rho$ with $b > 2$ blocks, $K(\rho, 2) = 3 - 4/b$ when $b$ is even and $K(\rho, 2) = 3 - 4/(b + 1)$ when $b$ is odd.*

*Proof.* For even $b$, $M_2 = 2 \mid b$, so Theorem 4 gives $K(\rho, 2) = A_2(1/b) = |1 - 2/b| + 2(1 - 1/b) = 3 - 4/b$. For odd $b$, $B = b + 1$ gives the upper bound $A_2(1/(b+1)) = 3 - 4/(b+1)$. On any two-block partition of the $b$ representatives, the most balanced split places $(b - 1)/2$ and $(b + 1)/2$ representatives on the two sides, so the fraction $z$ of unordered distinct pairs sharing a donor lies in $[z_{\min}, 1]$ where $z_{\min} = (b - 1)/(2b)$, whereas $z = 0$ at $\rho$. The rank-one profile $v(\pi) = (1 + z_{\min} - 2z)/(1 - z_{\min})$ satisfies $|v(\pi)| \le 1$ for $|\pi| \le 2$ and attains $v(\rho) = (1 + z_{\min})/(1 - z_{\min}) = 3 - 4/(b + 1)$. $\square$

**Corollary 3 (Reduction to target blocks).** *For any target $\rho$ with $b > k$ blocks, $K(\rho, k)$ equals the singleton-target norm on $b$ roles. In particular, even when $M_k$ does not divide $b$, experiments that split the blocks of $\rho$ internally cannot reduce the optimal worst-case error factor.*

*Proof.* Restricting any profile $v \in \mathcal{V}_{k-1}$ to coarsenings of $\rho$ sends each basis indicator $\zeta_\sigma$ to the induced constraint $\sigma \vee \rho$ on the $b$ blocks of $\rho$, whose rank $|\rho| - |\sigma \vee \rho| \le \operatorname{rk}(\sigma) \le k - 1$ cannot increase; this shows the restricted problem has optimum at most $K(\rho, k)$ and lifts any optimal $b$-role linear estimator using coarsenings alone. Conversely, lifting any feasible $b$-role profile to $\mathcal{P}(N)$ by evaluating it on one representative per block of $\rho$ extends every basis partition by singletons (preserving rank) without increasing the number of donors among the representatives, preserving the target evaluation. $\square$

### 5.3 Numerical verification, balanced designs, and misspecification

Our exact rational verifier checks all 12,943 basis-target reconstruction pairs across $2 \le n \le 6$, $2 \le k \le \min(n, 4)$, and $b > k$, including all 1,254 divisible balanced-design cases, with zero discrepancies. As a concrete design, take $b = 6$ target blocks and $k = 3$ donors ($M_3 = 6 \mid 6$). Let $V_1, V_2, V_3$ denote the intact mean, the mean over uniform random $3 + 3$ splits, and the mean over uniform random $2 + 2 + 2$ splits. Theorem 4 gives the minimax-optimal estimator

$$v(\rho) = \frac{1}{6} V_1 - \frac{5}{3} V_2 + \frac{5}{2} V_3,$$

with error factor $13/3 \approx 4.3333$, compared with $9$ for the iid coloring formula. At entrywise input error $\epsilon = 0.01$, the worst-case reconstruction error is at most $13/300 \approx 0.0433$, and no procedure using all three-donor partitions can improve that uniform worst-case bound. Table 4 compares optimal balanced factors against the iid factor $A_k(0)$ across canonical divisible configurations.

| Target blocks $b$ | Donor cap $k$ | Optimal balanced factor $A_k(1/b)$ | iid formula factor $A_k(0)$ |
| :---------------: | :-----------: | :--------------------------------: | :-------------------------: |
| 6 | 2 | $7/3$ (2.333) | 3 (3.000) |
| 6 | 3 | $13/3$ (4.333) | 9 (9.000) |
| 12 | 3 | $13/2$ (6.500) | 9 (9.000) |
| 12 | 4 | $134/9$ (14.889) | $85/3$ (28.333) |
| 60 | 5 | $512{,}321/6{,}750$ (75.899) | $275/3$ (91.667) |
| 60 | 6 | $8{,}557{,}207/37{,}500$ (228.192) | $4{,}529/15$ (301.933) |

Table: Exact rational error amplification factors for minimax balanced designs ($M_k \mid b$) compared with the iid coloring formula $A_k(0)$.

When $M_k$ does not divide $b$, $K(\rho, k)$ can be computed directly by solving the primal and dual linear programs on the partition-incidence matrix $Z_{\pi, \sigma} = \mathbf{1}\{\sigma \le \pi\}$ (rows $|\pi| \le k$, columns $\operatorname{rk}(\sigma) < k$); relabeling symmetry allows collapsing rows and columns to integer partitions, while our independent solver checks the full unreduced matrices up to $b = 7, k = 4$ (715 rows and 512 columns, duality gap at most $1.21 \times 10^{-9}$; Table 5 and Figure 2A).

| $b$ | $k$ | Rows | Cols | Lower $A_k(1/b)$ | Exact LP $K(\rho, k)$ | Upper $A_k(1/B)$ |
| :-: | :-: | :--: | :--: | :--------------: | :-------------------: | :--------------: |
| 3 | 2 | 4 | 4 | 1.66667 | 2.00000 | 2.00000 |
| 4 | 3 | 14 | 14 | 2.50000 | 3.33333 | 4.33333 |
| 5 | 3 | 41 | 36 | 3.56000 | 4.33333 | 4.33333 |
| 6 | 3 | 122 | 81 | 4.33333 | 4.33333 | 4.33333 |
| 7 | 3 | 365 | 162 | 4.91837 | 5.31667 | 6.50000 |
| 7 | 4 | 715 | 512 | 8.14286 | 10.08333 | 14.88889 |

Table: Independent full-matrix primal and dual linear program optima for $K(\rho, k)$ compared with the analytic bounds of Theorem 4. Equality with the lower bound occurs if and only if $M_k \mid b$ (here $b = 6, k = 3$).

Notice that at $b = 5, k = 3$ the padded design happens to attain the numerical optimum $4.33333$, whereas at $b = 4, k = 3$ it is strictly suboptimal ($3.33333$ versus $4.33333$). For a real experiment where the true score violates the rank assumption by a tail $v = v_{\mathrm{low}} + r$ with $v_{\mathrm{low}} \in \mathcal{V}_{k-1}$ and $\|r\|_\infty \le \delta$, any exact signed design of norm $K_0$ obeys the triangle-inequality error bound

$$|\hat{v}(\rho) - v(\rho)| \le K_0 \epsilon + (1 + K_0)\delta.$$

By Theorem 3, no amount of replication using at most $k$ donors can certify a small tail $\delta$; extra donors are required to validate low-order structure. For Monte Carlo estimation of a single target using an exact signed design with weights $w_q$ ($\sum |w_q| = K_0$), drawing design index $q$ with probability $|w_q| / K_0$, running a fresh independent trial with outcome $Z \in [-1, 1]$, and reporting $K_0 \operatorname{sgn}(w_q) Z$ is unbiased. With $s$ independent trials, Hoeffding's inequality [@hoeffding1963] bounds sampling error by $K_0 \sqrt{2 \log(2 / \alpha) / s}$ with probability at least $1 - \alpha$ (replacing $\alpha$ by $\alpha / J$ for simultaneous coverage across $J$ targets). Reusing trained donor checkpoints across trials breaks independence and requires a clustered or randomization variance analysis.

![Left: finite-donor error amplification for $k = 3$ ($M_3 = 6$) across target block counts $b$, showing the analytic lower bound $A_3(1/b)$, padded upper bound $A_3(1/B)$, iid ceiling $A_3(0) = 9$, exact LP optima for $b \le 7$, and exact lower-bound attainment at multiples of $6$. Right: sharp binary predictability envelope ($r = 2$) bounding the split-penalty deficit $1/2 - g$ against Bayes prediction error $e$, showing tangency to the universal linear bound $2(\sqrt{2} - 1)e$ at $e_* = 1/(2\sqrt{2})$ and why the uniform-prior line $e$ fails for arbitrary actual marginals.](figures/donor_predictability.pdf){width=100%}

## 6. What a large split penalty certifies

The donor-exchange problem has a direct inverse: if swapping one component produces a large drop in acquisition gain, what does that imply about how tightly that component's state is coupled to the rest of the collective?

Isolate one component $X$ taking values in a finite state space of size $r \ge 2$, and group all remaining roles into $Y$. Let $P$ be the intact joint law of $(X, Y)$ and $Q = P_X \otimes P_Y$ be the recombined law obtained by replacing $X$ from an independent donor. For any measurable score $0 \le f \le 1$, let $g = \mathbb{E}_P f - \mathbb{E}_Q f$ be the split penalty (for raw gains $f_a \in [-1, 1]$, shift to $(1 + f_a)/2$ so $g$ is half the raw gain difference). Denote by $e = 1 - \mathbb{E}\max_{1 \le i \le r} \mathbb{P}(X = i \mid Y)$ the minimum Bayes error probability for predicting $X$ from $Y$.

**Theorem 5 (Sharp uniform predictability bound).** *For arbitrary marginal probabilities $P_X$ and arbitrary $Y$,*

$$1 - \frac{1}{r} - g \ge \frac{4(\sqrt{2} - 1)}{r}\, e.$$

*The universal constant $4(\sqrt{2} - 1) \approx 1.6569$ cannot be increased uniformly over $r \ge 2$. For $r = 2$, the exact lower envelope of $1/2 - g$ as a function of $e \in [0, 1/2]$ is*

$$\begin{cases} e - e^2 / 2, & 0 \le e \le 1/3, \\ 1/2 - 2e + 4e^2, & 1/3 \le e \le 1/2. \end{cases}$$

*Proof.* Write $p_i = \mathbb{P}(X = i)$, $q_i = \mathbb{P}(X = i \mid Y)$, and let $O = 1 - \operatorname{TV}(P, Q) = \mathbb{E}\sum_{i=1}^r \min(p_i, q_i)$, where $\operatorname{TV}(P, Q) = \sup_A |P(A) - Q(A)|$. Since $0 \le f \le 1$ gives $g \le \operatorname{TV}(P, Q) = 1 - O$, it suffices to bound $O - 1/r$ from below.

For each realization of $Y$, sort the posterior entries $q_{(1)} \ge \dots \ge q_{(r)}$, put $q_{(r+1)} = 0$ with a fixed tie-breaking order, and decompose the posterior as a convex mixture of uniform distributions on its top $s$ labels with weights $s(q_{(s)} - q_{(s+1)})$ for $1 \le s \le r$. This top-set decomposition [@hledik2019] preserves both the marginal $p$ and the Bayes error $e$, because every nested top set shares the maximizing label. Because $\min(p_i, \cdot)$ is concave, replacing each posterior by its top-set mixture cannot increase $O$. We may therefore assume that the posterior is uniform on a random nonempty subset $S \subseteq [r]$ of size $s = |S|$, yielding

$$O = \mathbb{E}\left[\frac{1}{s} \sum_{i \in S} \min(s p_i, 1)\right], \qquad e = \mathbb{E}\left[1 - \frac{1}{s}\right], \qquad p_i = \mathbb{E}\left[\frac{\mathbf{1}\{i \in S\}}{s}\right].$$

First suppose $r \ge 3$ and put $u = 1/r$, $c = 4(\sqrt{2} - 1)$. Using $\mathbb{E}[\frac{1}{s}\sum_{i \in S} (p_i - u)^2 / p_i] = \sum_{i \in \operatorname{supp} p} (p_i - u)^2 = \sum_i p_i^2 - 2u + |\operatorname{supp} p| u^2$ and $\mathbb{E}[\frac{1}{s}\sum_{i \in S} p_i] = \sum_i p_i^2$, we obtain

$$O - u \ge \mathbb{E}\left[\frac{1}{s} \sum_{i \in S} \left(\frac{(p_i - u)^2}{p_i} + \min(s p_i, 1) - p_i\right)\right],$$

because the right-hand side equals $O - 2u + |\operatorname{supp} p| u^2 \le O - u$ (every selected label has $p_i > 0$). Inside the sum, when $s p_i \le 1$, the bracket equals $s p_i + u^2 / p_i - 2u \ge 2u(\sqrt{s} - 1) \ge c u (1 - 1/s)$ by AM-GM; the second inequality holds at $s = 1$ and follows for all $s \ge 2$ since $2s / (\sqrt{s} + 1)$ increases with $s$ and equals $4(\sqrt{2} - 1) = c$ at $s = 2$. When $s p_i > 1$, the bracket equals $1 - 2u + u^2 / p_i \ge (1 - u)^2$; since $s \le r$ implies $1 - 1/s \le 1 - u$ and $r \ge 3$ implies $r - 1 \ge 2 > c$, we again have $(1 - u)^2 \ge c u (1 - 1/s)$. Taking expectations proves the bound for $r \ge 3$.

For $r = 2$, let $p \le 1/2$ be the smaller marginal. The uniform pair subset occurs with probability $2e$, while the two singleton subsets occur with probabilities $p - e$ and $1 - p - e$ (requiring $e \le p \le 1/2$). Direct evaluation gives

$$O - \frac{1}{2} = 2\left(\frac{1}{2} - p\right)^2 + 2pe.$$

Minimizing this quadratic over $p \in [e, 1/2]$ at $p = \max(e, (1 - e)/2)$ produces the exact piecewise envelope in the theorem statement. For $0 < e \le 1/3$, the ratio $(e - e^2/2)/e = 1 - e/2 \ge 5/6 > 2(\sqrt{2} - 1)$. For $1/3 \le e \le 1/2$, the ratio $(1/2 - 2e + 4e^2)/e = 1/(2e) - 2 + 4e$ attains its unique minimum $2(\sqrt{2} - 1)$ at $e_* = 1/(2\sqrt{2}) \approx 0.3536$ (with $p_* = (1 - e_*)/2 \approx 0.3232$). Every such posterior mixture defines a valid joint law $(X, Y)$, and taking $f$ to be the indicator of $\{P > Q\}$ attains $g = \operatorname{TV}(P, Q) = 1 - O$, proving sharpness. $\square$

Choosing the reference product $Q = P_X \otimes P_Y$ (using the actual marginal $P_X$, as in utility-privacy tradeoffs [@rassouli2020]) rather than the uniform distribution $U_X \otimes P_Y$ changes the sharp constant. Against the uniform law, the top-set decomposition yields $O_{\mathrm{unif}} - 1/r \ge 2e / r$, matching the uniform-reference reverse inequality of Rioul [@rioul2023]. The binary equality point $e_* = 1/(2\sqrt{2})$ in Figure 2B proves that the stronger constant $2$ cannot hold against actual nonuniform marginals.

In exact rational verification across 7,389 flat-subset posterior mixtures (1,326 for $r = 2$, 3,003 for $r = 3$, and 3,060 for $r = 4$), every mixture obeys both the universal inequality and the binary piecewise envelope, with grid minimum ratio $0.82857$ approaching $2(\sqrt{2} - 1) \approx 0.82843$. Concretely, if $r = 2$ and an observed swap yields $g = 0.49$, Theorem 5 guarantees $e \le 0.0121$ from the uniform linear bound and $e \le 0.0101$ from the exact binary envelope. Two caveats keep the interpretation honest: the theorem guarantees statistical predictability of $X$ from $Y$ in principle without providing an efficient decoder or a causal direction, and it applies only when the swap replaces the entire variable $X$ independently.

## 7. Signed independent-mixture cost and collective acquisition

The history boundary $\pi_*$ records which parts must stay paired, while Theorem 5 bounds predictability for a single cut. For exchangeable collectives, where all roles are symmetrically structured, a single geometric quantity measures how far the collective's joint distribution departs from any probabilistic mixture of independent identically distributed (iid) individuals.

Let $X = (X_1, \dots, X_n)$ have an exchangeable law $P$ on a finite alphabet $\mathcal{A}$. Following Janson's framework for tensor norms and exchangeable signed mixtures [@janson2021], define for any signed exchangeable array $\nu$ on $\mathcal{A}^n$ the minimum signed iid variation norm

$$\|\nu\|_{\mathrm{iid}} = \min\left\{\|\lambda\|_{\mathrm{var}} : \nu = \int p^{\otimes n}\,\mathrm{d}\lambda(p)\right\}, \qquad \mathcal{C}(P) = \|P\|_{\mathrm{iid}},$$

where $\lambda$ ranges over finite signed Borel measures on the probability simplex $\Delta(\mathcal{A})$. Because a symmetric statistic vanishing on every product $p^{\otimes n}$ corresponds to a homogeneous polynomial vanishing identically on the nonnegative orthant, iid products span the finite-dimensional space of symmetric arrays, and the unit ball of $\|\cdot\|_{\mathrm{iid}}$ is the compact convex hull of $\{\pm p^{\otimes n} : p \in \Delta(\mathcal{A})\}$. A probability law satisfies $\mathcal{C}(P) = 1$ if and only if it is an ordinary positive mixture of iid products; whenever $\mathcal{C}(P) > 1$, representing $P$ from independent individuals unavoidably requires negative mixing mass at least $(\mathcal{C}(P) - 1)/2$.

**Theorem 6 (Operational meaning of signed iid variation).** *For any bounded score $f$ of the collective state, let $a_f = \inf_p \mathbb{E}_{p^{\otimes n}} f$ and $b_f = \sup_p \mathbb{E}_{p^{\otimes n}} f$ be the least and greatest expectations over iid product laws. If $|\mathcal{A}| \ge 2$, then*

$$\frac{\mathcal{C}(P) - 1}{2} = \sup_{0 \le f \le 1,\; b_f > a_f} \frac{(\mathbb{E}_P f - b_f)_+}{b_f - a_f}.$$

*The supremum is unchanged if $f$ is restricted to optimal delayed accuracies of memory acquisition experiments.*

*Proof.* Any minimizing signed measure $\lambda = \lambda_+ - \lambda_-$ for $P$ has total mass $\lambda_+(\Delta) - \lambda_-(\Delta) = 1$ and total variation $\lambda_+(\Delta) + \lambda_-(\Delta) = \mathcal{C}(P)$, so its positive and negative masses are $1 + c$ and $c$ with $c = (\mathcal{C}(P) - 1)/2$. For any $f$, this gives $\mathbb{E}_P f \le (1 + c) b_f - c a_f = b_f + c(b_f - a_f)$, proving the upper bound. If $c = 0$, both sides vanish. Otherwise, Hahn-Banach separation produces a symmetric statistic $T$ with $|\mathbb{E}_{p^{\otimes n}} T| \le 1$ for all $p$ and $\mathbb{E}_P T = \mathcal{C}(P) = 1 + 2c$. Equality forces $b_T = 1$ and $a_T = -1$, so $(\mathbb{E}_P T - b_T)/(b_T - a_T) = c$. Affinely rescaling the finite range of $T$ into $[0, 1]$ leaves the ratio invariant. Finally, given any $f : \mathcal{A}^n \to [0, 1]$, present an independent fair bit, store it with probability $f(X)$ and otherwise store a blank, and erase all other records; optimal delayed accuracy conditional on $X$ is $(1 + f(X))/2$, an increasing affine transformation that preserves the ratio. $\square$

**Proposition 3 (Impossibility under conditionally independent public-seed channels).** *Suppose that, given a public random seed $U$ independent of $X \sim P$, every role independently applies the same stochastic channel $K_U$ to its own state using independent local randomness, producing $X' \sim P'$. Then $\mathcal{C}(P') \le \mathcal{C}(P)$.*

*Proof.* Pushing each product factor $p^{\otimes n}$ through $K_U^{\otimes n}$ produces $(p K_U)^{\otimes n}$. Representing $P = \int p^{\otimes n}\,\mathrm{d}\lambda(p)$ yields $P' = \int \mathbb{E}_U[(p K_U)^{\otimes n}]\,\mathrm{d}\lambda(p)$, whose total variation is at most $\|\lambda\|_{\mathrm{var}}$. $\square$

Proposition 3 clarifies what signed variation can and cannot certify. Shared public noise applied identically across independent agents cannot increase $\mathcal{C}$, yet an external dealer assigning distinct predetermined roles can create maximal $\mathcal{C}$ instantaneously with no learning at all. Like the history boundary, $\mathcal{C}(P)$ is an operational tool inside a randomized intervention rather than a snapshot detector of agency.

### 7.1 Role allocation and the exact diagonal norm

Consider $n \ge 2$ identical sensors and $n$ input channels. Each sensor keeps one address $X_i \in [n]$. Once addresses are fixed, draw independent fair signs $W_1, \dots, W_n \in \{-1, 1\}$; sensor $i$ stores only $(X_i, W_{X_i})$. After the inputs vanish, a reader observing all $n$ stores predicts the parity product $B = \prod_{j=1}^n W_j$. The control branch supplies an independent vector of signs during acquisition while retaining the original target $B$.

Let $g(P) = \mathbb{P}_P\{X_1, \dots, X_n \text{ are all distinct}\}$. When all $n$ channels are covered, $B$ is determined with certainty; if any channel is missed, its independent fair sign makes $B$ completely unpredictable given all stores. Optimal accuracy and gain over control are therefore

$$A(P) = \frac{1 + g(P)}{2}, \qquad G(P) = \frac{g(P)}{2},$$

while any assessment restricted to a proper subset of stores always scores $1/2$. The next theorem proves the exact maximum signed cost on $[n]^n$ inline from Lemma 2, showing that perfect collective acquisition and maximal signed iid cost coincide.

**Theorem 7 (Perfect acquisition and maximal signed cost).** *For an exchangeable law $P$ on $[n]^n$, let $\chi_n$ be uniform over permutations of $[n]$ and define*

$$\kappa_n = \frac{1}{n!} \sum_{q=1}^n \binom{n}{q} q^n.$$

*Then $A(P) = 1 \iff P = \chi_n \iff \mathcal{C}(P) = \kappa_n$. More generally, with $g = g(P)$,*

$$\max\bigl(1, \kappa_n(2g - 1)\bigr) \le \mathcal{C}(P) \le \kappa_n - \frac{4(1 - g)}{n!}.$$

*Proof.* For each nonempty subset $A \subseteq [n]$, let $u_A$ be uniform on $A$. Inclusion-exclusion gives the exact signed iid decomposition

$$\chi_n = \frac{1}{n!} \sum_{\varnothing \ne A \subseteq [n]} (-1)^{n - |A|} |A|^n u_A^{\otimes n}.$$

Indeed, any ordered tuple $x \in [n]^n$ whose distinct labels form a set $D$ of size $r = |D|$ receives total weight $\frac{1}{n!} \sum_{A \supseteq D} (-1)^{n - |A|} = \frac{1}{n!} \mathbf{1}\{r = n\}$, matching $\chi_n$. The total variation of this signed measure is $\frac{1}{n!} \sum_{q=1}^n \binom{n}{q} q^n = \kappa_n$, proving $\mathcal{C}(\chi_n) \le \kappa_n$.

For the matching lower bound, consider polynomials $F(p) = \sum_{j=1}^n c_j j! e_j(p)$ on the simplex $\Delta([n])$. Choosing $(c_1, \dots, c_n)$ so that $F(u_q) = (-1)^{n - q}$ for uniform $q$-point laws ($1 \le q \le n$) solves a nonsingular lower-triangular system with diagonal entries $q! / q^q > 0$. By Lemma 2, $|F(p)| \le 1$ on the entire simplex $\Delta([n])$. Since $F(p)$ is the expectation under $p^{\otimes n}$ of the statistic $T(X) = \sum_{j=1}^n c_j \mathbf{1}\{X_1, \dots, X_j \text{ distinct}\}$, its symmetrization satisfies $|\mathbb{E}_{p^{\otimes n}} T| \le 1$ everywhere. Evaluating $\mathbb{E}_{\chi_n} T$ against the inclusion-exclusion expansion above yields

$$\mathbb{E}_{\chi_n} T = \frac{1}{n!} \sum_{\varnothing \ne A \subseteq [n]} (-1)^{n - |A|} |A|^n F(u_A) = \frac{1}{n!} \sum_{q=1}^n \binom{n}{q} q^n = \kappa_n.$$

By duality (as in Theorem 6), $\mathcal{C}(\chi_n) \ge \kappa_n$, so $\mathcal{C}(\chi_n) = \kappa_n$.

Every exchangeable law $P$ on $[n]^n$ is a convex mixture of uniform permutation orbits, each obtained by applying a map $\phi : [n] \to [n]$ to $\chi_n$ (which cannot increase $\|\cdot\|_{\mathrm{iid}}$ since pushing $u_A$ through $\phi$ yields a probability law). If an orbit repeats at least one label (so $\phi$ identifies two indices $i \ne j$), then in the pushed-forward inclusion-exclusion formula the two singleton terms $u_{\{i\}}^{\otimes n}, u_{\{j\}}^{\otimes n}$ and the opposite-signed pair term $-2^n u_{\{i, j\}}^{\otimes n}$ all collapse onto the same point-mass product $\delta_{\phi(i)}^{\otimes n}$, cancelling at least $2 \cdot (1 + 1)/n! = 4/n!$ of variation (since the positive and negative signs cancel $2$ units of total variation for each unit matched, and the pair coefficient has magnitude $2^n \ge 4 > 2$). Averaging over all orbits proves $\mathcal{C}(P) \le \kappa_n - 4(1 - g)/n!$, showing $\mathcal{C}(P) = \kappa_n \iff g = 1 \iff P = \chi_n$. Finally, writing $P = g \chi_n + (1 - g) Q$ when $g < 1$ with $\mathcal{C}(Q) \le \kappa_n$ gives $\kappa_n = \mathcal{C}(\chi_n) \le (\mathcal{C}(P) + (1 - g)\kappa_n)/g$ by the triangle inequality, hence $\mathcal{C}(P) \ge \kappa_n(2g - 1)$. $\square$

Our exact rational verifier confirms the triangular dual witness and ordered-tuple masses for every $2 \le n \le 8$, giving $\kappa_2 = 3$, $\kappa_3 = 9$, $\kappa_4 = 85/3 \approx$ 28.33, $\kappa_5 = 275/3 \approx$ 91.67, $\kappa_6 = 4{,}529/15 \approx$ 301.93, $\kappa_7 = 9{,}065/9 \approx$ 1,007.22, $\kappa_8 = 118{,}717/35 \approx$ 3,391.91, and $\kappa_{10} = 111{,}304{,}237/2{,}835 \approx$ 39,260.75. For $n = 4$ sensors, the greatest iid coverage is $\beta = 4!/4^4 = 3/32$, capping any positive iid mixture at accuracy $35/64 = 54.6875\%$, whereas uniform distinct roles reach $100\%$ accuracy with $\mathcal{C}(\chi_4) = 85/3$.

### 7.2 Dynamic coupling between signed cost, acquisition, and split detection

Initialize $n$ sensors at independent uniform addresses (law $U$, coverage $\beta = n!/n^n$, which maximizes coverage among all positive iid mixtures by AM-GM since $n! \prod_{j=1}^n p_j \le n!/n^n$). Notice that $U$ and $\chi_n$ share identical uniform single-sensor marginals. At each training round, if all $n$ addresses are distinct, the group freezes; otherwise all sensors redraw independently and uniformly (using one broadcast collision bit). After $t \ge 0$ rounds,

$$P_t = (1 - a_t) U + a_t \chi_n, \qquad a_t = 1 - (1 - \beta)^t, \qquad A_t = \frac{1 + \beta + (1 - \beta) a_t}{2}.$$

Because the dual statistic $T$ from Theorem 7 satisfies $\mathbb{E}_U T = 1$ (since $U = u_{[n]}^{\otimes n}$ and $F(u_{[n]}) = (-1)^0 = 1$) and $\mathbb{E}_{\chi_n} T = \kappa_n$, convexity of $\mathcal{C}$ combines with the dual lower bound $\mathbb{E}_{P_t} T = (1 - a_t) + a_t \kappa_n$ to give the exact linear identity

$$\frac{\mathcal{C}(P_t) - 1}{\kappa_n - 1} = \frac{A_t - A_0}{1 - A_0} = a_t.$$

A matched broadcast schedule drawn independently of the team's actual collisions leaves $U$ completely unchanged by Proposition 3; retention conditional on the collective state is what creates the organization. Every proper donor split also immediately detects the emergent collective.

**Theorem 8 (Every proper split is detectable).** *For any partition $\pi$ of $[n]$, let $A_t(\pi)$ be the fresh-task accuracy after drawing each block of $\pi$ from an independent team at round $t$. Then for every $t \ge 0$,*

$$D_t = A_t - \max_{\pi \ne \top} A_t(\pi) = \frac{a_t}{2}\left(1 - \frac{1}{n}\right) = \frac{n - 1}{2n}\,\frac{\mathcal{C}(P_t) - 1}{\kappa_n - 1}.$$

*Thus the history boundary jumps from $\pi_* = \bot$ at $t = 0$ to $\pi_* = \top$ after a single training round while every individual sensor's marginal stays uniform.*

*Proof.* Relative to $U$, a block of size $k$ occupying $k$ specified distinct addresses has likelihood ratio $h_k = 1 - a_t + a_t n^k / (n)_k$. Summing over all $n!$ permutations gives recombined coverage $g_t(\pi) = \beta \prod_{B \in \pi} h_{|B|}$. The sequence $r_k = n^k / (n)_k$ has strictly increasing successive ratios $r_{k+1}/r_k = n / (n - k)$ and is therefore log-convex. Adding a nonnegative constant $1 - a_t$ to a nonnegative log-convex sequence preserves log-convexity by Cauchy-Schwarz: $((1 - a_t) + a_t r_k)^2 \le ((1 - a_t) + a_t r_{k-1})((1 - a_t) + a_t r_{k+1})$. Consequently, transferring one unit from a smaller positive block to a larger block cannot decrease $\prod_{B \in \pi} h_{|B|}$. With $h_1 = 1$, the maximum over proper partitions is attained by the $(n - 1, 1)$ split, whose coverage is $\beta h_{n-1} = \beta(1 - a_t) + a_t / n$. Subtracting from $g_t(\top) = \beta(1 - a_t) + a_t$ and dividing by $2$ yields $D_t = \frac{a_t}{2}(1 - 1/n)$. $\square$

Exact rational enumeration confirms Theorem 8 across all 2,465 proper block-size partitions for $2 \le n \le 14$ and five time points ($t \in \{0, 1, 2, 4, 9\}$). No global broadcast bit is even necessary to converge to $\chi_n$: if each colliding pair carries an independent rate-$1$ clock and at each tick one endpoint chosen fairly redraws uniformly (a decentralized collision rule related to musical-chairs allocation [@rosenski2016]), the number of occupied channels never decreases, filling a vacancy with probability $j / n$ when $j$ channels are vacant. Starting from $r$ vacancies, the expected event count to full coverage is $n \sum_{j=1}^r 1/j$, absorption is almost sure, and symmetry preserves uniform single-sensor marginals throughout.

### 7.3 Exact signed cost of the subgroup-invisible parity convention

Returning to the even-$n$ parity convention $P_h(x) = 2^{-n}(1 + h\rho \prod_{i=1}^n x_i)$ of Section 4.3, we obtain a closed-form link between signed variation and collective learning gain even though every proper subgroup stays uniform.

**Theorem 9 (Exact signed cost of the parity convention).** *For even $n \ge 2$ and $0 \le \rho \le 1$, the conditional laws $P_h$ ($h = \pm 1$) and acquisition gain $G = \rho / 2$ of Section 4.3 satisfy*

$$\max_{h = \pm 1} \mathcal{C}(P_h) = 1 + 2^{n-1}\rho, \qquad \left\|\frac{P_+ - P_-}{2}\right\|_{\mathrm{iid}} = 2^{n-1}\rho, \qquad G = \frac{\max_h \mathcal{C}(P_h) - 1}{2^n}.$$

*Proof.* Parameterize binary iid laws on $\{-1, 1\}$ by their sign mean $t \in [-1, 1]$. For any $0 \le j \le n$, the uniform average of products over $j$ distinct coordinates has iid expectation $t^j$, so symmetric statistics correspond bijectively to polynomials $p(t) = \sum_{j=0}^n c_j t^j$ of degree at most $n$. Under $P_h$, every proper subset product has zero mean while the full product has mean $h\rho$, so $\mathbb{E}_{P_h} T = c_0 + h\rho c_n$, and under the signed contrast $(P_+ - P_-)/2$ the expectation is $\rho c_n$. By duality, $\mathcal{C}(P_h) = \sup_{\|p\|_\infty \le 1} (c_0 + h\rho c_n)$ and $\|(P_+ - P_-)/2\|_{\mathrm{iid}} = \sup_{\|p\|_\infty \le 1} \rho |c_n|$, where $\|p\|_\infty = \max_{t \in [-1, 1]} |p(t)|$.

The $n$-th Chebyshev polynomial $T_n(\cos u) = \cos(nu)$ has leading coefficient $2^{n-1}$, satisfies $\|T_n\|_\infty = 1$, and alternates signs at the $n + 1$ extrema $t_j = \cos(j\pi/n)$ ($0 \le j \le n$). Extracting the leading coefficient by Lagrange interpolation at $\{t_j\}$ gives weights whose signs alternate with $(-1)^j$, so the sum of their absolute values equals the leading coefficient of $T_n$, proving $|c_n| \le 2^{n-1}$ for every polynomial with $\|p\|_\infty \le 1$. Together with $|c_0| = |p(0)| \le 1$, this yields $\mathcal{C}(P_h) \le 1 + 2^{n-1}\rho$ and $\|(P_+ - P_-)/2\|_{\mathrm{iid}} \le 2^{n-1}\rho$. Because $n$ is even, $T_n(0) = (-1)^{n/2}$, so choosing $h = (-1)^{n/2}$ makes $T_n$ attain $c_0 + h\rho c_n = (-1)^{n/2}(1 + 2^{n-1}\rho)$ in magnitude, proving equality in all three displays (since $G = \rho/2$). $\square$

Theorem 9 separates three experimental observables that are easily confused (Figure 3B). Pooled over $H$, $\mathcal{C}((P_+ + P_-)/2) = 1$, concealing learning completely. Conditioning on the logged calibration convention $H$ reveals $\max_h \mathcal{C}(P_h) = 1 + 2^{n-1}\rho$ (reaching $5.8$ at $n = 4$, $20.2$ at $n = 6$, and $77.8$ at $n = 8$ for $\rho = 0.6$, and $1 + 2^{n-1}$ at $\rho = 1$). Taking the signed contrast $(P_+ - P_-)/2$ isolates $2^{n-1}\rho$, the exact excess organization distinguishing the two histories.

## 8. Persistence, functional regeneration and active internal repair

Passing a donor-swap test establishes a Type IV history-bounded collective, leaving open whether the system can sustain or repair its capacity to learn as a Type V learner. We now analyze three distinct operational mechanisms of maintenance: threshold persistence, functional regeneration after erasure, and connected internal repair across cuts.

### 8.1 Feedback persistence threshold

In the relay of Section 4.2, links synchronize permanently because decay is absent. To study maintenance separately, consider a deterministic mean-field model of $m \ge 2$ independent links whose synchronization probability is $p \in [0, 1]$. Conditional on no synchronization event, endpoint signs are independent and fair, so the expected product on a link is $p$ and intact collective gain is $v(\top) = p^m / 2$. Suppose synchronized links decay at rate $\delta > 0$, while unsynchronized links are recruited at rate $\alpha p^m$ ($\alpha > 0$) proportional to ensemble collective advantage:

$$\frac{\mathrm{d}p}{\mathrm{d}t} = \alpha(1 - p) p^m - \delta p.$$

This equation describes mean-field ensemble feedback rather than a single finite noisy relay observing its own outcomes.

**Proposition 4 (Threshold for persistence).** *For $m \ge 2$, the zero state $p = 0$ is locally attracting. Two positive equilibria in $(0, 1)$ exist if and only if*

$$0 < \frac{\delta}{\alpha} < \frac{(m - 1)^{m - 1}}{m^m}.$$

*When this inequality holds, the smaller positive equilibrium is unstable and the larger is attracting; at equality, the two merge into a half-stable double root at $p = (m - 1)/m$.*

*Proof.* Linearizing at $p = 0$ gives derivative $-\delta < 0$, so $p = 0$ is locally attracting. For $p > 0$, dividing by $\alpha p$ yields $g(p) = (1 - p)p^{m-1} - \delta/\alpha$, which vanishes at $p = 0$ and $p = 1$, is strictly unimodal on $(0, 1)$, and attains its unique maximum $(m - 1)^{m - 1} / m^m$ at $p = (m - 1)/m$. The sign of $g(p)$ on each subinterval determines stability immediately. $\square$

For $m = 4$ links, the critical threshold is $\delta/\alpha = 27/256 \approx 0.1055$ at $p = 3/4$ (Figure 1B). At $\delta/\alpha = 0.08$, the unstable threshold sits at $p_- \approx 0.5716$ (gain $0.0534$) and the stable attracting equilibrium at $p_+ \approx 0.8843$ (gain $0.3058$); at $\delta/\alpha = 0.13$, every positive state decays to zero. Two systems with identical competence at a single time can therefore exhibit opposite trajectories under perturbation depending on whether repair feedback crosses the persistence threshold.

### 8.2 Functional regeneration versus historical continuity

When parts of a collective are destroyed and replaced, restoring the capacity to learn is not the same as restoring the specific learner that existed before damage. Return to the $n$-sensor role-allocation model of Section 7.1, initialized in the converged permutation law $\chi_n$. Independently of $X$, erase the addresses of $r$ sensors ($1 \le r \le n$). The $n - r$ survivors keep their addresses; the $r$ replacements may coordinate freely with one another, but their sole information about the survivors is a single one-way message taking at most $D$ values. Positions and the erased index set are public, and any local randomness is independent of $X$.

**Theorem 10 (Repair budget and historical-identity ceiling).** *Let $L = \binom{n}{r}$. The maximum probability of restoring full channel coverage is $\min(1, D / L)$, so optimal delayed accuracy on a fresh task is*

$$A_{\mathrm{repair}}^*(D) = \frac{1 + \min(1, D / L)}{2}.$$

*Certain restoration of perfect acquisition requires and suffices to transmit $\lceil \log_2 \binom{n}{r} \rceil$ fixed-length bits. By contrast, even with unlimited communication from the survivors, the probability of recovering the exact previous address assignment on the erased roles is at most $1 / r!$. Both optima are attained simultaneously whenever $D \ge L$.*

*Proof.* Conditional on the erased positions, the set $M$ of $r$ missing addresses is uniformly distributed over all $L = \binom{n}{r}$ subsets of $[n]$ of size $r$. Full coverage is restored if and only if the replacements output a bijection onto $M$. Condition on all independent random coins. Each of the at most $D$ message values maps to a single replacement assignment, covering at most one subset $M$. Thus success probability is at most $D / L$, even if the encoder inspects the full ordered state of the survivors. Assigning distinct messages to $\min(D, L)$ subsets and having the replacements fill the decoded subset bijectively achieves $\min(1, D / L)$, yielding the bit threshold $\lceil \log_2 L \rceil$.

Conversely, conditional on the entire ordered survivor state, all $r!$ assignments of the missing subset $M$ to the $r$ erased physical positions remain equally likely. No function of the survivors carries information about that ordering, so any reconstruction rule guesses the exact prior assignment with probability at most $1 / r!$, attained whenever $M$ is recovered and filled by any fixed bijection. $\square$

If one wishes to evaluate the exchangeable norm $\mathcal{C}$ after repair, independently shuffling the roles restores exchangeability without altering coverage, so by Theorem 7 the identical bit budget $\lceil \log_2 \binom{n}{r} \rceil$ restores maximal signed cost $\kappa_n$; historical ordering is tested on physical indices before any shuffling. Exhaustive enumeration over all 79,438 erasure and surviving-assignment configurations through $n = 8$ confirms every count exactly. Table 6 and Figure 3A display the separation for $n = 10$ sensors.

| Sensors $n$ | Erased $r$ | Missing subsets $\binom{n}{r}$ | Bits for certain repair | Maximum old-order probability |
| :---------: | :--------: | :----------------------------: | :---------------------: | :---------------------------: |
| 10 | 1 | 10 | 4 | 1 |
| 10 | 2 | 45 | 6 | $1/2$ |
| 10 | 5 | 252 | 8 | $1/120$ |
| 10 | 10 | 1 | 0 | $1/3{,}628{,}800$ |

Table: Functional regeneration bit budgets versus historical-identity probability ceilings for $n = 10$ sensors under one-way survivor communication (Theorem 10).

Erasing half of a ten-sensor collective ($r = 5$) requires only $8$ fixed-length bits to restore $100\%$ learning capacity, while even unbounded survivor communication caps exact recovery of the prior assignment at $1/120$. Erasing all ten sensors reduces the repair budget to $0$ bits (the replacements know the full set $[10]$ and need only coordinate internally), while prior identity drops to $1/3{,}628{,}800$. The repair bit budget is therefore nonmonotone in damage. Here recovery of the prior assignment serves only as an operational proxy for historical continuity rather than a metaphysical definition of personal identity.

![Left: functional regeneration versus historical continuity for $n = 10$ roles across erased count $r$ (Theorem 10), contrasting the nonmonotone fixed-length bit budget $\lceil \log_2 \binom{10}{r} \rceil$ (bars, left axis, peaking at $8$ bits at $r = 5$ and falling to $0$ at $r = 10$) with the collapsing prior-identity ceiling $1/r!$ (line, right log axis). Right: subgroup-invisible parity signed cost $\max_h \mathcal{C}(P_h) = 1 + 2^{n-1}\rho$ (Theorem 9) across even $n$, growing exponentially while every proper subgroup and the pooled law stay fixed at $1$.](figures/regeneration_parity.pdf){width=100%}

### 8.3 Active internal repair across every cut

The regeneration rule above requires knowing which addresses survived. Can a collective whose proper subgroups carry zero information about a learned convention still repair damage internally, without any teaching signal, strictly better than any disconnected partition of its parts?

Equip an even-$n$ collective with three independent noisy tracks of the parity convention of Section 4.3, each drawn conditionally independently from $P_h$ with reliability $\rho \in [0, 1]$ (equivalently, start from three perfect parity tracks and flip each site's sign independently with probability $\epsilon \in [0, 1/2]$, giving $\rho = (1 - 2\epsilon)^n$). Before the fresh task arrives, the collective consolidates its three tracks into a single sign $Z_i \in \{-1, 1\}$ per site and erases all other records. A fixed reader then observes $Z = (Z_1, \dots, Z_n)$ and the fresh example $Y = HB$, predicting $B$ via $Y \prod_{i=1}^n Z_i$. Write $R = \mathbb{E}[H \prod_{i=1}^n Z_i]$ for the consolidated reliability, so informative accuracy is $(1 + R)/2$.

**Theorem 11 (Separation across every cut).** *Suppose some nontrivial cut $A \mid A^c$ allows no communication across it during consolidation, while each side may pool all inputs on its side, compute arbitrarily, and use shared randomness independent of the tracks and $H$. Then $|R| \le \rho$. With unrestricted internal communication, the maximum achievable reliability is*

$$R_* = \frac{3\rho - \rho^3}{2},$$

*which strictly exceeds $\rho$ for all $0 < \rho < 1$. The bound $R_*$ is attained without external teaching while preserving independent fair marginals on every proper subgroup conditional on $H$.*

*Proof.* Fix the independent random coins. For track $j \in \{1, 2, 3\}$, let $U_j = \prod_{i \in A} X_i^{(j)}$ and $V_j = \prod_{i \in A^c} X_i^{(j)}$ be the track products on the two sides of the cut. Because both $A$ and $A^c$ are proper nonempty subsets, $U = (U_1, U_2, U_3)$ consists of independent fair signs, and $V_j = U_j H E_j$ where $E_1, E_2, E_3 \in \{-1, 1\}$ are independent signs with $\mathbb{E}[E_j] = \rho$, independent of $(U, H)$. Conditional on $(U, V)$, the microscopic sign configurations inside $A$ and $A^c$ are independent and uniform on their respective parity classes. Therefore, the conditional expectations of the two sides' output products are functions $f(U) \in [-1, 1]$ and $g(V) \in [-1, 1]$ alone.

Expand $f$ and $g$ in the orthonormal Walsh-Fourier basis $\chi_S(u) = \prod_{j \in S} u_j$ ($S \subseteq \{1, 2, 3\}$) on the uniform cube $\{-1, 1\}^3$. Averaging over $U$ eliminates cross-terms $S \ne T$, and averaging over $H$ retains only subsets of odd cardinality ($|S| \in \{1, 3\}$), yielding

$$\bigl|\mathbb{E}[H f(U) g(V)]\bigr| = \left|\sum_{|S|\text{ odd}} \rho^{|S|} \widehat{f}(S) \widehat{g}(S)\right| \le \rho \sum_{|S|\text{ odd}} |\widehat{f}(S)|\, |\widehat{g}(S)| \le \rho \|f\|_2 \|g\|_2 \le \rho$$

by Cauchy-Schwarz and Parseval's identity (since $|f|, |g| \le 1$). Averaging over the independent random coins preserves $|R| \le \rho$, which is attained by simply copying track $1$ without communication.

With unrestricted internal communication, the three full track products $W_j = U_j V_j = H E_j$ ($j = 1, 2, 3$) are conditionally independent noisy observations of $H$ with error probability $p = (1 - \rho)/2$, while all remaining microscopic degrees of freedom are conditionally uniform given $(W_1, W_2, W_3)$. Thus majority vote on $(W_1, W_2, W_3)$ is Bayes optimal, failing with probability $3 p^2 (1 - p) + p^3$ and achieving reliability $1 - 2(3 p^2 (1 - p) + p^3) = (3\rho - \rho^3)/2 = R_*$. To implement majority repair while preserving uniform proper-subgroup marginals, keep track $1$ unchanged unless $W_1$ disagrees with both $W_2$ and $W_3$, in which case flip one fixed site in track $1$. Only the two relative product comparisons $W_1 W_2$ and $W_1 W_3$ are needed, requiring no teaching signal. Conditional on the corrected parity, track $1$ remains uniform on its parity class, so the consolidated output obeys the law of Section 4.3 with parameter $R_*$. $\square$

The cut bound shares the Fourier-analytic structure of non-interactive correlation distillation [@yang2007], applied here to preserve a distributed parity memory across arbitrary partitions. The next corollary shows that the separation is not an artifact of restricting the final reader to the parity product.

**Corollary 4 (Arbitrary final reader).** *Suppose the consolidated conditional output laws $Q_+$ and $Q_-$ (given $H = +1$ and $H = -1$) agree on every proper marginal. Then for any final decoder accessing only $Z$ and $Y = HB$, optimal delayed accuracy is $(1 + |R|)/2$ and $\|(Q_+ - Q_-)/2\|_{\mathrm{iid}} = 2^{n-1}|R|$. In particular, the cut ceiling $|R| \le \rho$ holds against arbitrary final readers.*

*Proof.* Every proper subset product has identical mean under $Q_+$ and $Q_-$, so in the Walsh-Fourier expansion of $(Q_+ - Q_-)/2$ on $\{-1, 1\}^n$ only the full-product term survives: $(Q_+ - Q_-)(z)/2 = 2^{-n} R \prod_{i=1}^n z_i$, even if $Q_+$ and $Q_-$ are individually asymmetric. Theorem 9 gives $\|(Q_+ - Q_-)/2\|_{\mathrm{iid}} = 2^{n-1}|R|$, and distinguishing $Q_+$ from $Q_-$ with equal priors given $Y$ achieves optimal accuracy $(1 + \operatorname{TV}(Q_+, Q_-))/2 = (1 + |R|)/2$. $\square$

Our exact rational checker exhausts all $256^2 =$ 65,536 pairs of deterministic Boolean cut rules $(f, g)$ on the reduced side-product cube at each of five reliability levels (327,680 rule-pair evaluations total), confirming both the sharp cut ceiling and connected majority repair exactly (Table 7 and Figure 4).

| Single-track $\rho$ | Cut rel. | Connected rel. $R_*$ | Cut accuracy | Connected accuracy | Advantage (pp) |
| :-----------------: | :------: | :-------------------: | :----------------: | :---------------------: | :------------: |
| $0$ (0.0) | $0$ | $0$ | 50.0% ($1/2$) | 50.0% ($1/2$) | 0.00 |
| $1/5$ (0.2) | $1/5$ | $37/125$ (0.296) | 60.0% ($3/5$) | 64.8% ($81/125$) | 4.80 |
| $3/5$ (0.6) | $3/5$ | $99/125$ (0.792) | 80.0% ($4/5$) | 89.6% ($112/125$) | 9.60 |
| $9/10$ (0.9) | $9/10$ | $1{,}971/2{,}000$ (0.9855) | 95.0% ($19/20$) | 99.275% ($3{,}971/4{,}000$) | 4.28 |
| $1$ (1.0) | $1$ | $1$ | 100.0% ($1$) | 100.0% ($1$) | 0.00 |

Table: Exact rational comparison between the sharp separated-cut ceiling and connected majority repair in the three-track model (Theorem 11), verified over all 65,536 deterministic rule pairs per reliability level.

At $\rho = 0.6$, every separated cut caps delayed accuracy at $80.0\%$, whereas connected majority repair achieves $89.6\%$, an advantage of $9.60$ percentage points; across $\rho \in [0, 1]$, the connected accuracy advantage $(\rho - \rho^3)/4$ peaks at $\rho = 1/\sqrt{3} \approx 0.5774$ with height $1/(6\sqrt{3}) \approx 9.62$ percentage points. Any consolidation protocol exceeding $(1 + \rho)/2$ under these controls must transmit information across every fixed cut of the collective. Yet the model also reveals a sharp limit on repair: deleting one entire site erases a sign from all three tracks simultaneously, leaving the remaining $n - 1$ sites statistically independent of $H$. No internal computation among those survivors can recover $H$ above chance. Redundancy across tracks repairs track errors, while redundancy across sites is required for site loss.

![Left: delayed accuracy $(1 + R)/2$ in the three-track consolidation model across single-track reliability $\rho$, comparing connected majority repair (solid) against the sharp separated-cut ceiling (dashed) with markers at the five exhaustively verified rational levels (65,536 cut-rule pairs each). Right: connected-over-cut accuracy advantage $(\rho - \rho^3)/4$ peaking at $9.62$ percentage points at $\rho = 1/\sqrt{3}$.](figures/internal_repair_cut.pdf){width=100%}

## 9. A falsifiable experimental protocol

The theorems above translate directly into a falsifiable laboratory protocol for testing Type IV collective boundaries and Type V internal repair in artificial or modular learning systems. No empirical data are reported here; what follows is a prespecified experimental design.

Take three exchangeable software agents with fixed input and output ports. Across independently initialized runs, randomly assign each team to one of three history arms: (1) joint practice, (2) separately replayed practice matched on task difficulty, message volume, and individual feedback, or (3) a broadcast arm that supplies each team with a fresh random convention without mutual adaptation. Take complete state snapshots before training and at prespecified checkpoints, stripping external logs and routing caches unless they are explicitly declared as additional roles.

At every checkpoint, assemble all five partitions of the three roles from fresh donor pools. Draw new input-label rules only after assembly, randomize each assembled team into informative acquisition, shuffled-label control, and a no-update baseline, and evaluate one designated role privately with its incoming channels closed. Include a direct-example test of that role and a companion arm that swaps roles only during expression (after intact acquisition). Counterbalance role assignments and reserve independent donor pools for confirmatory estimation.

For each history arm $s$, checkpoint $t$, and proper split $\pi$, write $d_{s,t}(\pi) = v_{s,t}(\top) - v_{s,t}(\pi)$ for the split penalty. The primary factorial contrast comparing joint interaction against matched replay is

$$\bigl[d_{\mathrm{joint,post}}(\pi) - d_{\mathrm{joint,pre}}(\pi)\bigr] - \bigl[d_{\mathrm{replay,post}}(\pi) - d_{\mathrm{replay,pre}}(\pi)\bigr].$$

Both differences, together with intact acquisition gain $v_{\mathrm{joint,post}}(\top)$ relative to control, must be reported separately. A positive factorial contrast can occur solely because exchanged teams deteriorate while intact teams stagnate; claiming newly acquired collective adaptation additionally requires a positive increase in intact acquisition gain on a frozen score scale. When claiming that every proper split harms learning, report the minimum split penalty across proper splits with simultaneous confidence intervals.

The control arms discriminate competing mechanisms cleanly. If the split penalty vanishes under a private local reader, the task measured joint expression rather than collective acquisition. If the broadcast arm reproduces the joint-practice contrast, an externally supplied convention suffices. If reuniting original partners after a delay restores acquisition, the organization persists passively; testing Type V active repair requires introducing calibrated damage and comparing recovery across three randomized repair arms: intact internal interaction, a blocked cut, and replayed signals from an independent damaged team under identical time and memory budgets. In a three-track parity test, estimating single-track reliability $\rho$ on independent calibration runs fixes the cut ceiling $(1 + \rho)/2$ in advance, though real systems may exhibit correlated damage or hidden shared channels that modify the null ceiling.

In a language-model testbed, this design can be implemented with three independently fine-tuned adapter or role modules sharing a frozen base model across a fixed token interface: one module observes fresh examples, a second transforms the message, and a third updates a bounded private memory before answering fresh queries with incoming channels closed. Because independently trained neural modules can differ by an arbitrary basis rotation in hidden space, any cross-run exchange should pass through a public token interface and include an independently calibrated alignment control before attributing swap losses to collective learning.

## 10. Scope, prior art and constitutive limits

### 10.1 Attribution and candidate contributions

Honest placement against existing work narrows what can be claimed as original. First, multi-level hierarchies of learning and self-modifying context already exist in Bateson's logical categories [@bateson1972], modern meta-learning [@finn2017; @lu2023], and continual plasticity studies [@dohare2024]; we withdraw any naive five-level ladder of minds rather than proposing a new one. Second, partner rearrangement, team turnover, and cross-play are well established in organizational psychology, animal behavior, and multi-agent reinforcement learning [@moreland1996; @lewis2005; @argote2018; @collet2023; @lanctot2017; @hu2020; @nekoei2023], while collision-based decentralized allocation is studied in multi-player bandits [@rosenski2016]. Third, the algebraic tools behind Section 3 (block-marginal recombinators, cross-pairing kernels, partition-lattice interaction measures, meet shifts, and partition-lattice game values) exist in prior literature [@baake2016; @albert2015; @streitberg1990; @liu2023; @puschel2021; @alonsomeijide2024], and the noiseless rank threshold of Theorem 3 is the partition-lattice instance of Dowling and Wilson's geometric-lattice incidence theorem [@dowling1975]. Fourth, our simplex extremum argument builds directly on known results for elementary symmetric polynomials [@kovacec2012; @acevedo2025; @xu2004], our exchangeable norm framework follows Janson [@janson2021], our predictability proof uses Hledík, Sokolowski, and Tkačik's top-set decomposition [@hledik2019], and our cut bound uses the Fourier machinery of non-interactive correlation distillation [@yang2007].

Against that background, four specific contributions stand as candidate advances of this paper: (i) the formal collapse obstructions (Proposition 1) and axis-separation constructions (Proposition 2) grounding the six-axis operational ontology and five-type taxonomy; (ii) the sharp finite-donor error-amplification theorem (Theorem 4) establishing the exact $\operatorname{lcm}(1, \dots, k) \mid b$ divisibility criterion, minimax balanced design, and matching dual witness; (iii) the sharp predictability inequality against the actual product of marginals $1 - 1/r - g \ge \frac{4(\sqrt{2}-1)}{r} e$ and exact binary envelope (Theorem 5); and (iv) the unified operational development connecting signed iid variation, subgroup-invisible parity learning, functional regeneration versus historical continuity, and the three-track internal-repair cut theorem (Theorems 6 through 11). A targeted literature survey cannot certify absolute historical priority across specialized proceedings or alternative tensor-norm notations.

### 10.2 Five constitutive limits

Five structural blind spots bound every conclusion licensed by this framework.

First, a perfectly standardized collective is invisible to history boundaries. As Proposition 2(iv) demonstrates, a team whose components are trained to a deterministic shared protocol can be strictly necessary as a whole for fresh learning while tolerating every partner exchange without loss ($\pi_* = \bot$).

Second, incidental shared labels or exogenous common causes defeat every swap and can reproduce any snapshot statistic. Both the broadcast relay (Section 4.2) and a card dealer assigning distinct addresses (Section 7) realize maximal history boundaries and maximal signed variation $\mathcal{C} = \kappa_n$ with zero learning. Randomized training interventions and pre-synchronization perturbations remain indispensable.

Third, a single partition cannot represent overlapping coalitions without merging them. In the three-role convention of Section 4.1, two dyads $\{A, B\}$ and $\{A, C\}$ sharing teacher $A$ merge into the full boundary $ABC$ whenever their probes are pooled. Empirical analyses should therefore preserve probe-specific profiles alongside the joint boundary.

Fourth, the history boundary depends on the declared physical decomposition into roles. It is invariant under invertible rolewise state relabelings when probes are transported along with them, because such relabelings commute with forming block marginals and products, but transformations that mix variables across roles can alter $\pi_*$ arbitrarily [@abel2025].

Fifth, operational individuation and active repair do not cross the epistemic boundary into endogenous valuation (Stage VI) or phenomenal subjectivity (Stage VII). Even a system passing every Type V test (learning with stationary subgroup marginals, regenerating full capacity after erasure, and repairing noisy tracks strictly above every cut) can operate under built-in rules and externally chosen probes. Explaining how a collective determines for itself what is worth preserving [@amir2026; @baltieri2024] and why any departure from a regulatory setpoint is felt [@solms2019] remains an open theoretical and empirical problem beyond the reach of swap, signed-norm, and cut-repair certificates.

## Code and data availability

The code, verification receipts, figures, and claim ledger are at https://github.com/piatra-institute/papers-the-ontology-of-learners. Every exact enumeration, rational reconstruction, linear program, predictability grid check, signed-mixture witness, erasure configuration audit, cut-rule exhaustion, and figure is recomputed from scratch by `simulation/run_all.py` using Python 3.12, `numpy` 2.0.2, `scipy` 1.14.1, and `matplotlib` 3.9.2, with unit tests in `simulation/tests/test_study.py`. No external datasets are used.

## References
