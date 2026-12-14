# VI–VII · Principia Relativitatis et Interoperabilitatis

**Which distinctions can we share, and which can we correct together?**

Research tier · 14 December 2026 · [Starting point O-09](../principia_observatoris_cucc_2026-12-14/FORMALISM.md) · [Exact witnesses](frames.py)

Suppose two departments always agree on whether a request is open or closed despite using different internal records. Now try changing the status and then changing it back, keeping every private distinction and every permitted match between departments intact. Even when the departments have the same number of records in each status, this can be impossible. The decisive test compares **which records can match**, including their types. Counting records misses the obstruction.

This chapter supplies a finite criterion for such corrections, computes the largest possible alphabet for them, and locates two further costs. One is the cost of disagreement when exact sharing fails. The other is the minimum size of a permitted message when passive agreement fails. These are calculations on interfaces. They confer no authority to change another person's account, commitments or history.

## VI.1 · The marked comparison problem

Fix a finite nonempty set of frames $v$ (observer, partner, context, version and time window), each with a nonempty finite set $`X_v`$ of local reports. Tag the sets before taking their disjoint union $X$. Distinct frames may encode the same distinction differently. For every comparison type $e:u\to v$ record a relation $`R_e\subseteq X_u\times X_v`$. Keep the direction, type and raw evidence. A relation may be many-to-many.

For an event comparison, use a declared set $`M_e`$ of eligible marked histories, with reports $`r_u,r_v`$ on that domain. Use only

```math
R_e=\{(r_u(m),r_v(m))\mid m\in M_e\}.
```

Give predicted and counterfactual pairs separate diagrams. Record source family, acquisition, clock, orientation, unavailable trials, legal use, costs, and corrections. A duplicated transcript contributes no new support. Track multiplicity separately when estimating a law. A missing edge in a sample does not prove impossibility. Theorems about a complete support require a complete model or an additional certificate.

SUCC retains the causal acquisition of the local record. One FUCC operation pulls a downstream test $g$ back along a deterministic map $T$ to $g\circ T$. A different FUCC operation uses the converse relation to find candidate origins. These operations have different types. CUCC records attained pairs on the same mark. Preserve higher joint supports whenever the task requires them. Pairwise reduction alone can erase the distinction between the two parity laws in O-04.

A **shared readout** is a family $`q_v:X_v\to Y`$ into one specified task alphabet, equal across every comparison pair. Fix the meanings of the task values before scoring. A **section** chooses one $`x_v`$ per frame satisfying all the relations. Even a section requires a further witness of joint source realization if the diagram was assembled from separate contexts.

### F1 · Maximum shared readout

Form a graph on $X$ by joining each comparison pair, forgetting direction **only for connectivity**. Keep isolated labels. Let $Q$ be the component set, $p:X\to Q$ its projection. Every shared readout factors uniquely as $q=h\circ p$. Indeed, equality propagates on paths in either direction, so $h$ is well defined. Every such $h$ works, and every component has a representative. This is the universal quotient for the specified equalities. A component absent from some frame need not be attainable there.

