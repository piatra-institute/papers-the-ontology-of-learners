"""Exhaustive schema-1 claim bindings for The Ontology of Learners."""
from __future__ import annotations

RELAY_COND = "4-link relay model (m=4, 5 roles) with exponential link synchronization rate lambda"
PERS_COND = "mean-field persistence model dp/dt = alpha(1-p)p^m - delta*p at m=4"
FD_COND = "finite-donor reconstruction on V_{k-1} with exact rational arithmetic and HiGHS primal/dual LPs"
PRED_COND = "sharp predictability-vs-split-penalty bound verified over 7,389 flat-subset posterior mixtures"
ROLE_COND = "n-sensor role-allocation model and exchangeable signed iid variation norm"
REGEN_COND = "one-way survivor-to-replacement functional regeneration model (Theorem 10)"
PARITY_COND = "even-n parity convention P_h(x) = 2^-n (1 + h*rho*prod x_i)"
CUT_COND = "three-track parity consolidation exhausted over all 65,536 deterministic Boolean cut-rule pairs"


def build(comp, text, src):
    # ---- Abstract & Section 1 ----
    text("abs-scope", "interpretation",
         "When parts of a system train together and later acquire a fresh task",
         "Abstract summarizing the collapse obstructions, six-axis ontology, history boundaries, finite-donor amplification, predictability, signed variation, regeneration, and cut-repair results.", whole=True)
    text("s1-opening", "interpretation",
         "Two laboratories train identical multi-component teams.",
         "Opening concrete donor-exchange scenario motivating the inquiry.", whole=True)
    text("s1-explanations", "interpretation",
         "One explanation is a learned private convention.",
         "Three rival mechanisms for post-swap acquisition failure.", whole=True)
    src("src-levin2025", "The motivating puzzle comes from Levin's question",
        "levin2025", "author essay overview", "identity",
        "Author essay URL recorded; cited as motivating question on distributed ownership of learned associations.")
    src("src-pigozzi2025-intro", "Pigozzi, Goldstein, and Levin examined a related direction",
        "pigozzi2025", "abstract", "abstract",
        "Crossref DOI verified and abstract inspected; cited for conditioning and causal emergence in gene regulatory network models.")
    text("s1-prospective", "interpretation",
         "That observation invites a prospective question:",
         "Prospective motivating question asking when prior collective learning expands future learning.", whole=False)
    text("s1-ladder", "interpretation",
         "Discussions of learner types often climb a single intuitive ladder",
         "Diagnostic framing of the three questions conflated by one-dimensional learner ladders.", whole=True)
    text("s1-summary", "interpretation",
         "We answer all three questions within one formal framework.",
         "Summary of the four main contributions and scope disclaimer.", whole=True)

    # ---- Section 2 ----
    text("s2-1-formalism", "definition",
         "Consider a candidate learning system with internal state",
         "Operational state, experience, update kernel, response kernel, and bounded fresh-task curve P_t(B).", whole=True)
    src("src-bateson1972", "Bateson's logical categories separate changes in response",
        "bateson1972", "bibliographic record", "identity",
        "Bibliographic record verified; cited for logical categories of learning and communication.")
    src("src-lovden2026", "Recent cross-disciplinary synthesis defines learning broadly",
        "lovden2026", "abstract", "abstract",
        "Crossref DOI verified and abstract inspected; cited for cross-disciplinary behavioral-potential definition of learning.")
    src("src-finn2017", "Machine learning formalizes fast adaptation through bilevel meta-learning",
        "finn2017", "proceedings record", "identity",
        "PMLR record verified; cited for model-agnostic bilevel meta-learning.")
    src("src-lu2023", "Machine learning formalizes fast adaptation through bilevel meta-learning",
        "lu2023", "preprint record", "identity",
        "DataCite arXiv DOI verified; cited for arbitrary-order population-based meta-learning.")
    src("src-dohare2024", "Machine learning formalizes fast adaptation through bilevel meta-learning",
        "dohare2024", "abstract", "abstract",
        "Crossref DOI verified and abstract inspected; cited for loss of plasticity in deep continual learning.")
    src("src-fong2019", "Machine learning formalizes fast adaptation through bilevel meta-learning",
        "fong2019", "proceedings record", "identity",
        "Crossref DOI verified; cited for compositional formalization of supervised learning.")
    text("s2-1-ladder-intro", "interpretation",
         "A tempting taxonomy arranges learners along a five-step hierarchy",
         "Statement of the five-step informal learning progression and its literature links.", whole=True)
    text("s2-1-fails", "interpretation",
         "Nevertheless, assembling these phenomena into a single linear hierarchy",
         "Transition to Proposition 1.", whole=True)
    text("s2-1-prop1", "interpretation",
         "**Proposition 1 (Collapse of the naive learning ladder).**",
         "Formal theorem establishing state-augmentation equivalence and curvature scale-dependence/boundedness.", whole=True)
    text("s2-1-prop1-proof", "interpretation",
         "*Proof.* For part (a), define $\\widetilde{U}$ as the joint product transition",
         "Complete proof of Proposition 1(a)-(b).", whole=True)
    text("s2-1-prop1-interp", "interpretation",
         "Part (a) shows that input-output trajectories alone cannot establish recursion depth.",
         "Operational interpretation of Proposition 1, including the t^2 / t / t^{1/2} scale example.", whole=True)

    text("s2-2-head", "definition", "### 2.2 The six-axis operational space", "Heading naming the six-axis operational space.", whole=True)
    text("s2-2-profile", "definition",
         "Rather than ranking learners on one axis",
         "Definition of the six-axis operational profile L(t) = (I_t, A_t, L_t, M_t, P_t, V_t).", whole=True)
    text("s2-2-tab1-cap", "definition",
         "Table: The six-axis operational ontology of learners.",
         "Caption of Table 1 summarizing the six operational axes.", whole=True)
    text("s2-2-sep-intro", "assumption",
         "We assume neither that every axis reduces to a single scalar",
         "Non-hierarchy stance introducing the four minimal separating constructions.", whole=True)
    text("s2-2-prop2", "interpretation",
         "**Proposition 2 (Mutual separation of operational axes).**",
         "Theorem proving four pairwise separations among the six operational axes.", whole=True)
    text("s2-2-prop2-proof", "interpretation",
         "*Proof.* For (i), let $s_{t+1} = (1 - \\alpha) s_t + \\alpha s_*$",
         "Constructive proof of the four axis separations.", whole=True)

    text("s2-3-intro", "definition",
         "Proposition 1 rules out an observational hierarchy of nested minds",
         "Introduction to the five-type intervention-defined taxonomy and epistemic boundary.", whole=True)
    text("s2-3-t2-r1", "definition", "| Type I |", "Table 2 row defining Type I fixed-rule state learners.", whole=True)
    text("s2-3-t2-r2", "definition", "| Type II |", "Table 2 row defining Type II intervenably distinct meta-learners.", whole=True)
    text("s2-3-t2-r3", "definition", "| Type III |", "Table 2 row defining Type III plasticity-preserving learners.", whole=True)
    text("s2-3-t2-r4", "definition", "| Type IV |", "Table 2 row defining Type IV history-bounded collective learners.", whole=True)
    text("s2-3-t2-r5", "definition", "| Type V |", "Table 2 row defining Type V regenerative and self-repairing collectives.", whole=True)
    text("s2-3-t2-r6", "definition", "| Stage VI |", "Table 2 row marking Stage VI endogenous valuation beyond the frame.", whole=True)
    text("s2-3-t2-r7", "definition", "| Stage VII |", "Table 2 row marking Stage VII subjective experience beyond the frame.", whole=True)
    text("s2-3-t2-cap", "definition",
         "Table: Intervention-defined taxonomy of operational learner types",
         "Caption of Table 2.", whole=True)
    text("s2-3-types13", "definition",
         "Each operational type adds a concrete experimental distinction",
         "Operational characterization of Types I, II, and III.", whole=True)
    text("s2-3-types45", "definition",
         "Types IV and V shift the ontology from a single pre-identified entity",
         "Operational characterization of Types IV and V.", whole=True)

    text("s2-4-phrase", "interpretation",
         'The phrase "learning to be" has been used to discuss',
         "Separation of three hypotheses bundled under 'learning to be'.", whole=True)
    src("src-varela1974", "Autopoiesis characterizes living systems",
        "varela1974", "bibliographic record", "identity",
        "Crossref DOI verified; cited for autopoiesis and organizational closure.")
    src("src-friston2013", "Autopoiesis characterizes living systems",
        "friston2013", "bibliographic record", "identity",
        "Crossref DOI verified; cited for free-energy accounts of statistical boundaries.")
    src("src-krakauer2020", "Information-theoretic individuality tracks temporal persistence",
        "krakauer2020", "bibliographic record", "identity",
        "Crossref DOI verified; cited for information theory of individuality.")
    src("src-hoel2013", "Causal emergence [@hoel2013]",
        "hoel2013", "bibliographic record", "identity",
        "Crossref DOI verified; cited for causal emergence.")
    src("src-rosas2024", "Causal emergence [@hoel2013]",
        "rosas2024", "preprint record", "identity",
        "DataCite arXiv DOI verified; cited for computational closure and hierarchical emergence.")
    src("src-kenton2023", "Causal emergence [@hoel2013]",
        "kenton2023", "bibliographic record", "identity",
        "Crossref DOI verified; cited for causal discovery of agents.")
    src("src-cortespoza2026", "Causal emergence [@hoel2013]",
        "cortespoza2026", "abstract", "abstract",
        "Crossref DOI verified and abstract inspected; cited for aligned error correction and identity persistence.")
    src("src-pigozzi2026corr", "In gene regulatory network models, associative conditioning",
        "pigozzi2026corr", "abstract", "abstract",
        "Crossref DOI verified and correction summary inspected; cited alongside pigozzi2025 for figure title/legend correction.")
    src("src-pigozzi2026rl", "In gene regulatory network models, associative conditioning",
        "pigozzi2026rl", "abstract", "abstract",
        "DataCite arXiv DOI verified and abstract inspected; cited for early causal emergence predicting final RL reward.")
    src("src-baltieri2024", "Baltieri and Suzuki compare mathematical frameworks",
        "baltieri2024", "abstract", "abstract",
        "Author manuscript URL and summary inspected; cited for individuality, normativity, and interactional asymmetry.")
    src("src-abel2025", "Abel and colleagues argue that every attribution of agency",
        "abel2025", "abstract", "abstract",
        "DataCite arXiv DOI verified and abstract inspected; cited for frame-dependence of agency attributions.")
    src("src-amir2026", "Amir, van Vugt, and Fraser model how collective agency",
        "amir2026", "abstract", "abstract",
        "Crossref DOI verified and abstract inspected; cited for preference-based collective agency.")
    src("src-solms2019", "At a deeper phenomenal level, Solms argues",
        "solms2019", "bibliographic record", "identity",
        "Crossref DOI verified; cited for affective free-energy account of consciousness.")
    text("s2-4-two-analyses", "interpretation",
         "Two recent theoretical analyses sharpen the limit of any purely external test.",
         "Synthesis of frame-dependence, preference-based agency, and affective consciousness limits.", whole=True)
    text("s2-4-frame", "assumption",
         "Our framework accepts frame-dependence explicitly.",
         "Explicit epistemic boundary separating Types IV-V from Stages VI-VII.", whole=True)

    # ---- Section 3 ----
    text("s3-1-donors", "definition",
         "Let $N = [n] = \\{1, \\dots, n\\}$ index a fixed set of named roles",
         "Definition of roles, independent donors, and donor-recombination operator.", whole=True)
    text("s3-1-ppi-eq", "definition",
         "$$P_\\pi = \\bigotimes_{B \\in \\pi} P_B",
         "Block-marginal product distribution P_pi.", whole=True)
    text("s3-1-topbot", "definition",
         "The intact assembly corresponds to the single-block partition",
         "Definitions of intact partition top, singleton partition bot, and external-condition stratification.", whole=True)
    src("src-baake2016", "Such block-marginal products appear in population genetics",
        "baake2016", "bibliographic record", "identity",
        "Crossref DOI verified; cited for block-marginal recombination operators.")
    src("src-chalupka2016", "Such block-marginal products appear in population genetics",
        "chalupka2016", "proceedings record", "identity",
        "PMLR record verified; cited for multi-level causal abstraction.")
    src("src-rubenstein2017", "Such block-marginal products appear in population genetics",
        "rubenstein2017", "proceedings record", "identity",
        "UAI proceedings URL verified; cited for causal consistency of structural equation models.")
    src("src-geiger2022", "Such block-marginal products appear in population genetics",
        "geiger2022", "proceedings record", "identity",
        "PMLR record verified; cited for interventional causal abstraction in neural networks.")
    src("src-albert2015", "At two roles, comparing matched and crossed pairings",
        "albert2015", "bibliographic record", "identity",
        "Crossref DOI verified; cited for cross-pairing independence tests.")
    src("src-moreland1996", "More broadly, rearranging trained group members",
        "moreland1996", "bibliographic record", "identity",
        "Crossref DOI verified; cited for transactive memory group rearrangement.")
    src("src-lewis2005", "More broadly, rearranging trained group members",
        "lewis2005", "bibliographic record", "identity",
        "Crossref DOI verified; cited for transactive memory learning transfer.")
    src("src-argote2018", "More broadly, rearranging trained group members",
        "argote2018", "bibliographic record", "identity",
        "Crossref DOI verified; cited for turnover and communication in transactive memory.")
    src("src-collet2023", "More broadly, rearranging trained group members",
        "collet2023", "bibliographic record", "identity",
        "Crossref DOI verified; cited for collective learning mechanisms in animal groups.")
    src("src-lanctot2017", "More broadly, rearranging trained group members",
        "lanctot2017", "preprint record", "identity",
        "DataCite arXiv DOI verified; cited for joint-policy correlation across training runs.")
    src("src-hu2020", "More broadly, rearranging trained group members",
        "hu2020", "proceedings record", "identity",
        "PMLR record verified; cited for arbitrary conventions in zero-shot coordination.")
    src("src-nekoei2023", "More broadly, rearranging trained group members",
        "nekoei2023", "preprint record", "identity",
        "DataCite arXiv DOI verified; cited for few-shot partner adaptation.")
    text("s3-1-precedents", "interpretation",
         "Such block-marginal products appear in population genetics",
         "Attribution of algebraic and empirical partner-swap precedents.", whole=True)
    text("s3-1-probe", "definition",
         "For each probe $a$ in a finite probe family",
         "Definition of fresh-task informative versus matched control branching.", whole=True)
    text("s3-1-probe-eq", "definition",
         "$$f_a(x) = \\mathbb{E}",
         "Definition of conditional acquisition gain f_a(x) and partition score v_a(pi).", whole=True)
    text("s3-1-probe-bounds", "assumption",
         "When scores lie in $[0, 1]$, we have $f_a(x) \\in [-1, 1]$.",
         "Score bounds, control-damage diagnostics, private local reader, and non-clonable randomized estimands.", whole=True)

    text("s3-2-lattice", "definition",
         "Order the finite partition lattice $\\mathcal{P}(N)$ by refinement",
         "Refinement order, meet, join, and max norm on the partition lattice.", whole=True)
    text("s3-2-counterex", "interpretation",
         "Testing only whether $v(\\pi) = v(\\top)$ fails to yield a unique boundary",
         "Three-role any-pair counterexample showing intact-only matching fails uniqueness.", whole=True)
    text("s3-2-cost-eq", "definition",
         "$$C_v(\\pi) = \\max_{\\rho \\in \\mathcal{P}(N)}",
         "Definition of background-uniform split cost C_v(pi).", whole=True)
    text("s3-2-suff", "definition",
         "We call $\\pi$ sufficient for $v$ if $C_v(\\pi) = 0$",
         "Definition of sufficiency and history boundary.", whole=True)
    text("s3-2-thm1", "interpretation",
         "**Theorem 1 (History boundary).**",
         "Statement of Möbius expansion, unique finest sufficient partition pi_*, and subadditivity.", whole=True)
    text("s3-2-thm1-eq1", "definition", "$$v(\\rho) = \\sum_{\\sigma \\le \\rho} a_\\sigma", "Triangular Möbius expansion.", whole=True)
    text("s3-2-thm1-cont", "interpretation", "*A partition $\\pi$ is sufficient", "Continuation of Theorem 1.", whole=True)
    text("s3-2-thm1-eq2", "definition", "$$\\pi_* = \\bigvee_{\\sigma:", "History boundary join formula.", whole=True)
    text("s3-2-thm1-tail", "interpretation", "*(with the empty join equal to $\\bot$).", "Empty join convention, probe coarsening, and subadditivity.", whole=True)
    text("s3-2-thm1-proof", "interpretation", "*Proof.* The triangular recursion", "Proof of Theorem 1.", whole=True)
    text("s3-2-thm1-peq1", "interpretation", "$$v(\\rho \\wedge \\pi) = \\sum", "Meet-shift identity in proof of Theorem 1.", whole=True)
    text("s3-2-thm1-p2", "interpretation", "By uniqueness of the expansion", "Sufficiency equivalence and triangle-inequality step.", whole=True)
    text("s3-2-thm1-peq2", "interpretation", "$$\\|v(\\rho) - v(\\rho \\wedge \\pi \\wedge \\lambda)\\|", "Subadditivity inequality step.", whole=True)
    src("src-puschel2021", "Algebraically, Theorem 1 specializes the diagonalization of meet shifts",
        "puschel2021", "bibliographic record", "identity",
        "Crossref DOI verified; cited for diagonalization of meet shifts on finite lattices.")
    src("src-streitberg1990", "Algebraically, Theorem 1 specializes the diagonalization of meet shifts",
        "streitberg1990", "bibliographic record", "identity",
        "Crossref DOI verified; cited for partition-lattice Lancaster interactions.")
    src("src-liu2023", "Algebraically, Theorem 1 specializes the diagonalization of meet shifts",
        "liu2023", "preprint record", "identity",
        "DataCite arXiv DOI verified; cited for partition-lattice interaction measures.")
    src("src-alonsomeijide2024", "Algebraically, Theorem 1 specializes the diagonalization of meet shifts",
        "alonsomeijide2024", "working paper record", "identity",
        "UB working paper URL recorded; cited for partition-lattice values in global cooperative games.")
    comp("s3-2-pi3-check", "Our exact enumeration over all 32 binary profiles on $\\Pi_3$",
         [("32", "/boundaries/binary_profiles_checked"),
          ("160", "/boundaries/sufficiency_checks"),
          ("800", "/boundaries/subadditivity_checks")],
         "count", "Exhaustive exact rational check on partition lattice Pi_3")
    text("s3-2-pi3-ctx", "interpretation",
         "Our exact enumeration over all 32 binary profiles on $\\Pi_3$",
         "Lattice index Pi_3 context for the exhaustive Theorem 1 check.")
    text("s3-2-cor1", "interpretation", "**Corollary 1 (Complete and incomplete probes).**", "Full indicator probe boundary equivalence.", whole=True)
    text("s3-2-cor1-proof", "interpretation", "*Proof.* Taking $\\rho = \\top$ shows", "Proof of Corollary 1.", whole=True)
    text("s3-2-remarks", "interpretation",
         "Two practical remarks follow immediately.",
         "Estimation-noise stability (2*eta, gap gamma > 4*eta), non-unique near-sufficiency example, and whole-team criterion D(v).", whole=True)
    text("s3-2-dv-eq", "definition", "$$D(v) = v(\\top) - \\max_{\\rho \\ne \\top}", "Whole-team directional advantage D(v).", whole=True)
    text("s3-2-dv-tail", "interpretation", "implies $\\pi_* = \\top$, whereas the converse fails", "Interpretation of D(v) and pre/post comparison.", whole=True)

    text("s3-3-intro", "interpretation", "Linear combinations on the partition lattice raise a natural objection", "Motivation for realizability inside (0, 1).", whole=True)
    text("s3-3-lem1", "interpretation", "**Lemma 1 (Realizability).**", "Realizability of arbitrary profiles in (0, 1).", whole=True)
    text("s3-3-lem1-proof", "interpretation", "*Proof.* Assign every role of a given donor", "Proof of Lemma 1 via random donor tags.", whole=True)
    text("s3-3-lem1-rem", "interpretation", "Lemma 1 is deliberately artificial.", "Defensive methodological role of Lemma 1.", whole=True)

    # ---- Section 4 ----
    text("s4-1-head", "definition", "### 4.1 A three-role convention with zero top interaction", "Heading naming the three-role zero-top-interaction example.", whole=True)
    text("s4-1-setup", "definition",
         "A teacher $A$ and two recipients $B, C$ share a binary convention",
         "Three-role binary convention task setup.", whole=True)
    text("s4-1-exact", "interpretation",
         "An intact sender-recipient pair achieves accuracy $1$",
         "Analytic accuracy of intact, exchanged, and control branches.", whole=True)
    text("s4-1-v-eq", "definition", "$$v(\\pi) = \\frac{1}{4}", "Exact three-role gain formula.", whole=True)
    comp("s4-1-t3-abc", "| $ABC$ |",
         [("1", "/boundaries/three_role/partitions/ABC/informative_accuracy", {"decimals": 0})],
         "probability", "Exact enumeration of three-role binary convention for intact partition ABC", whole=True)
    text("s4-1-t3-r1", "interpretation", "| $ABC$ |", "Table 3 row for intact partition ABC (informative 1, control 1/2, gain 1/2).", whole=True)
    text("s4-1-t3-r2", "interpretation", "| $AB \\mid C$ |", "Table 3 row for AB|C (informative 3/4, control 1/2, gain 1/4).", whole=True)
    text("s4-1-t3-r3", "interpretation", "| $AC \\mid B$ |", "Table 3 row for AC|B (informative 3/4, control 1/2, gain 1/4).", whole=True)
    text("s4-1-t3-r4", "interpretation", "| $A \\mid BC$ |", "Table 3 row for A|BC (informative 1/2, control 1/2, gain 0).", whole=True)
    text("s4-1-t3-r5", "interpretation", "| $A \\mid B \\mid C$ |", "Table 3 row for A|B|C (informative 1/2, control 1/2, gain 0).", whole=True)
    text("s4-1-t3-cap", "definition", "Table: Exact accuracies and acquisition gains for the three-role", "Caption of Table 3.", whole=True)
    text("s4-1-interp", "interpretation",
         "Here $a_{AB|C} = a_{AC|B} = 1/4$ and $a_\\top = 0$",
         "Boundary pi_*=ABC despite a_top=0, probe dependence, and non-identifiability of joint law.", whole=True)

    text("s4-2-setup", "definition", "Consider $m + 1$ roles arranged along a path", "Definition of the (m+1)-role relay model.", whole=True)
    text("s4-2-task", "definition", "To acquire the fresh binary task above", "Relay task acquisition and direct-example baseline gain 1/2.", whole=True)
    text("s4-2-thm2", "interpretation", "**Theorem 2 (Collective growth with stationary local marginals).**", "Statement of Theorem 2.", whole=True)
    text("s4-2-thm2-eq", "definition", "$$v_t(\\pi) = \\frac{1}{2}", "Exact relay gain formula.", whole=True)
    text("s4-2-thm2-tail", "interpretation", "*Consequently $\\pi_*(0) = \\bot$", "Boundary jump and acceleration interval of Theorem 2.", whole=True)
    text("s4-2-thm2-proof", "interpretation", "*Proof.* At every time, each individual sign", "Proof of Theorem 2.", whole=True)
    text("s4-2-thm2-d2", "interpretation", "$$\\frac{\\mathrm{d}^2}{\\mathrm{d}t^2} v_t(\\top)", "Second derivative of intact relay gain.", whole=True)
    text("s4-2-thm2-d2tail", "interpretation", "which is strictly positive for $u > 1/m$", "Sign of second derivative proving inflection at log(m)/lambda.", whole=True)
    comp("s4-2-inflection", "For $m = 4$ links ($5$ roles), the intact gain accelerates",
         [("4", "/boundaries/relay/links"),
          ("5", "/boundaries/relay/roles"),
          ("1.3863", "/boundaries/relay/inflection_lambda_t", {"decimals": 4}),
          ("0.1582", "/boundaries/relay/gain_at_inflection", {"decimals": 4})],
         "dimensionless time and accuracy gain", RELAY_COND)
    text("s4-2-interp", "interpretation",
         "Theorem 2 separates collective emergence from both individual improvement",
         "Relay interpretation, exact inflection 81/512, and detection-scale discussion.", whole=True)
    text("s4-2-teps-eq", "definition", "$$t_\\epsilon = -\\lambda^{-1}\\log", "Detection delay formula t_epsilon.", whole=True)
    comp("s4-2-delays", "At $\\epsilon = 0.05$, the scaled detection delay",
         [("0.3801", "/boundaries/relay/detection_delays/0.05/2", {"decimals": 4}),
          ("0.8263", "/boundaries/relay/detection_delays/0.05/4", {"decimals": 4}),
          ("1.3859", "/boundaries/relay/detection_delays/0.05/8", {"decimals": 4}),
          ("2.0096", "/boundaries/relay/detection_delays/0.05/16", {"decimals": 4})],
         "scaled time lambda*t", "Relay detection delay at split penalty epsilon=0.05 for m=2,4,8,16")
    text("s4-2-delays-ctx", "interpretation",
         "At $\\epsilon = 0.05$, the scaled detection delay",
         "Parameter labels epsilon=0.05 and link counts m=2,4,8,16 for detection delay scaling.", whole=True)
    text("s4-2-fig1-cap", "interpretation",
         "![Left: analytic relay gain for $m = 4$ links",
         "Caption of Figure 1 describing 4-link relay acceleration and m=4 persistence bifurcation.", whole=True)
    text("s4-2-confound", "interpretation",
         "The relay also exposes an exact common-cause confound.",
         "Broadcast common-cause counterexample matching every fixed-checkpoint joint distribution.", whole=True)

    text("s4-3-intro", "interpretation", "In the relay, single-role marginals stay stationary", "Transition to subgroup-invisible learning.", whole=True)
    text("s4-3-def", "definition", "Let $n \\ge 2$ be even, and let a fair sign $H", "Definition of even-n parity convention.", whole=True)
    text("s4-3-ph-eq", "definition", "$$P_h(x) = 2^{-n}", "Conditional parity law P_h(x).", whole=True)
    text("s4-3-cal", "definition", "This state arises from a single noisy calibration step.", "Single noisy verdict calibration mechanism producing P_h.", whole=True)
    comp("s4-3-verif", "Our exact rational script verifies all one-site deletions",
         [("32", "/collective_repair/parity/conditional_laws_checked")],
         "count of conditional laws", PARITY_COND)
    text("s4-3-marg", "interpretation",
         "Summing out any single coordinate $x_j$ kills the product term",
         "Proper-subgroup uniformity and exact rational check parameters (n=2,4,6,8; four rho levels).", whole=True)
    text("s4-3-task", "interpretation",
         "Now present a fresh fair target $B \\in \\{-1, 1\\}$.",
         "Fresh-task acquisition gain G=rho/2 vs. chance accuracy 1/2 on all proper subsets and multi-donor assemblies.", whole=True)

    # ---- Section 5 ----
    text("s5-1-intro", "definition", "Estimating $v(\\pi)$ across all partitions requires", "Finite-donor experimental constraint |pi| <= k.", whole=True)
    text("s5-1-rank", "definition", "For a partition $\\sigma \\in \\mathcal{P}(N)$, define its rank", "Definitions of partition rank rk(sigma) and rank-bounded subspace V_d.", whole=True)
    text("s5-1-thm3", "interpretation", "**Theorem 3 (Rank threshold and sampling formula).**", "Noiseless recovery on V_{k-1} and failure on V_k.", whole=True)
    text("s5-1-thm3-eq", "interpretation", "$$v(\\rho) = \\sum_{q=1}^k \\frac{(-1)^{k-q}", "Random q-coloring interpolation formula.", whole=True)
    text("s5-1-thm3-p1", "interpretation", "*Proof.* For a basis indicator $\\zeta_\\sigma(\\pi)", "Proof of Theorem 3 injectivity and coloring weights.", whole=True)
    text("s5-1-thm3-peq", "interpretation", "$$L_q(0) = \\prod_{\\substack{1 \\le j \\le k", "Lagrange weights at zero.", whole=True)
    text("s5-1-thm3-p2", "interpretation", "For failure on $\\mathcal{V}_k$, select $k + 1$ roles", "Counterexample showing non-identifiability of pi_* on V_k.", whole=True)
    src("src-dowling1975", "The injectivity portion of Theorem 3 is the partition-lattice instance",
        "dowling1975", "bibliographic record", "identity",
        "Crossref DOI verified; cited for geometric-lattice incidence rank theorem underlying Theorem 3 injectivity.")
    text("s5-1-dw-ctx", "interpretation",
         "The injectivity portion of Theorem 3 is the partition-lattice instance",
         "Attribution of noiseless incidence rank to Dowling and Wilson and experimental coloring advantage.", whole=True)

    text("s5-2-def", "definition", "Suppose every accessible observation $v(\\pi)$", "Deterministic error model and target block count b > k.", whole=True)
    text("s5-2-k-eq", "definition", "$$K(\\rho, k) = \\max\\Bigl\\{", "Definition of worst-case amplification factor K(rho, k).", whole=True)
    text("s5-2-duality", "interpretation", "By finite linear programming duality", "Minimax l1 duality and realizability via Lemma 1.", whole=True)
    text("s5-2-lag-intro", "definition", "For $1 \\le q \\le k$, define the reciprocal-node Lagrange basis", "Notation for L_q(t) and A_k(t).", whole=True)
    text("s5-2-lag-eq", "definition", "$$L_q(t) = \\prod_{\\substack{1 \\le j \\le k", "Reciprocal-node Lagrange basis and Lebesgue function.", whole=True)
    text("s5-2-mk", "definition", "Let $M_k = \\operatorname{lcm}(1, \\dots, k)$", "Definitions of M_k and padded multiple B.", whole=True)
    text("s5-2-lem2", "interpretation", "**Lemma 2 (Elementary symmetric extremum on a capped support).**", "Simplex extremum principle and strict-alternation uniqueness.", whole=True)
    src("src-kovacec2012", "*Proof.* This specializes the simplex extremum principle",
        "kovacec2012", "bibliographic record", "identity",
        "Crossref DOI verified; cited for extrema of linear combinations of elementary symmetric polynomials.")
    src("src-acevedo2025", "*Proof.* This specializes the simplex extremum principle",
        "acevedo2025", "bibliographic record", "identity",
        "Crossref DOI verified; cited for Vandermonde and symmetric-polynomial simplex geometry.")
    text("s5-2-lem2-proof", "interpretation", "*Proof.* This specializes the simplex extremum principle", "Complete proof of Lemma 2.", whole=True)
    text("s5-2-thm4", "interpretation", "**Theorem 4 (Sharp finite-donor amplification and divisibility).**", "Statement of Theorem 4.", whole=True)
    text("s5-2-thm4-eq", "interpretation", "$$A_k(1/b) \\le K(\\rho, k)", "Sharp amplification sandwich.", whole=True)
    text("s5-2-thm4-tail", "interpretation", "*Equality $K(\\rho, k) = A_k(1/b)$ holds", "Divisibility criterion, minimax balanced design, and O_k(b^-2) convergence.", whole=True)
    text("s5-2-thm4-p1", "interpretation", "*Proof.* *Lower bound.* Pick one representative role", "Dual witness proof of Theorem 4 lower bound.", whole=True)
    text("s5-2-thm4-p2", "interpretation", "*Upper bound.* Place the $b$ target blocks uniformly", "Balanced sampling-without-replacement proof of Theorem 4 upper bound.", whole=True)
    text("s5-2-thm4-p3", "interpretation", "*Necessity of divisibility.* Suppose $K(\\rho, k) = A_k(1/b)$", "Strictness proof that equality requires M_k | b.", whole=True)
    src("src-xu2004", "The asymptotic iid factor $A_k(0)",
        "xu2004", "bibliographic record", "identity",
        "Crossref DOI verified; cited for minimal-deviation multivariate polynomials on the simplex.")
    src("src-janson2021-s5", "The asymptotic iid factor $A_k(0)",
        "janson2021", "bibliographic record", "identity",
        "Crossref DOI verified; cited for finite exchangeability constants and signed-mixture framework.")
    text("s5-2-ak0-link", "interpretation", "The asymptotic iid factor $A_k(0)", "Connection of A_k(0) to Xu (2004), Janson (2021), and kappa_n.", whole=True)
    text("s5-2-cor2", "interpretation", "**Corollary 2 (Two donors).**", "Exact formula K(rho, 2) = 3 - 4/b (even) or 3 - 4/(b+1) (odd).", whole=True)
    text("s5-2-cor2-proof", "interpretation", "*Proof.* For even $b$, $M_2 = 2 \\mid b$", "Proof of Corollary 2.", whole=True)
    text("s5-2-cor3", "interpretation", "**Corollary 3 (Reduction to target blocks).**", "Reduction of K(rho, k) to b roles; internal block splitting gives no gain.", whole=True)
    text("s5-2-cor3-proof", "interpretation", "*Proof.* Restricting any profile $v \\in \\mathcal{V}_{k-1}$", "Proof of Corollary 3.", whole=True)

    comp("s5-3-rat-counts", "Our exact rational verifier checks all 12,943 basis-target reconstruction pairs",
         [("12,943", "/finite_donor/basis_target_checks"),
          ("1,254", "/finite_donor/balanced_basis_target_checks")],
         "count of exact basis-target checks", FD_COND)
    text("s5-3-demo-setup", "interpretation",
         "Our exact rational verifier checks all 12,943 basis-target reconstruction pairs",
         "Domain range 2<=n<=6, 2<=k<=min(n,4) and b=6, k=3 balanced split notation.", whole=True)
    text("s5-3-demo-eq", "interpretation", "$$v(\\rho) = \\frac{1}{6} V_1", "Minimax optimal weights (1/6, -5/3, 5/2) for b=6, k=3.", whole=True)
    comp("s5-3-demo-err", "with error factor $13/3 \\approx 4.3333$",
         [("4.3333", "/finite_donor/balanced_table/b6_k3/optimal_factor", {"decimals": 4}),
          ("9", "/finite_donor/balanced_table/b6_k3/iid_factor", {"decimals": 0}),
          ("0.01", "/finite_donor/demo_b6_k3_eps001/input_error", {"decimals": 2}),
          ("0.0433", "/finite_donor/demo_b6_k3_eps001/worst_case_error", {"decimals": 4})],
         "error factor and absolute error", "Worked balanced design b=6, k=3 at entrywise error 0.01", whole=True)
    text("s5-3-demo-ctx", "interpretation",
         "with error factor $13/3 \\approx 4.3333$",
         "Exact rational fractions 13/3 and 13/300 in worked b=6, k=3 example.", whole=True)
    # Table 4 rows
    text("s5-3-t4-hdr", "definition", "| Target blocks $b$ |", "Header row of Table 4 defining A_k(1/b) and A_k(0) columns.", whole=True)
    for bk, row_anchor, b_s, k_s, opt_d, iid_d in [
        ("b6_k2", "| 6 | 2 |", "6", "2", "2.333", "3.000"),
        ("b6_k3", "| 6 | 3 | $13/3$", "6", "3", "4.333", "9.000"),
        ("b12_k3", "| 12 | 3 |", "12", "3", "6.500", "9.000"),
        ("b12_k4", "| 12 | 4 |", "12", "4", "14.889", "28.333"),
        ("b60_k5", "| 60 | 5 |", "60", "5", "75.899", "91.667"),
        ("b60_k6", "| 60 | 6 |", "60", "6", "228.192", "301.933"),
    ]:
        comp(f"s5-3-t4-{bk}", row_anchor,
             [(b_s, f"/finite_donor/balanced_table/{bk}/b"),
              (k_s, f"/finite_donor/balanced_table/{bk}/k"),
              (opt_d, f"/finite_donor/balanced_table/{bk}/optimal_factor", {"decimals": 3}),
              (iid_d, f"/finite_donor/balanced_table/{bk}/iid_factor", {"decimals": 3})],
             "dimensionless amplification factor", f"Minimax balanced design vs iid factor for {bk}", whole=True)
        text(f"s5-3-t4-{bk}-frac", "interpretation", row_anchor,
             f"Exact rational fraction display in Table 4 for {bk}.", whole=True)
    text("s5-3-t4-cap", "definition", "Table: Exact rational error amplification factors", "Caption of Table 4.", whole=True)
    comp("s5-3-lp-intro", "When $M_k$ does not divide $b$, $K(\\rho, k)$ can be computed",
         [("7", "/finite_donor/lp_cases/b7_k4/b"),
          ("4", "/finite_donor/lp_cases/b7_k4/k"),
          ("715", "/finite_donor/lp_cases/b7_k4/rows"),
          ("512", "/finite_donor/lp_cases/b7_k4/cols"),
          ("1.21 \\times 10^{-9}", "/finite_donor/lp_cases/b7_k4/duality_gap", {"significant_digits": 3})],
         "LP dimensions and duality gap", "Full-matrix primal/dual LP up to b=7, k=4", whole=True)
    # Table 5 rows
    text("s5-3-t5-hdr", "definition", "| $b$ | $k$ | Rows |", "Header row of Table 5 defining A_k(1/b), K(rho, k), and A_k(1/B) columns.", whole=True)
    for bk, anchor, b_s, k_s, r_s, c_s, lo_s, opt_s, hi_s in [
        ("b3_k2", "| 3 | 2 |", "3", "2", "4", "4", "1.66667", "2.00000", "2.00000"),
        ("b4_k3", "| 4 | 3 |", "4", "3", "14", "14", "2.50000", "3.33333", "4.33333"),
        ("b5_k3", "| 5 | 3 |", "5", "3", "41", "36", "3.56000", "4.33333", "4.33333"),
        ("b6_k3", "| 6 | 3 | 122 |", "6", "3", "122", "81", "4.33333", "4.33333", "4.33333"),
        ("b7_k3", "| 7 | 3 |", "7", "3", "365", "162", "4.91837", "5.31667", "6.50000"),
        ("b7_k4", "| 7 | 4 |", "7", "4", "715", "512", "8.14286", "10.08333", "14.88889"),
    ]:
        comp(f"s5-3-t5-{bk}", anchor,
             [(b_s, f"/finite_donor/lp_cases/{bk}/b"),
              (k_s, f"/finite_donor/lp_cases/{bk}/k"),
              (r_s, f"/finite_donor/lp_cases/{bk}/rows"),
              (c_s, f"/finite_donor/lp_cases/{bk}/cols"),
              (lo_s, f"/finite_donor/lp_cases/{bk}/lower", {"decimals": 5}),
              (opt_s, f"/finite_donor/lp_cases/{bk}/optimal", {"decimals": 5}),
              (hi_s, f"/finite_donor/lp_cases/{bk}/upper", {"decimals": 5})],
             "dimensionless amplification factor", f"Full-matrix HiGHS LP check for {bk}", whole=True)
    text("s5-3-t5-cap", "definition", "Table: Independent full-matrix primal and dual linear program optima", "Caption of Table 5.", whole=True)
    comp("s5-3-b5-b4", "Notice that at $b = 5, k = 3$ the padded design happens",
         [("4.33333", "/finite_donor/lp_cases/b5_k3/optimal", {"decimals": 5}),
          ("3.33333", "/finite_donor/lp_cases/b4_k3/optimal", {"decimals": 5})],
         "dimensionless amplification factor", "Comparison of padded upper bound vs exact LP optimum at (5,3) and (4,3)")
    text("s5-3-missp", "interpretation",
         "Notice that at $b = 5, k = 3$ the padded design happens",
         "Non-divisible LP discussion and misspecification decomposition v = v_low + r.", whole=True)
    text("s5-3-err-eq", "interpretation", "$$|\\hat{v}(\\rho) - v(\\rho)|", "Triangle-inequality misspecification and entrywise error bound.", whole=True)
    src("src-hoeffding1963", "With $s$ independent trials, Hoeffding's inequality",
        "hoeffding1963", "bibliographic record", "identity",
        "Crossref DOI verified; cited for bounded-variable sampling error concentration.")
    text("s5-3-hoeff", "interpretation", "By Theorem 3, no amount of replication", "Validation requirement, signed Monte Carlo sampling, and Hoeffding confidence bound.", whole=True)
    text("s5-3-fig2-cap", "interpretation", "![Left: finite-donor error amplification", "Caption of Figure 2.", whole=True)

    # ---- Section 6 ----
    text("s6-intro", "interpretation", "The donor-exchange problem has a direct inverse:", "Framing the inverse predictability question.", whole=True)
    text("s6-setup", "definition", "Isolate one component $X$ taking values", "Notation for r-state component X, remaining roles Y, split penalty g, and Bayes error e.", whole=True)
    text("s6-thm5", "interpretation", "**Theorem 5 (Sharp uniform predictability bound).**", "Statement of Theorem 5.", whole=True)
    text("s6-thm5-eq1", "interpretation", "$$1 - \\frac{1}{r} - g \\ge", "Universal predictability inequality.", whole=True)
    comp("s6-thm5-const", "*The universal constant $4(\\sqrt{2} - 1) \\approx 1.6569$",
         [("1.6569", "/predictability/universal_constant", {"decimals": 4})],
         "dimensionless constant", PRED_COND, whole=True)
    text("s6-thm5-const-ctx", "interpretation", "*The universal constant $4(\\sqrt{2} - 1) \\approx 1.6569$",
         "Sharpness over r >= 2 and binary envelope statement.", whole=True)
    text("s6-thm5-eq2", "interpretation", "$$\\begin{cases} e - e^2 / 2", "Exact piecewise lower envelope at r = 2.", whole=True)
    text("s6-thm5-p1", "interpretation", "*Proof.* Write $p_i = \\mathbb{P}(X = i)$", "Overlap reduction O = 1 - TV(P, Q).", whole=True)
    src("src-hledik2019", "This top-set decomposition [@hledik2019]",
        "hledik2019", "bibliographic record", "identity",
        "Crossref DOI verified; cited for the top-set posterior decomposition.")
    text("s6-thm5-p2", "interpretation", "For each realization of $Y$, sort the posterior entries", "Top-set posterior decomposition preserving p and e.", whole=True)
    text("s6-thm5-peq1", "interpretation", "$$O = \\mathbb{E}\\left[\\frac{1}{s}", "Flat-subset formulas for O, e, and p_i.", whole=True)
    text("s6-thm5-p3", "interpretation", "First suppose $r \\ge 3$ and put $u = 1/r$", "Proof of universal bound for r >= 3.", whole=True)
    text("s6-thm5-peq2", "interpretation", "$$O - u \\ge \\mathbb{E}", "Lower bound step for r >= 3.", whole=True)
    text("s6-thm5-p4", "interpretation", "because the right-hand side equals $O - 2u", "AM-GM and case analysis closing r >= 3.", whole=True)
    text("s6-thm5-p5", "interpretation", "For $r = 2$, let $p \\le 1/2$ be the smaller marginal.", "Exact binary parameterization.", whole=True)
    text("s6-thm5-peq3", "interpretation", "$$O - \\frac{1}{2} = 2", "Exact binary overlap quadratic.", whole=True)
    comp("s6-thm5-sharp", "For $1/3 \\le e \\le 1/2$, the ratio",
         [("0.3536", "/predictability/binary_sharp_e", {"decimals": 4}),
          ("0.3232", "/predictability/binary_sharp_p", {"decimals": 4})],
         "probability", "Exact binary sharpness point e_* = 1/(2 sqrt(2)), p_* = (1-e_*)/2")
    text("s6-thm5-p6", "interpretation", "Minimizing this quadratic over $p \\in [e, 1/2]$", "Binary piecewise minimization and sharpness proof.", whole=True)
    src("src-rassouli2020", "Choosing the reference product $Q = P_X \\otimes P_Y$",
        "rassouli2020", "bibliographic record", "identity",
        "Crossref DOI verified; cited for total variation utility-privacy tradeoffs against actual marginals.")
    src("src-rioul2023", "Against the uniform law, the top-set decomposition yields",
        "rioul2023", "bibliographic record", "identity",
        "Crossref DOI verified; cited for uniform-reference reverse inequality.")
    text("s6-ref-law", "interpretation", "Choosing the reference product $Q = P_X \\otimes P_Y$", "Contrast between actual-marginal constant 4(sqrt(2)-1) and uniform-reference constant 2.", whole=True)
    comp("s6-verif", "In exact rational verification across 7,389 flat-subset posterior mixtures",
         [("7,389", "/predictability/total_mixtures_checked"),
          ("1,326", "/predictability/mixtures_by_r/2"),
          ("3,003", "/predictability/mixtures_by_r/3"),
          ("3,060", "/predictability/mixtures_by_r/4"),
          ("0.82857", "/predictability/grid_min_ratio_r2", {"decimals": 5}),
          ("0.82843", "/predictability/binary_slope", {"decimals": 5})],
         "count and slope ratio", PRED_COND)
    comp("s6-demo", "Concretely, if $r = 2$ and an observed swap yields $g = 0.49$",
         [("2", "/predictability/demo_r2_g049/r"),
          ("0.49", "/predictability/demo_r2_g049/g", {"decimals": 2}),
          ("0.0121", "/predictability/demo_r2_g049/e_upper_uniform_bound", {"decimals": 4}),
          ("0.0101", "/predictability/demo_r2_g049/e_upper_exact_binary", {"decimals": 4})],
         "Bayes error probability", "Worked binary split-penalty inversion at r=2, g=0.49")
    text("s6-verif-ctx", "interpretation", "In exact rational verification across 7,389 flat-subset posterior mixtures",
         "Exact grid verification parameters and interpretability caveats.", whole=True)

    # ---- Section 7 ----
    text("s7-intro", "interpretation", "The history boundary $\\pi_*$ records which parts must stay paired", "Transition to exchangeable signed iid variation.", whole=True)
    src("src-janson2021-s7", "Following Janson's framework for tensor norms",
        "janson2021", "bibliographic record", "identity",
        "Crossref DOI verified; cited for the exchangeable signed iid variation norm framework.")
    text("s7-def", "definition", "Let $X = (X_1, \\dots, X_n)$ have an exchangeable law", "Definition of exchangeable law and signed iid variation.", whole=True)
    text("s7-norm-eq", "definition", "$$\\|\\nu\\|_{\\mathrm{iid}} = \\min", "Signed iid variation norm ||nu||_iid and C(P).", whole=True)
    text("s7-ball", "interpretation", "where $\\lambda$ ranges over finite signed Borel measures", "Spanning property, unit ball characterization, and negative mass lower bound (C(P)-1)/2.", whole=True)
    text("s7-thm6", "interpretation", "**Theorem 6 (Operational meaning of signed iid variation).**", "Game-theoretic operational ratio for (C(P)-1)/2.", whole=True)
    text("s7-thm6-eq", "interpretation", "$$\\frac{\\mathcal{C}(P) - 1}{2} = \\sup", "Operational ratio identity.", whole=True)
    text("s7-thm6-tail", "interpretation", "*The supremum is unchanged if $f$ is restricted", "Memory-experiment restriction of Theorem 6.", whole=True)
    text("s7-thm6-proof", "interpretation", "*Proof.* Any minimizing signed measure", "Proof of Theorem 6 via Hahn-Banach separation.", whole=True)
    text("s7-prop3", "interpretation", "**Proposition 3 (Impossibility under conditionally independent public-seed channels).**", "Non-increase of C(P) under public-seed iid channels.", whole=True)
    text("s7-prop3-proof", "interpretation", "*Proof.* Pushing each product factor", "Proof of Proposition 3.", whole=True)
    text("s7-prop3-rem", "interpretation", "Proposition 3 clarifies what signed variation can and cannot certify.", "Snapshot non-identifiability via external card dealer.", whole=True)

    text("s7-1-setup", "definition", "Consider $n \\ge 2$ identical sensors and $n$ input channels.", "Role-allocation sensor-channel acquisition task.", whole=True)
    text("s7-1-cov", "definition", "Let $g(P) = \\mathbb{P}_P", "Coverage probability g(P) and delayed parity prediction.", whole=True)
    text("s7-1-acc-eq", "definition", "$$A(P) = \\frac{1 + g(P)}{2}", "Optimal accuracy A(P) and gain G(P).", whole=True)
    text("s7-1-sub", "interpretation", "while any assessment restricted to a proper subset", "Proper-subset baseline accuracy 1/2.", whole=True)
    text("s7-1-thm7", "interpretation", "**Theorem 7 (Perfect acquisition and maximal signed cost).**", "Equivalence of perfect acquisition, chi_n, and maximal cost kappa_n.", whole=True)
    text("s7-1-kappa-eq", "definition", "$$\\kappa_n = \\frac{1}{n!} \\sum_{q=1}^n", "Closed formula for diagonal signed norm kappa_n.", whole=True)
    text("s7-1-thm7-mid", "interpretation", "*Then $A(P) = 1 \\iff", "Equivalence statement in Theorem 7.", whole=True)
    text("s7-1-thm7-eq2", "interpretation", "$$\\max\\bigl(1, \\kappa_n(2g - 1)\\bigr)", "Two-sided bounds relating C(P) to coverage g.", whole=True)
    text("s7-1-thm7-p1", "interpretation", "*Proof.* For each nonempty subset $A \\subseteq [n]$", "Inclusion-exclusion signed decomposition of chi_n.", whole=True)
    text("s7-1-thm7-peq1", "interpretation", "$$\\chi_n = \\frac{1}{n!} \\sum_{\\varnothing \\ne A", "Explicit signed iid decomposition of chi_n.", whole=True)
    text("s7-1-thm7-p2", "interpretation", "Indeed, any ordered tuple $x \\in [n]^n$", "Verification of inclusion-exclusion weights and upper bound.", whole=True)
    text("s7-1-thm7-p3", "interpretation", "For the matching lower bound, consider polynomials", "Triangular dual witness using Lemma 2.", whole=True)
    text("s7-1-thm7-peq2", "interpretation", "$$\\mathbb{E}_{\\chi_n} T = \\frac{1}{n!}", "Pairing dual witness with chi_n yielding kappa_n.", whole=True)
    text("s7-1-thm7-p4", "interpretation", "By duality (as in Theorem 6)", "Completion of equality C(chi_n) = kappa_n.", whole=True)
    text("s7-1-thm7-p5", "interpretation", "Every exchangeable law $P$ on $[n]^n$", "Orbit cancellation bound 4(1-g)/n! and reverse triangle inequality.", whole=True)
    comp("s7-1-kappas", "Our exact rational verifier confirms the triangular dual witness",
         [("3", "/collective_repair/kappa_table/2/kappa", {"decimals": 0}),
          ("9", "/collective_repair/kappa_table/3/kappa", {"decimals": 0}),
          ("28.33", "/collective_repair/kappa_table/4/kappa", {"decimals": 2}),
          ("91.67", "/collective_repair/kappa_table/5/kappa", {"decimals": 2}),
          ("301.93", "/collective_repair/kappa_table/6/kappa", {"decimals": 2}),
          ("1,007.22", "/collective_repair/kappa_table/7/kappa", {"decimals": 2}),
          ("3,391.91", "/collective_repair/kappa_table/8/kappa", {"decimals": 2}),
          ("39,260.75", "/collective_repair/kappa_table/10/kappa", {"decimals": 2})],
         "signed variation norm", ROLE_COND)
    comp("s7-1-n4", "For $n = 4$ sensors, the greatest iid coverage is",
         [("54.6875%", "/collective_repair/role_allocation/n4_example/initial_accuracy", {"scale": 100, "decimals": 4}),
          ("100%", "/collective_repair/role_allocation/n4_example/final_accuracy", {"scale": 100, "decimals": 0})],
         "percent accuracy", "Worked n=4 role-allocation initial vs converged accuracy")
    text("s7-1-kappas-ctx", "interpretation", "Our exact rational verifier confirms the triangular dual witness",
         "Exact rational fractions for kappa_n and n=4 worked values (beta=3/32, 35/64, 85/3).", whole=True)

    text("s7-2-setup", "definition", "Initialize $n$ sensors at independent uniform addresses", "Collision-redraw broadcast feedback protocol.", whole=True)
    text("s7-2-pt-eq", "definition", "$$P_t = (1 - a_t) U + a_t \\chi_n", "Exact finite-time law P_t and accuracy A_t.", whole=True)
    text("s7-2-dual", "interpretation", "Because the dual statistic $T$ from Theorem 7", "Derivation of exact linear identity between C(P_t) and A_t.", whole=True)
    text("s7-2-lin-eq", "interpretation", "$$\\frac{\\mathcal{C}(P_t) - 1}{\\kappa_n - 1}", "Linear coupling of normalized signed cost and normalized acquisition gain.", whole=True)
    text("s7-2-match", "interpretation", "A matched broadcast schedule drawn independently", "Necessity of state-dependent retention vs. Proposition 3.", whole=True)
    text("s7-2-thm8", "interpretation", "**Theorem 8 (Every proper split is detectable).**", "Exact split detectability formula D_t.", whole=True)
    text("s7-2-dt-eq", "interpretation", "$$D_t = A_t - \\max_{\\pi \\ne \\top}", "Exact split gap D_t.", whole=True)
    text("s7-2-thm8-tail", "interpretation", "*Thus the history boundary jumps from $\\pi_* = \\bot$", "One-round jump of history boundary with stationary marginals.", whole=True)
    text("s7-2-thm8-proof", "interpretation", "*Proof.* Relative to $U$, a block of size $k$", "Log-convexity and Cauchy-Schwarz proof of Theorem 8.", whole=True)
    comp("s7-2-splits", "Exact rational enumeration confirms Theorem 8 across all 2,465 proper block-size partitions",
         [("2,465", "/collective_repair/role_allocation/split_cases_checked")],
         "count of proper block-size partitions", "Exact verification of Theorem 8 over n=2..14 and t in {0,1,2,4,9}")
    src("src-rosenski2016", "No global broadcast bit is even necessary to converge",
        "rosenski2016", "abstract", "abstract",
        "PMLR record and abstract inspected; cited for decentralized collision-based allocation.")
    text("s7-2-decent", "interpretation", "Exact rational enumeration confirms Theorem 8 across all 2,465 proper block-size partitions",
         "Verification domain and decentralized pairwise-collision allocation rule.", whole=True)

    text("s7-3-intro", "interpretation", "Returning to the even-$n$ parity convention", "Transition to signed cost of subgroup-invisible parity.", whole=True)
    text("s7-3-thm9", "interpretation", "**Theorem 9 (Exact signed cost of the parity convention).**", "Statement of Theorem 9.", whole=True)
    text("s7-3-thm9-eq", "interpretation", "$$\\max_{h = \\pm 1} \\mathcal{C}(P_h) = 1 + 2^{n-1}\\rho", "Exact parity signed norm, contrast norm, and learning gain.", whole=True)
    text("s7-3-thm9-p1", "interpretation", "*Proof.* Parameterize binary iid laws", "Polynomial duality representation of P_h.", whole=True)
    text("s7-3-thm9-p2", "interpretation", "The $n$-th Chebyshev polynomial $T_n(\\cos u)", "Chebyshev extremal leading coefficient proof.", whole=True)
    comp("s7-3-nums", "Conditioning on the logged calibration convention $H$ reveals",
         [("5.8", "/collective_repair/parity/examples/4/max_cost_rho06", {"decimals": 1}),
          ("20.2", "/collective_repair/parity/examples/6/max_cost_rho06", {"decimals": 1}),
          ("77.8", "/collective_repair/parity/examples/8/max_cost_rho06", {"decimals": 1})],
         "signed variation norm", "Parity conditional signed norm max_h C(P_h) at rho=0.6 for n=4,6,8")
    text("s7-3-obs", "interpretation", "Theorem 9 separates three experimental observables",
         "Distinction among pooled cost, conditional cost, and signed contrast.", whole=True)

    # ---- Section 8 ----
    text("s8-intro", "interpretation", "Passing a donor-swap test establishes a Type IV", "Transition from Type IV boundaries to Type V maintenance mechanisms.", whole=True)
    text("s8-1-setup", "definition", "In the relay of Section 4.2, links synchronize permanently", "Mean-field link synchronization and decay model.", whole=True)
    text("s8-1-ode", "definition", "$$\\frac{\\mathrm{d}p}{\\mathrm{d}t} = \\alpha(1 - p) p^m", "Mean-field persistence differential equation.", whole=True)
    text("s8-1-scope", "assumption", "This equation describes mean-field ensemble feedback", "Mean-field modeling assumption.", whole=True)
    text("s8-1-prop4", "interpretation", "**Proposition 4 (Threshold for persistence).**", "Persistence saddle-node bifurcation statement.", whole=True)
    text("s8-1-prop4-eq", "interpretation", "$$0 < \\frac{\\delta}{\\alpha} <", "Exact persistence threshold inequality.", whole=True)
    text("s8-1-prop4-tail", "interpretation", "*When this inequality holds, the smaller positive equilibrium", "Stability classification of positive roots.", whole=True)
    text("s8-1-prop4-proof", "interpretation", "*Proof.* Linearizing at $p = 0$", "Proof of Proposition 4.", whole=True)
    comp("s8-1-nums", "For $m = 4$ links, the critical threshold is",
         [("4", "/boundaries/persistence/links"),
          ("0.1055", "/boundaries/persistence/critical_ratio", {"decimals": 4}),
          ("0.08", "/boundaries/persistence/ratio_008/delta_over_alpha", {"decimals": 2}),
          ("0.5716", "/boundaries/persistence/ratio_008/unstable_root", {"decimals": 4}),
          ("0.0534", "/boundaries/persistence/ratio_008/unstable_gain", {"decimals": 4}),
          ("0.8843", "/boundaries/persistence/ratio_008/stable_root", {"decimals": 4}),
          ("0.3058", "/boundaries/persistence/ratio_008/stable_gain", {"decimals": 4}),
          ("0.13", "/boundaries/persistence/ratio_013/delta_over_alpha", {"decimals": 2})],
         "dimensionless ratio, synchronization probability, and gain", PERS_COND, whole=True)
    text("s8-1-nums-ctx", "interpretation", "For $m = 4$ links, the critical threshold is",
         "Exact fraction 27/256, peak p=3/4, and dynamical interpretation.", whole=True)

    text("s8-2-setup", "definition", "When parts of a collective are destroyed and replaced", "One-way erasure and replacement communication model.", whole=True)
    text("s8-2-thm10", "interpretation", "**Theorem 10 (Repair budget and historical-identity ceiling).**", "Statement of Theorem 10.", whole=True)
    text("s8-2-thm10-eq", "interpretation", "$$A_{\\mathrm{repair}}^*(D) = \\frac{1 + \\min(1, D / L)}{2}.$$", "Optimal repaired accuracy.", whole=True)
    text("s8-2-thm10-tail", "interpretation", "*Certain restoration of perfect acquisition requires", "Fixed-length bit threshold and 1/r! identity cap.", whole=True)
    text("s8-2-thm10-p1", "interpretation", "*Proof.* Conditional on the erased positions", "Proof of functional repair bit threshold.", whole=True)
    text("s8-2-thm10-p2", "interpretation", "Conversely, conditional on the entire ordered survivor state", "Proof of 1/r! historical-identity ceiling.", whole=True)
    comp("s8-2-enum", "Exhaustive enumeration over all 79,438 erasure and surviving-assignment configurations",
         [("79,438", "/collective_repair/regeneration/erasure_cases_checked"),
          ("8", "/collective_repair/regeneration/max_n_exhausted")],
         "count of erasure configurations", REGEN_COND)
    text("s8-2-shuf", "interpretation", "If one wishes to evaluate the exchangeable norm $\\mathcal{C}$ after repair",
         "Symmetrization remark and exhaustive check context.", whole=True)
    # Table 6 rows
    for r_s, anchor, sets_s, bits_s in [
        ("1", "| 10 | 1 |", "10", "4"),
        ("2", "| 10 | 2 |", "45", "6"),
        ("5", "| 10 | 5 |", "252", "8"),
        ("10", "| 10 | 10 |", "1", "0"),
    ]:
        comp(f"s8-2-t6-r{r_s}", anchor,
             [(r_s, f"/collective_repair/regeneration/n10_table/{r_s}/r"),
              (sets_s, f"/collective_repair/regeneration/n10_table/{r_s}/possible_sets"),
              (bits_s, f"/collective_repair/regeneration/n10_table/{r_s}/bits_for_sure_repair")],
             "roles, subsets, and bits", f"Functional regeneration budget at n=10, r={r_s}", whole=True)
        text(f"s8-2-t6-r{r_s}-odds", "interpretation", anchor,
             f"Exact prior-ordering ceiling 1/{r_s}! in Table 6 for n=10, r={r_s}.", whole=True)
    text("s8-2-t6-cap", "definition", "Table: Functional regeneration bit budgets", "Caption of Table 6.", whole=True)
    comp("s8-2-n10-r5", "Erasing half of a ten-sensor collective ($r = 5$)",
         [("5", "/collective_repair/regeneration/n10_table/5/r"),
          ("8", "/collective_repair/regeneration/n10_table/5/bits_for_sure_repair"),
          ("120", "/collective_repair/regeneration/n10_table/5/old_order_denom")],
         "roles, bits, and denominator", "Worked n=10, r=5 separation of functional repair and identity")
    comp("s8-2-n10-r10", "Erasing all ten sensors reduces the repair budget",
         [("0", "/collective_repair/regeneration/n10_table/10/bits_for_sure_repair")],
         "bits", "Nonmonotone zero-bit budget under complete erasure n=10, r=10")
    text("s8-2-n10-ctx", "interpretation", "Erasing half of a ten-sensor collective ($r = 5$)",
         "Worked n=10 nonmonotonicity and operational identity disclaimer.", whole=True)
    text("s8-2-fig3-cap", "interpretation", "![Left: functional regeneration versus historical continuity", "Caption of Figure 3.", whole=True)

    text("s8-3-intro", "interpretation", "The regeneration rule above requires knowing", "Question motivating internal repair without surviving address labels.", whole=True)
    text("s8-3-setup", "definition", "Equip an even-$n$ collective with three independent noisy tracks", "Three-track parity consolidation model and reliability R.", whole=True)
    text("s8-3-thm11", "interpretation", "**Theorem 11 (Separation across every cut).**", "Statement of Theorem 11.", whole=True)
    text("s8-3-thm11-eq", "interpretation", "$$R_* = \\frac{3\\rho - \\rho^3}{2},$$", "Connected majority repair reliability.", whole=True)
    text("s8-3-thm11-tail", "interpretation", "*which strictly exceeds $\\rho$ for all $0 < \\rho < 1$.", "Strict gap and marginal preservation in Theorem 11.", whole=True)
    text("s8-3-thm11-p1", "interpretation", "*Proof.* Fix the independent random coins.", "Side-product reduction in proof of Theorem 11.", whole=True)
    text("s8-3-thm11-p2", "interpretation", "Expand $f$ and $g$ in the orthonormal Walsh-Fourier basis", "Fourier basis setup on {-1, 1}^3.", whole=True)
    text("s8-3-thm11-peq", "interpretation", "$$\\bigl|\\mathbb{E}[H f(U) g(V)]\\bigr|", "Odd-cardinality Walsh-Fourier cut bound.", whole=True)
    text("s8-3-thm11-p3", "interpretation", "by Cauchy-Schwarz and Parseval's identity", "Attainment of |R| <= rho by copying track 1.", whole=True)
    text("s8-3-thm11-p4", "interpretation", "With unrestricted internal communication, the three full track products", "Majority repair optimality and relative-product implementation.", whole=True)
    src("src-yang2007", "The cut bound shares the Fourier-analytic structure",
        "yang2007", "abstract", "abstract",
        "Crossref DOI verified and abstract inspected; cited for non-interactive correlation distillation.")
    text("s8-3-cor4", "interpretation", "**Corollary 4 (Arbitrary final reader).**", "Cut ceiling survival under arbitrary final decoders.", whole=True)
    text("s8-3-cor4-proof", "interpretation", "*Proof.* Every proper subset product has identical mean", "Proof of Corollary 4.", whole=True)
    comp("s8-3-exhaust", "Our exact rational checker exhausts all $256^2 =$ 65,536 pairs",
         [("65,536", "/collective_repair/internal_repair_cut/rule_pairs_per_rho"),
          ("327,680", "/collective_repair/internal_repair_cut/total_rule_pair_evaluations")],
         "count of rule-pair evaluations", CUT_COND, whole=True)
    text("s8-3-exhaust-ctx", "interpretation", "Our exact rational checker exhausts all $256^2 =$ 65,536 pairs",
         "Exact exhaustive verification count 256^2 = 65,536 across five reliability levels.", whole=True)
    # Table 7 rows
    for rkey, anchor, rho_d, cut_p, conn_p, adv_d, conn_r in [
        ("0", "| $0$ (0.0) |", "0.0", "50.0%", "50.0%", "0.00", None),
        ("1_5", "| $1/5$ (0.2) |", "0.2", "60.0%", "64.8%", "4.80", ("0.296", 3)),
        ("3_5", "| $3/5$ (0.6) |", "0.6", "80.0%", "89.6%", "9.60", ("0.792", 3)),
        ("9_10", "| $9/10$ (0.9) |", "0.9", "95.0%", "99.275%", "4.28", ("0.9855", 4)),
        ("1", "| $1$ (1.0) |", "1.0", "100.0%", "100.0%", "0.00", None),
    ]:
        vals = [
            (rho_d, f"/collective_repair/internal_repair_cut/results/{rkey}/rho", {"decimals": 1}),
            (cut_p, f"/collective_repair/internal_repair_cut/results/{rkey}/cut_accuracy", {"scale": 100, "decimals": 1}),
            (conn_p, f"/collective_repair/internal_repair_cut/results/{rkey}/connected_accuracy",
             {"scale": 100, "decimals": 3 if rkey == "9_10" else 1}),
            (adv_d, f"/collective_repair/internal_repair_cut/results/{rkey}/accuracy_advantage", {"scale": 100, "decimals": 2}),
        ]
        if conn_r is not None:
            vals.append((conn_r[0], f"/collective_repair/internal_repair_cut/results/{rkey}/connected_reliability", {"decimals": conn_r[1]}))
        comp(f"s8-3-t7-{rkey}", anchor, vals,
             "reliability, percent accuracy, and percentage points", f"Three-track cut vs connected repair at rho={rho_d}", whole=True)
        text(f"s8-3-t7-{rkey}-frac", "interpretation", anchor,
             f"Exact rational fractions in Table 7 at rho={rho_d}.", whole=True)
    text("s8-3-t7-cap", "definition", "Table: Exact rational comparison between the sharp separated-cut ceiling", "Caption of Table 7.", whole=True)
    comp("s8-3-peak", "At $\\rho = 0.6$, every separated cut caps delayed accuracy",
         [("0.6", "/collective_repair/internal_repair_cut/results/3_5/rho", {"decimals": 1}),
          ("80.0\\%", "/collective_repair/internal_repair_cut/results/3_5/cut_accuracy", {"scale": 100, "decimals": 1}),
          ("89.6\\%", "/collective_repair/internal_repair_cut/results/3_5/connected_accuracy", {"scale": 100, "decimals": 1}),
          ("9.60", "/collective_repair/internal_repair_cut/results/3_5/accuracy_advantage", {"scale": 100, "decimals": 2}),
          ("0.5774", "/collective_repair/internal_repair_cut/peak_advantage_rho", {"decimals": 4}),
          ("9.62", "/collective_repair/internal_repair_cut/peak_accuracy_advantage", {"scale": 100, "decimals": 2})],
         "reliability, percent accuracy, and percentage points", CUT_COND)
    text("s8-3-peak-ctx", "interpretation", "At $\\rho = 0.6$, every separated cut caps delayed accuracy",
         "Interpretation of cut separation and single-site deletion fault boundary.", whole=True)
    text("s8-3-fig4-cap", "interpretation", "![Left: delayed accuracy $(1 + R)/2$", "Caption of Figure 4.", whole=True)

    # ---- Section 9 ----
    text("s9-intro", "assumption", "The theorems above translate directly into a falsifiable laboratory protocol", "Prespecified experimental protocol scope.", whole=True)
    text("s9-arms", "definition", "Take three exchangeable software agents with fixed input and output ports.", "Three-agent randomized history arms and checkpointing.", whole=True)
    text("s9-assembly", "definition", "At every checkpoint, assemble all five partitions of the three roles", "Five-partition assembly, fresh rules, and private readout.", whole=True)
    text("s9-contrast-def", "definition", "For each history arm $s$, checkpoint $t$, and proper split $\\pi$", "Definition of split penalty d_{s,t}(pi) and factorial contrast.", whole=True)
    text("s9-contrast-eq", "definition", "$$\\bigl[d_{\\mathrm{joint,post}}(\\pi)", "Primary factorial contrast.", whole=True)
    text("s9-contrast-req", "assumption", "Both differences, together with intact acquisition gain", "Requirement to report intact acquisition gain separately.", whole=True)
    text("s9-discrim", "interpretation", "The control arms discriminate competing mechanisms cleanly.", "Discrimination among expression, broadcast convention, persistence, and Type V repair.", whole=True)
    text("s9-llm", "interpretation", "In a language-model testbed, this design can be implemented", "Proposed modular language-model testbed with basis-rotation control.", whole=True)

    # ---- Section 10 & Availability ----
    text("s10-1-attrib", "interpretation", "Honest placement against existing work narrows what can be claimed as original.", "Explicit attribution of all prior conceptual, experimental, algebraic, and mathematical precedents.", whole=True)
    text("s10-1-orig", "interpretation", "Against that background, four specific contributions stand as candidate advances", "Scoped originality statement of the four candidate contributions.", whole=True)
    text("s10-2-head", "assumption", "### 10.2 Five constitutive limits", "Heading enumerating the five constitutive limits.", whole=True)
    text("s10-2-intro", "assumption", "Five structural blind spots bound every conclusion", "Introduction to the five constitutive limits.", whole=True)
    text("s10-2-lim1", "assumption", "First, a perfectly standardized collective is invisible", "Blind spot 1: standardized collectives have pi_* = bot.", whole=True)
    text("s10-2-lim2", "assumption", "Second, incidental shared labels or exogenous common causes", "Blind spot 2: snapshot non-identifiability under shared labels or external dealers.", whole=True)
    text("s10-2-lim3", "assumption", "Third, a single partition cannot represent overlapping coalitions", "Blind spot 3: merging overlapping coalitions under pooled probes.", whole=True)
    text("s10-2-lim4", "assumption", "Fourth, the history boundary depends on the declared physical decomposition", "Blind spot 4: dependence on role decomposition vs. rolewise relabeling invariance.", whole=True)
    text("s10-2-lim5", "assumption", "Fifth, operational individuation and active repair do not cross", "Blind spot 5: epistemic boundary at Stages VI and VII.", whole=True)
    text("s-avail", "definition", "The code, verification receipts, figures, and claim ledger are at", "Code and data availability statement naming repository and Python 3.12 software versions.", whole=True)