When all reports are defined on the same marks, connect all their same-mark values. The attained tuple of reports is the information available **after pooling**. The component label is the finest deterministic information recoverable **by each separately** on those marks. For a full square of two binary reports, pooling has four possible outcomes and the shared label has only one. This is the support construction behind the finite deterministic common part in [Gács and Körner, Definition 5](https://cs-web.bu.edu/faculty/gacs/papers/commoninf.pdf). No coding-rate or common-belief claim is needed.

Two changes to the observation family have opposite effects.

* Adding possible pairs at fixed resolution can only merge components. A new admissible source can destroy a former agreement.
* Refining every report by retaining more context, with projections sending every new comparison to an old comparison, induces a map from new components to old ones. Proof follows by projecting paths. Thus every old shared task survives by pullback. It may now be possible to read more. Erasing an old record or changing the legal domain invalidates that inference.

### F2 · Holonomy distinguishes agreement from gluing

Suppose the frame graph is connected and every comparison is the graph of a bijection $`T_e`$. Permit inverse traversal for mathematical comparison. Physical execution of a reverse step needs separate authorization. A choice of these maps is a discrete connection. Pick a root $o$, a spanning tree and its transports $`P_v:X_o\to X_v`$. Form the group $H$ on $`X_o`$ generated by

```math
h_e=P_v^{-1}T_eP_u,\qquad e:u\to v.
```

A closed traversal from the root transports by a product of these generators and inverses, since adjacent tree maps cancel. Conversely each generator is a root loop. A relabeling $`U_v`$ replaces $`T_e`$ by $`U_vT_eU_u^{-1}`$, hence conjugates $H$ by $`U_o`$. Replacing the tree changes the generating description. The loop group at the root is unchanged.

**Theorem.** Sections correspond to common fixed points of $H$. The finest shared readout classes correspond to **orbits** of $H$. Given a certified reference label $a$ at the root, a section through it exists exactly when all generators fix $a$, and is then unique.

**Proof.** A section must assign $`P_v a`$ by the tree edges. The remaining edges require exactly $`h_e a=a`$. For the second claim every label connects to its tree preimage. Two root labels are connected precisely when a loop sends one to the other. Apply F1.

For three charts with the first two maps identity and return map swapping 0 with 1 and 2 with 3, there is no section. There are still two shared classes, the two pairs. If all three edge types purported to describe one simultaneous observed triple, the empty section set rejects that source claim. Pairwise trials in distinct contexts remain possible. The distinction parallels [Abramsky and Brandenburger's global-section obstruction](https://arxiv.org/abs/1102.0264) at the level of finite constraints. No quantum mechanism follows.

**Anchors and curvature.** A fixed point certifies only that label. Swapping 1 and 2 while fixing 0 passes a test at 0. To certify path independence for every label, the loop action must be trivial. A family of reference labels suffices if its pointwise stabilizer in the *allowed calibration group* is trivial. This follows by applying the stabilizer condition to each generator. A personal index, a source-authenticated reference and a chosen root play three different roles. The cogito supplies no external calibration.

Use a face loop as discrete curvature only after specifying which loops bound elementary faces. Even zero face defects can leave global holonomy on a space with holes, for example a cycle with no faces and one nonidentity link. If a translation merges two labels and a return decoder picks one, the resulting nonidentity endomorphism is a loss of information. F1 still works. The inverse transport required by F2 is unavailable.

### F3 · A Green bound on the price of disagreement

Use the F1 graph with a declared positive weight $`w_e`$ on each retained pair. Give absent constraints no edge. In the counting inner product let $D$ have one row per pair, head minus tail. For real-valued readouts set

```math
H_D=D^\top W D,\qquad W=\mathrm{diag}(w_e),\qquad
E(f)=\frac12 f^\top H_D f .
```

Its kernel is exactly the shared real tasks by positivity. In the bijective case a whole chart-to-chart comparison contributes the weighted discrepancies of $`f_v\circ T_e`$ against $`f_u`$. Permuting chart coordinates and transporting all weights, anchors and tests leaves $E$ invariant. When all pair weights within a given chart comparison coincide, this is a finite instance of a connection Laplacian in the permutation representation. More general linear restrictions to common overlap spaces give the degree-zero construction in [Hansen and Ghrist](https://arxiv.org/abs/1808.01513). Relabeling invariance requires compatible metrics.

Suppose two reference reports $i,j$ demand $`f_i-f_j=d`$. If they are in different components the minimum energy is zero. Otherwise, for distinct $i,j$, put $`b=e_i-e_j`$ and let $`G=H_D^+`$ invert $`H_D`$ on the orthogonal complement of its kernel and vanish on the kernel. Then

```math
R=b^\top G b>0,\qquad
\min E=\frac{d^2}{2R},\qquad
f_*=\frac{d}{R}G b
```

up to arbitrary component constants. In fact $b$ is orthogonal to component constants, so $`H_D G b=b`$. Thus $`f_*`$ attains the constraint, and the cross term against any feasible variation $z$ is $d\,b^\top z/R=0$. The energy increment is exactly $E(z)$. This inverse positive operator is the precise Green construction here. Its units follow the chosen loss. Calling $`H_D`$ a Hamiltonian supplies no physical clock, gravitational field or quantum dynamics.

**A single bridge.** Give $`A_0 B_0`$ and $`A_1 B_1`$ unit weights. Anchor $`B_0=0`$ and $`A_1=1`$. Add $`A_0 B_1`$ of weight $`0<\epsilon\le 1`$. F1 now allows only a constant exact readout. Yet the minimum real energy is $\epsilon/(2(1+2\epsilon))$. The free values at $`A_0,B_1`$ are $\epsilon/(1+2\epsilon)$ and $(1+\epsilon)/(1+2\epsilon)$ by the two stationarity equations. A binary task costs at least $\epsilon/2$ since some edge on the path must cross, and cutting the bridge attains it. As the bridge vanishes the optimal cost goes to zero while exact nonconstant sharing returns only on deletion. A low residual cannot license an exact common meaning. Audit the bridge's provenance before altering its weight or removing it.

## VII.1 · From a shared reading to a shared correction

### F4 · Classification of total compatible edits

Return to the original finite **typed** relations. A proposed public task $q:X\to Y$ is a shared readout. Let $Y$ be nonempty and finite. Ask for a total family of local operations $`p_v:X_v\times Y\to X_v`$ on working representations. Suppress frame indices in the three lens laws

```math
q(p(x,y))=y,\qquad
p(x,q(x))=x,\qquad
p(p(x,y),z)=p(x,z).
```

Require that simultaneous edits preserve every comparison type

```math
(x,x')\in R_e\quad\Longrightarrow\quad
(p_u(x,y),p_v(x',y))\in R_e
\quad\text{for every } y.
```

Frame membership, directions and relation names must be preserved. Additional immutable unary types can be encoded as named diagonal relations. This specification permits overwriting a *view* while retaining its complementary information. The immutable evidence journal stays outside the view. Actions with permission checks, memory of intermediate changes, or a genuine cost of undoing need a different, usually partial, contract.

Let $`D_y`$ be the entire diagram restricted to labels with readout $y$. An isomorphism consists of one bijection per frame preserving and reflecting every named relation.

**Theorem.** The specified edits exist exactly when all $`D_y`$ are mutually isomorphic. For any fixed $`y_0`$, the number of edit families equals

```math
\prod_{y\ne y_0}\lvert\mathrm{Iso}(D_{y_0},D_y)\rvert .
```

**Proof.** Restrict the edit to $y$ on inputs of value $`y_0`$. This gives a map $`b_y:D_{y_0}\to D_y`$. Editing back to $`y_0`$ is inverse in both orders by the second and third laws. Both directions preserve all named relations. Also $`b_{y_0}`$ is identity. Conversely, choose any such isomorphisms, with identity for $`y_0`$. On a label with readout $t$, edit to $y$ by $`b_y b_t^{-1}`$. Cancellation gives all three laws. Every comparison has both ends in a common $`D_t`$ by F1, so simultaneous edits preserve it. The third law forces this same formula for any original family. The independent choices therefore count the operations exactly.

**Corollary.** Classify the connected components of F1 up to typed diagram isomorphism. For each occurring type $c$ let $`m_c`$ count its copies. A shared task with $k$ values supporting total compatible edits exists exactly when

```math
k\mid m_c\quad\text{for every }c.
```

The largest possible alphabet has size $`\gcd_c m_c`$. Every task fiber is a union of whole components. Isomorphisms match components of equal type, forcing equal counts in all fibers. Conversely distribute the copies of each type equally and choose the component isomorphisms. Each frame is nonempty and thus occurs in each fiber. Apply the theorem. This optimizes over freely chosen alphabets. A prescribed meaning must pass the original fiber test.

This specializes the constant-complement principle for very well-behaved lenses ([Riley, Proposition 4.1.3](https://arxiv.org/pdf/1809.00738)) to a diagram of finite comparisons. The arithmetic count concerns structural editability. A person may prefer to refuse the edit, and a genuine correction may intentionally preserve evidence of the earlier error.

**Two failures of counting alone.**

* Two charts each have two labels for each of two values. On the first value every left label may match either right label. On the second value one of those four pairs is missing. Both blocks are connected. The two values are exactly readable. An isomorphism cannot change four pairs into three, so no such edits exist.
* With bijective comparisons, tree transport identifies the fibers at the root. A diagram isomorphism is exactly a root bijection commuting with every loop on the corresponding fibers. Necessity follows by transport round a loop. Sufficiency follows by extending the root bijection along the tree and using the commuting equations for the remaining edges. On labels 0 through 3 take the two pairs from F2. A single simultaneous swap admits two compatible edits between pairs, corresponding to the two bijections. Two separate loop generators, one swapping just the first pair and one just the second, have exactly the same orbits. Yet the first swap fixes both labels of the second pair, so an intertwining bijection would identify the first two labels. No such bijection exists.

Thus even full knowledge of the finest shared deterministic readout can miss whether correction commutes with transport. Retain the underlying relation types. If only a lossy summary survives, the answer may be undecidable from that summary.

### F4a · When the source is unresolved

Let several candidate source maps supply different comparison relations on the same local reports. An edit that must work without learning the source needs a **single family** of updates valid in every candidate. Give the comparisons separate names indexed by source hypothesis, even though the editor cannot observe which hypothesis holds. F4 applies unchanged. For a shared readout the union of the relations suffices, because equality on every pair is equivalent to equality on their union. For an edit, preservation of the union alone may transport a valid pair into a pair supported only by a different source.

**Counterexample with no missing labels.** Each department has records $(t,i)$, where $t$ is open or closed and $i$ is a local bit. Only records of equal status may correspond. Each block allows all four bit pairs except the indicated one.

| Candidate source | Missing when open | Missing when closed | Forced correction from open to closed |
| --- | --- | --- | --- |
| A | $(1,1)$ | $(1,1)$ | Keep both bits |
| B | $(0,1)$ | $(1,0)$ | Flip both bits |

A block isomorphism must send its unique missing pair to the unique missing pair of the other block. This determines both binary permutations. Each candidate therefore allows exactly one correction family. Forgetting the source makes both blocks complete and displays four families, but none works uniformly. For example keeping both bits carries the allowed open pair $(1,0)$ to a forbidden closed pair under B. The public status remains exactly readable throughout.

So the pressure to resolve a source can arise **at correction time**, even when reading requires no further information. A lawful calibration distinguishing A from B selects the right family. Without that probe the current correction contract calls for a hold or a weaker task. Recording a preference for A cannot supply the missing calibration.

### F5 · Future compatibility and institutions

Suppose each local report carries a deterministic partial successor for every shared action $a$. Augment the report first if it lacks memory needed for that description. A common operational machine must identify all F1 pairs, respect the required public readout, agree on legality and send equal reports under each legal action to equal reports.

Start with F1 components. In each block reject differing required readouts or differing action domains. Merge all successors of block members under each common legal action, take equivalence closure, and repeat until stable.

**Theorem.** Rejection rules out such a machine. Otherwise the stable projection gives the finest such common machine on attained states, unique up to renaming. Each strict round reduces the number of blocks, so there are at most $\lvert X\rvert-1$ strict rounds.

**Proof.** Every candidate identification contains the initial pairs. Inductively every forced merge lies in its kernel by deterministic action compatibility. A failed test contradicts preservation. At stability, both legality and each successor descend to blocks. Every candidate factors uniquely through these blocks on attained states and that factor preserves transitions. This construction **merges** forced identifications. Predictive minimization in O-02 **splits** initially indistinguishable states. If two forced partners have distinguishable future required traces, both directions expose a conflict.

For instance two reports may agree about a pending request, with a grant legal in just one. The readout survives while the common controller fails. A partner may learn to predict the difference by retaining authority context. Declaring the authority difference irrelevant to the public status never grants the missing action.

[Distributed Institutional Realization](../distributed_institutional_realization_2026-09-15/README.md) defines a macrostate by the response signature over a declared intervention domain. F5 tests whether locally asserted correspondences can coexist with such a response machine across time. The extra assumption of local deterministic sufficiency matters. A static shared label alone supplies neither institutional persistence nor a group mind.

### F6 · Restricted probes that reconstruct the machine

Fix finite action and outcome alphabets. Encode each state as a vertex. For each action $a$, record a unary predicate for explicitly disabled states and a binary relation $`E_{a,b}`$ for steps with result $b$. Include unary status predicates if required. A complete deterministic table has exactly one disabled fact or one outcome and successor per state and action. For partial evidence, retain unknown separately. Failure to observe is no certificate of disablement.

Take the category of all finite relational structures in this signature with homomorphisms preserving positive facts. Identities and composition are ordinary functions. Use a bare vertex as one probe. For each unary predicate add a separate one-vertex probe carrying just that fact. For each binary relation add a separate two-vertex probe with just one edge of that type between distinct vertices. Include all morphisms between the probes. These test structures may be incomplete even when the objects under study are complete machines.

**Theorem.** The restricted nerve $N(X)(P)=\mathrm{Hom}(P,X)$, with precomposition on probe maps, is fully faithful.

**Proof.** The bare vertex component of a natural transformation gives a function of states. Naturality for its inclusions into a unary probe forces preservation of that predicate. Naturality for both endpoint inclusions forces preservation of every typed edge. The function then determines all components, since each probe map is determined by its vertex images, even when an edge maps to a loop. Conversely postcomposition with any homomorphism gives those components and commutes with every probe map. The two constructions are inverse. On complete deterministic tables this forces matching legality and commuting labeled successors. Bare vertices alone accept any state map, including one sending a disabled state to an enabled one.

This extends the [Affective Yoneda graph witness](../affective_yoneda_2026-11-07/FORMALISM.md) with action and permission types. It uses the [restricted/full Yoneda distinction](../semantic_optics_2026-10-01/FULL_YONEDA_CLOSURE.md). In an episode ledger, take eligible histories as vertices, include a typed edge only for a witnessed extension, and keep apparent sender, context, version and correction status in the recorded signature. Relabelings preserving those facts compose. A proposed compression that merges histories with different permissions fails F5. The nerve reconstructs the declared structure. Establishing this structure's adequacy for lived meaning is still a separate obligation.

### F7 · How much communication could repair a gap?

Fix a finite nonempty set of marked events $M$, sender report $s$, recipient reports $`r_i`$, and target $t$. A single noiseless deterministic public message must be computable from $s$. A policy may additionally require identical messages on specified event pairs. Let $P$ be the equivalence closure of these pairs together with equality of $s$. A message must be constant on each $P$-class. This protects only the specified direct distinctions. It does not rule out inference with side information.

Draw an edge between the classes of $m,n$ whenever some recipient has $`r_i(m)=r_i(n)`$ but $t(m)\ne t(n)$. Keep self-loops.

**Theorem.** A loop makes the requirement impossible. Otherwise the smallest message alphabet allowing every recipient to recover $t$ exactly on $M$ is the chromatic number of this graph.

**Proof.** Any valid message colors the classes and must differ on each edge, or a decoder sees identical inputs for two targets. Conversely, after a proper coloring, a recipient's report and color determine a unique target on attained pairs. This is the one-shot side-information argument of [Witsenhausen](https://doi.org/10.1109/TIT.1976.1055607) applied to required task distinctions, a family of recipients and a message constraint.

On three events with distinct targets and a fully informed sender, suppose each of three recipients confuses just a different pair. Each alone needs two signals. The common broadcast needs three. A rule requiring equal messages on one confused pair makes even an unbounded public alphabet inadequate. The proper response may be to hold or use a newly authorized, more informative context. The theorem authorizes neither disclosure nor bypass.

## Interpretation and source boundaries

The [foundation's three levels of other-I encounter](../../foundation/4_derived_concepts_and_predictions.md) stay separate. There is the actual other, the modeler's inferred content about the other, and the apparent presentation. An apparent source label belongs to the record. A verified source correspondence requires its own evidence. Even successful transfer on every probe here does not disclose an interlocutor's first-person life.

* [Trust and imprinting](../trust_kappa_rho_phi_2026-11-12/FORMALISM_AND_PROBES.md) can change which tests are pursued and which records are retained. Neither repeated uptake nor a high identity load authenticates the comparison edge. Keep contact, pathway status, probe measure, integration and outside source adequacy separate.
* [Reciprocal shared ground, research proposal](https://github.com/femboy2112/TLICA/pull/22) suggests the held-out test. Compare a partner-indexed decoder against literal lookup and source-aware retrieval under new role, context and paraphrase transformations. Keep raw replies, the preregistered transport, and independently supplied task corrections. Record refusals as such. A source swap and a shared wrong dictionary can preserve internal agreement while breaking target fidelity. A simpler rival that ties on transfer leaves the proposed mechanism unresolved.
* [Semantic Optics](../semantic_optics_2026-10-01/CATEGORICAL_OPTICS_BRIDGE.md) motivates the residual retained during correction. F4 specifies one concrete class of interfaces. The [operational quotient theorem](../semantic_optics_2026-10-01/OPERATIONAL_QUOTIENT_THEOREM.md) has separate functor hypotheses. No equivalence of all TLICA objects with optics follows.
* Read-only SUCC sources at [4f36fefe, CUCC](https://github.com/femboy2112/SUCC/blob/4f36fefefd779962d8dd1f76a36e103bd8972408/docs/CUCC.md), [geometry §1](https://github.com/femboy2112/SUCC/blob/4f36fefefd779962d8dd1f76a36e103bd8972408/docs/GEOMETRY_FRONTIER.md) and [SA-01–10](https://github.com/femboy2112/SUCC/blob/4f36fefefd779962d8dd1f76a36e103bd8972408/docs/CLAIM_SUPPLEMENT_SELF_ANCHOR.md) supply the same-mark, transport and calibration distinctions. The [CURVATURAE branch, CV-01–03](https://github.com/femboy2112/SUCC/blob/bef045fda892a0ee01c443cf7ab093942cd71867/research/2026-12-12/principia_curvaturae/README.md) motivates the anchored loss and Green calculation. We derive F3 directly for report labels. [GANDALF GA-01](https://github.com/femboy2112/SUCC/blob/4045a42531935e2a241469dacc722cfac2da7f68/research/2026-12-13/principia_gandalf/README.md) gives a separate example where a chart requires an explicit seam and orientation.

## Evidence ledger and replay

Run from repository root with standard-library Python.

~~~sh
python3 -I research/principia_observatoris/frames.py
~~~

The script prints JSON, including the raw weighted bridge and optimal free values. A single disagreement raises an exception. All cases are synthetic. The enumerators share the model definitions and authorship. They test the derivations through different computations and give no blind empirical replication.

| Claim | Acceptance and observed execution | Boundary or next discriminator |
| --- | --- | --- |
| F1–F2 · Disclosed in the finite model | Direct sections and component memberships matched loop fixed points and orbits on 8, 216 and 13,824 triangles with 2, 3 and 4 labels respectively | The four-label sweep includes 1,728 cases with two shared classes and no section. Demand a common source witness before claiming joint observation. |
| F3 · Disclosed | Exact stationarity and binary enumeration at bridge weights 0, 1/101, 1/3 and 1. At 1/101 the relaxed cost is 1/206 and the binary cost is 1/202 | Refuted that small mismatch ensures a nonconstant exact task. Reassess the entire source family that supplied the bridge. |
| F4 · Disclosed | Among 256 pairs of binary support blocks, 210 admitted no edits. Direct update tables and isomorphism counts agreed on every pair. On all 512 relations between two three-label frames, exhaustive read and update search matched the divisor test, with 505 maxima of 1 and seven of 3 | A genuine partial update may remain possible. Test the reachable subdiagram with permissions fixed. |
| F4a · Disclosed | All 65,536 ordered pairs of the 256 diagrams were compared. 940 admitted a uniform edit. In 288 cases each source and their union admitted edits while the uniform test failed | Preserve the source family index. A calibrating mark or a new alternative can change feasibility. |
| F5 · Disclosed | All 16 two-by-two support diagrams crossed with 81 partial operations matched exhaustive common codings. 856 of 1,296 were incompatible | New action or changed memory can break compatibility. |
| F6 · Disclosed | Of 324 state-map comparisons on two-state tables, 48 passed. Vertex tests alone accepted the 276 invalid maps too | Test a new action family before extrapolating adequacy. |
| F7 · Disclosed | On 3,125 triples of events with varying sender, two receivers, guard and target partitions, direct message enumeration agreed with coloring. There were 1,737 impossibilities, then 950, 429 and 9 cases needing one, two and three messages | Hold out a new recipient or change the legal signal constraints. |
| Human advantage · Conjectured, UNVERIFIED | No participant study. Existence of an effective correction protocol under ordinary memory, consent and action costs remains open | Use independently corrected, consented novel tasks and a simpler baseline. First-person equivalence remains Dark to this interface. |

The proofs combine established quotient, group action, Laplacian, lens, automaton, nerve and coloring arguments. The proposed contribution is their use together to distinguish passive agreement, joint realization, lawful correction and action under a specified TLICA interface. No priority claim is made.
