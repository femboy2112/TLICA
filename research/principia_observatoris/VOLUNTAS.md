# V · Voluntas — What can an observer change about its own next choice?

**Research tier · finite guarantees and one affine model · 2026-12-14.**

[Original problem O-08](../principia_observatoris_cucc_2026-12-14/FORMALISM.md) · [Executable witness](voluntas.py)

Imagine that one of three situations is real. You have time to ask one yes-or-no question before you must respond differently in each situation. Any two situations would be manageable. All three together defeat every possible question. Now suppose you can change what you will notice before that question. Even a single reliable distinction can make the task possible. Changing how strongly you feel about the same undifferentiated view need have no such effect.

This chapter asks which edits leave enough room to act, how much information must survive the edit and what a delay costs. The decisive object can be a **set of jointly incompatible possibilities** larger than a pair. Ranking a probe by how many rival pairs it separates can therefore send the observer toward the wrong intervention.

## What counts as a reflexive intervention

The [frozen account of Mode B and the two prerogatives](../../foundation/2_access_and_development.md) (§§4.4, 4.8) and [the gate and actuator](../../foundation/3_formal_apparatus.md) (§§8.9–8.11) govern the interpretation. Adopt Posit G for this application. Contact and self-directed focus can both write the slow historical structure $G$. Its readings include identity load $R(G)$ and the target $f=F(G,\mathsf A)$ of the tracking law $\dot b=\gamma(f-b)$. Neither write moves the indexed anchor. Effective self-direction requires accumulated structure and, in the posited gate, positive actual slack $S=M-\mathrm{Pressure}$ in matching capacity units. Mechanism, potential bandwidth, certified availability, actual firing and a durable effect are distinct.

For a finite episode, include in each state $x$ the world, body, $G$, executable toolkit, budgets, source calibration, retained record and all relevant history. A possible implementation at a decision epoch is

```math
G'=I(G,\mathsf A,a,\xi),\qquad
f'=F(G',\mathsf A'),\qquad
y'=h(G',\mathsf A',\xi').
```

Here $a$ is an enactable focus allocation or a lawful external act. The disturbances $\xi,\xi'$ range over declared joint possibilities. Dependence of the next report $h$ on the write is an **additional interface hypothesis**. A contact-driven change can have the same readout. A slow update may take several ticks. Charge them. For a passive interval of length $d$ with held target, $b'=e^{-\gamma d}b+(1-e^{-\gamma d})f$. Changing only $R$ leaves this update unchanged at fixed target and rate. It could still affect later pressure, perceived slack or reporting. Those routes must be modeled separately.

A policy is a description of observable history mapped to enacted operations. The policy search below is an external feasibility proof. No further faculty chooses the chooser. Restrict the policy class if the substrate cannot implement every finite table. The [filter paper §2](../../applications/choice_as_filter_v0_1_0.md) supplies the focus parameterization. The [agency paper §§5–7](../../applications/agency_architecture_v0_3_0.md) separates live options, trying, selection and reflective availability. A winning table alone cannot certify ownership, sourcehood or the [conditions for free choice](../../applications/free_will_v0_3_0.md).

## V1 · Viability with a changing observation channel

Fix finite alphabets, a deadline $T$, safe sets $`D_t`$ and a terminal requirement in $`D_T`$. Encode path constraints and time by augmentation. For every state and command, specify the **entire** finite relation

```math
K_t(x,a)\subseteq Y_{t+1}\times X_{t+1}.
```

The empty relation means unavailable. Model a failed attempt by a real successor, including its costs. Exclude impermissible acts in advance. Mandatory automatic behavior can be represented by a single available command with every possible outcome. A legal self-write can change future reports, available commands and budgets together. The observer retains its observation and command history over this horizon. Every possible world must remain represented. The model assumes the admissible continuations of an augmented state are exactly its specified transitions, including any shared hidden causes.

Let $B$ be the nonempty set of possible current states at one retained history. For a common command put

```math
B_{a,y}=\{x'\mid \exists x\in B,\ (y,x')\in K_t(x,a)\}.
```

Define $`W_T(B)`$ by $`B\subseteq D_T`$. Earlier use

```math
\begin{aligned}
W_t(B)\quad\Longleftrightarrow\quad
&B\subseteq D_t\ \text{ and there exists }a\ \text{such that}\\
&\forall x\in B,\quad K_t(x,a)\ne\varnothing,\\
&\forall y\ \text{with }B_{a,y}\ne\varnothing,\quad W_{t+1}(B_{a,y}).
\end{aligned}
```

**Theorem.** $`W_t`$ is exactly the existence of a deterministic policy guaranteeing the requirements against every allowed continuation. It is downward closed on nonempty supports. For stationary finite safety without a deadline, iterating the same predecessor from all safe nonempty supports until stable gives the infinite-horizon winning region.

**Proof.** At the deadline only membership matters. A successful policy issues one command at the common history. Every possible report leaves the policy responsible for every successor carrying that report. Hence each continuation wins by induction. Conversely attach a witnessing continuation to each possible report. Perfect recall keeps the resulting branches apart. A smaller support can replay the same policy, since removing worlds can only remove outcomes. For stationary safety the predecessor is monotone by inclusion of winning families. Iteration decreases on a finite set. At the fixed point select one witnessing command per support and update by the observed report, remaining inside forever. A support rejected after $j$ steps cannot survive that finite horizon, hence cannot win forever. This last result assumes a stationary finite augmentation and enough memory for the support update. ∎

If the observed history is erased, two previously distinct branches might require one common command again. For example, disclose a bit, force erasure and then require the matching answer with no other retained trace. The perfect-recall policy wins and a memoryless answer fails for one value. Constrain the actual controller before using V1. An observed empty support signals model conflict. A singleton created by deleting the true world can be wrong.

For a specified nonnegative **common known** stage charge $`c_t(B,a)`$, replace the existential choice by minimization and the report test by a maximum. Give safe terminal supports cost zero, unsafe supports and unavailable minima cost $+\infty$.

```math
J_t(B)=\min_{a\ \mathrm{common}}
\left(c_t(B,a)+\max_{y:B_{a,y}\ne\varnothing}J_{t+1}(B_{a,y})\right)
\quad(B\subseteq D_t).
```

The same first-step proof gives the least worst-case cost. Hidden state-dependent cumulative charges need their own registers and a terminal worst-case readout. Adding separate worst-case charges across incompatible histories can overprice an act.

**Effective relative to a task.** Compare matched policies with the same world support, deadline, rights and budgets. Require an implementable self-write, a changed downstream operation through $G$, and a prospective consequence such as winning where every allowed non-writing policy loses. A reachable winning policy witnesses a capacity. Exercise requires a realized legal trace. Even a strict advantage against that baseline leaves open whether a different automatic or environmental mechanism could produce the same behavior.

## V2 · When a filter really is a change of coordinates

The pointwise image condition in the filter paper recovers each state's set of focus allocations. A second test is needed when a controller must realize an allocation without knowing the state.

At a common history let $`A_x`$ be the abstract available allocations and $`Q_x`$ the available filter codes. Let $`\pi_x:Q_x\to A_x`$ realize an allocation. Assume every downstream consequence, including cost and observation, depends on the code solely via the realized allocation. Compare an abstract controller that can issue a common allocation name with one that can issue a common code. Their attainable functions on hidden states are

```math
\begin{aligned}
D_A(B)&=\{(a)_{x\in B}\mid a\in\bigcap_{x\in B}A_x\},\\
D_Q(B)&=\{(\pi_x(q))_{x\in B}\mid q\in\bigcap_{x\in B}Q_x\}.
\end{aligned}
```

**Theorem.** Equality of these sets at every relevant support suffices to preserve the attainable marked trajectories of policies, up to translation of command names. Equality at a support is necessary to preserve **every** one-step requirement there that can test the state and realized allocation together.

**Proof.** Translate a chosen command to one with the identical vector. All states then give identical successor and report relations. Translate recursively at each history, remembering the simulated controller's command names if necessary. Reverse the argument for the other inclusion. For necessity choose a vector in the set difference and require exactly that realized allocation at each hidden state. Only one controller can guarantee it. ∎

**Falsifier.** Let $x,q$ be bits and $`\pi_x(q)=q\oplus x`$ (exclusive or). Each map is bijective. At the support of both states, the abstract vectors are $00,11$ and the code vectors are $01,10$. The latter lose the ability to guarantee allocation zero and gain the ability to match the hidden bit. State-sensitive execution has slipped into the interface. Where the abstract action already means a contingent motor program, compare its actual vectors instead. This result addresses policy transport and leaves the pointwise quotient intact.

## V3 · Exactly which distinctions must survive a self-edit?

After one common admissible edit, suppose the sensing substrate can generate a raw letter $z\in Z$. Each realized letter carries a nonempty possible post-state set $`B_z`$. These sets may overlap. Only the encoded label $h(z)$ reaches the acting observer. Fix future dynamics, remaining budget and deadline. Assume encoding itself has no other effects and that this label is the only new distinction retained. The continuation test $W$ of V1 applies at the next decision.

On the letters form a hypergraph whose edges are the inclusion-minimal nonempty $E\subseteq Z$ for which

```math
W\left(\bigcup_{z\in E} B_z\right)\quad\text{fails}.
```

**Theorem.** The edit with encoder $h$ admits a guaranteed continuation iff no edge has a constant label. When every partition of the raw alphabet is physically available at the same cost, the least report alphabet size is both

- the minimum number of colors avoiding a monochromatic edge, and
- the minimum number of winning letter sets needed to cover $Z$.

A losing singleton makes both minima infinite. Otherwise the fixed-length binary storage minimum is the ceiling of the base-two logarithm of that size, allowing zero bits for one label.

**Proof.** The observer must win on the union of supports within each label. Any losing union contains a minimal losing subfamily by finiteness, and any union containing one loses by V1. This proves the coloring condition. Color classes cover by winning sets. Conversely assign each letter to any one covering set containing it. Restriction preserves winning, so this assignment gives a valid coloring with no more labels. Fixed-length storage counts available codewords. ∎

For a real menu of filters, minimize only over realizable codes. The color count then supplies a lower bound. If writing changes the world, time, slack or meaning of a command, compute a fresh obstruction family for each edit. Do not supply the policy with $z$ as an unpriced side channel. An implementable sensor produces the distinction. The observer chooses at most a common legal configuration.

**Sharp family.** There are $n$ possible hidden indices. After the edit, the controller has $k$ adaptive equality queries of the form “is it $i$?” and must name the index. A support wins exactly when its size is at most $k+1$. Query all but one candidate to attain this bound. If more remain, the all-negative branch can remove at most $k$, leaving at least two. With one raw letter per index the edges are exactly the $(k+2)$-subsets. The minimum alphabet is $\lceil n/(k+1)\rceil$ by packing into blocks. For $n=3,k=1$, every pair wins and the triple loses. A partition isolating any one index suffices. No coarsest winning partition exists, since any common coarsening of all three such partitions merges the triple. This differs from preserving **all** future experiment traces in O-02.

**A ranking reversal.** With four indices and no query left, require just the answer “which half?” The cells $`\{0,1\},\{2,3\}`$ leave two unresolved pairs and win. The cells $`\{0,2\},\{1\},\{3\}`$ leave one unresolved pair and lose. They mix opposite obligations. These are incomparable partitions. A genuine refinement at equal cost and with fixed future dynamics cannot destroy a winning policy because the extra distinction can be ignored.

**A causal control.** In the three-index task the self-write spends a dedicated token to set a persistent filter flag in $G$. Its readout is the bit $[x=0]$. Waiting or changing only a gain leaves the report constant. All arms have the same separate allowance of one subsequent equality query. With accumulated structure, positive actual and perceived slack and the token, the edit wins. Suppressing certification in this model prevents exercise even at positive actual slack. Erasure removes the advantage when the output cannot be read again. An exogenous write of the same flag matches the report and success, so neither identifies a self-directed source. Allow an unknown polarity flip on the first bit and both labels can now carry **all three** indices. The omitted-polarity model certifies an unsafe policy. The calibrated and flipped outcomes are recorded separately in the witness.

## V4 · Consistency, continuation and incompatible futures

[Foundation §13.2–3](../../foundation/5_translations_open_problems_conclusion.md) assumes profile-preservation and agency in action-space. Let $C$ test a named encounter's frame-consistency condition (PtCns) and $E$ test a specified projected continuation of the maximally self-defined profile (PCE). This is a hard-constraint experiment on two proposed readings of preservation. Neither reading follows from the cogito. No priority ordering is implied. Keep the preservation ranking $\Pi$, integration $\rho$, observed continuation and the observer's projection distinct. Fix the reference profile and permitted revision rule beforehand so an edit cannot win simply by deleting the commitment being tested.

Separate winning certificates give only

```math
W_{C\cap E}(B)\ \Longrightarrow\ W_C(B)\ \text{and}\ W_E(B).
```

The converse can fail even when **each state admits both together**. In state 0 let consistency allow L or U and continuation allow R or U. In state 1 replace U in both sets by V. Constant L certifies consistency and constant R certifies continuation. Jointly only U in state 0 and V in state 1 work. With both states possible, a reliable bit repairs the failure. Now restrict continuation in state 0 to R alone. Even full observation fails there. The first case calls for a distinction. The second calls for a new lawful transition, a changed horizon or an explicit decision about the requirements. No amount of internal agreement resolves it.

For fixed thresholds on two ordered outcomes, run V1 at every pair and retain the undominated feasible pairs. On a finite model with finite outcome ranges this frontier exists whenever any pair is attainable, by ascent in a finite partial order. Opposite rankings of L and R in a one-state conflict select opposite results while respecting all strict joint improvements. Thus even a commitment to joint improvement leaves arbitration underdetermined. A hypothesis about which profile, forecast or priority changes across contexts needs independent evidence.

## V5 · The exact price of a late distinction

For a differentiable scenario $i$ with fixed observation tree, write $`x_{t+1}^i=F_t^i(x_t^i,u_t^i)`$, stage charge $`\ell_t^i`$ and terminal charge $g^i$. SUCC records the forward trajectory. FUCC transports a marginal charge back along the **same** state, law, and objective.

```math
\lambda_T^i=\nabla g^i,\qquad
\lambda_t^i=\nabla_x\ell_t^i+(D_x F_t^i)^*\lambda_{t+1}^i.
```

If all scenarios in a history cell $H$ share the control $`u_H`$ and have fixed weights $`p_i`$, then for total expected charge $J$,

```math
\nabla_{u_H}J=\sum_{i\in H}p_i
\left(\nabla_u\ell_t^i+(D_uF_t^i)^*\lambda_{t+1}^i\right).
```

Indeed, substitute $`\delta x_{t+1}=D_xF_t\delta x_t+D_uF_t\delta u_t`$ in the terminal variation, collect state coefficients backwards and sum the control coefficients sharing one variation. Initial states are fixed. CUCC requires that shared variation and the original marks. Separately optimizing each hidden scenario gives the controller information it lacks. With active guards, changing scenario weights or branching at a threshold these derivatives alone do not solve the problem. The costate carries sensitivity, with no physical signal from the future.

**A solved endpoint problem.** Use centered deviations $g,b$ on one non-core coordinate around $1/2$. Here $g$ is a writable coordinate of $G$ read directly as the target deviation. Start at zero. At each of three equal ticks let

```math
b_{t+1}=(1-\alpha)b_t+\alpha g_t,\qquad
g_{t+1}=g_t+u_t,\qquad
0<\alpha<1,\quad u_2=0.
```

This is the exact held-target relaxation with a write at the end of each tick. Set $c=2-\alpha$. By substitution $`b_3=\alpha(cu_0+u_1)`$. Require $`b_3=d_i`$ on each scenario. Assume a finite positive probability law, ample slack, and small enough displacements that the displayed solutions respect the profile and actuation bounds. Minimize $`J=\mathbb E[(u_0^2+u_1^2)/2]`$ in squared profile units. This is a chosen effort measure.

Let $m=\mathbb E[d]$, $v=\mathrm{Var}(d)$. When the target is disclosed **after** the first write and before the second, the unique optimal shared first write and minimum are

```math
u_0^*=\frac{cm}{\alpha(1+c^2)},\qquad
J_{\mathrm{late}}=\frac{1}{2\alpha^2}
\left(v+\frac{m^2}{1+c^2}\right).
```

**Proof.** The endpoint forces $`u_1^i=d_i/\alpha-cu_0`$. Substitute and complete the square. The excess charge at displacement $h$ from $`u_0^*`$ is $(1+c^2)h^2/2$. Early disclosure permits separate first writes, replacing $m$ by $`d_i`$ and conditional variance by zero on each scenario. Subtraction gives

```math
J_{\mathrm{late}}-J_{\mathrm{early}}
=\frac{c^2 v}{2\alpha^2(1+c^2)}.
```

If the first write sees a partial retained report, apply the same proof cell by cell. Replace $v$ in the gap by $\mathbb E[\mathrm{Var}(d\mid H)]$. Thus under **these** dynamics and this price, the squared projection residual of O-03 has an exact operational coefficient. An additional retained distinction reduces the charge by that coefficient times the squared innovation norm. If the distinction never arrives, two different required endpoints in a common final cell are infeasible. ∎

This is a global minimum in the specified feasible regime. Costly observations, another law, a moving information partition under the control, or clipping can change it. A mixed target with vanishing mean can make a strictly positive second-stage cost invisible to the mean first write.

## V6 · Which innovations arrive in time?

A distinction can arrive before a decision deadline and still arrive too late to use. The exact condition depends on its **direction** in the space of desired changes.

Fix a finite probability space with positive atom masses, nested information algebras $`\mathcal F_0,\ldots,\mathcal F_N`$ and conditional projections $`P_j`$. For this subsection fix the information tree independently of the subsequent controls. A discrete endogenous edit can select such a tree, with its own dynamics and charge, before this analysis. Do not differentiate through a change of tree.

Let $d$ be the required vector displacement after subtracting all uncontrolled endpoint contributions. At tick $t$, choose a real vector $`u_t`$ measurable with respect to $`\mathcal F_t`$. Its deterministic linear effect at the endpoint is $`B_t u_t`$. For instance, in a linear state recurrence $`B_t`$ includes every subsequent propagation matrix. Use deterministic symmetric positive definite price matrices $`R_t`$ in common effort units, unrelated to the identity reading $R(G)$. With no additional inequalities, demand

```math
\sum_{t=0}^N B_tu_t=d,\qquad
J=\frac12\sum_{t=0}^N\mathbb E[u_t^\top R_tu_t].
```

Write $`d_0=P_0d`$ and $`d_j=(P_j-P_{j-1})d`$ for later packets. Define the remaining controllability Gramian

```math
L_j=\sum_{t=j}^N B_t R_t^{-1}B_t^\top.
```

**Theorem.** Exact control is possible iff $`P_Nd=d`$ and every $`d_j`$ lies in $`\mathrm{im}(L_j)`$ on every atom. In that case the unique minimum and realizing controls are

```math
\begin{aligned}
J_*&=\frac12\sum_{j=0}^N\mathbb E[d_j^\top L_j^+d_j],\\
u_t^*&=R_t^{-1}B_t^\top\sum_{j=0}^t L_j^+d_j .
\end{aligned}
```

The plus denotes inversion on the range and zero on its orthogonal complement. **Check the range first.** A missing direction would otherwise be priced at zero.

**Proof.** Decompose each adapted $`u_t`$ into its orthogonal packets $`u_{tj}`$ up to $j=t$. Deterministic matrices commute with componentwise conditional expectation. Thus the endpoint is $`\mathcal F_N`$-measurable and each packet separately owes $`\sum_{t\ge j}B_tu_{tj}=d_j`$. Distinct packets incur no cross charge by orthogonality. Now $`\ker L_j`$ is the common kernel of $`B_t^\top`$ for $t\ge j$, since its quadratic form is a sum of squared norms in positive metrics. Orthogonal complementation identifies the range with the sum of remaining input images. This proves necessity.

For a feasible packet put $`q_j=L_j^+d_j`$ and $`u_{tj}^*=R_t^{-1}B_t^\top q_j`$. These lie in the correct packet space since all matrices are deterministic. They realize $`L_j q_j=d_j`$. Any other solution differs by $`v_{tj}`$ with $`\sum_{t\ge j}B_t v_{tj}=0`$. The cross charge vanishes pointwise by pairing this equality with $`q_j`$. The remaining excess is the sum of positive quadratic charges of the differences, proving uniqueness. Substitution gives the stated minimum. ∎

**A precise price for delay.** Suppose one packet $r$ is a distinction between nested information levels, available at $j$ in one schedule and $j+1$ in the other. Keep all other packet subspaces and the actuator schedule fixed. If $r$ is feasible at both times, the increase is

```math
\frac12\mathbb E[r^\top(L_{j+1}^+-L_j^+)r]\ \ge\ 0.
```

The sign follows by allowing the earlier solution to wait, even when the two ranges differ. Strict loss of reach occurs when an originally feasible packet leaves the remaining range. V5 is the scalar case with endpoint coefficients $\alpha c,\alpha$ and unit prices.

**Falsifier for a purely epistemic horizon.** Let the first input move only the horizontal coordinate and the second only the vertical one. The observer first sees a fair sign at the second tick. Both signed unit targets, horizontal and vertical, carry the same squared innovation and are then known exactly. The vertical target costs $1/2$. The horizontal one is impossible. Both are individually reachable if the sign is disclosed initially. A visible future, a reachable future with advance knowledge and a future controllable from inside the actual history are different propositions.

## Evidence, provenance and next tests

Run from the repository root with `python3 -I research/principia_observatoris/voluntas.py`. Python 3.9+ standard library. The script prints the individual edit outcomes, source mutation, counts and exact checks. It raises on disagreement, including under optimized Python.

| Claim | Disposition and acceptance test |
| --- | --- |
| V1 | Disclosed by induction under augmented-state sufficiency, full successor coverage and perfect recall. The erased-bit example refutes unrestricted transfer to forgetting. |
| V2 | Disclosed under the named execution interface. Exhaust the four binary pairs of statewise permutations. The two twisted pairs fail the vector test. |
| V3 | Disclosed by downward closure and coloring. Observed 27,783 code tests, 13,716 viable. Compare minimal losing subsets with success masks built by composing complete decision trees. Any unequal verdict fails. |
| V3 holdout | Observed 1,652 nonempty supports at sizes 5, 7 and 8 with zero to three queries. Both routes match the sharp bound. They share the task specification. |
| V3 source | Refuted that success identifies self-direction. The external write matches. The calibrated policy guesses 0, 1, 2 in order and 2, 0, 0 after the unmodeled flip. |
| V4 | Disclosed counterexamples to independent composition and repair by information alone. Human arbitration remains UNVERIFIED. |
| V5 | Disclosed in the affine regime. Observed exact rollouts for 81 rational laws and 243 nonzero perturbations. The proof supplies the general statement. |
| V6 | Disclosed under fixed information and deterministic linear effects. Packet prices and a direct constrained solve agree on 1,152 systems, including 565 feasible and 587 infeasible. |
| Human mechanism | Conjectured application only. With just the filter report and task success the source stays Dark. The token spends differ and an authenticated budget record can split the arms. A separately authorized intervention or authenticated process trace would be needed to distinguish them. |

The code tests all $7^3$ nonempty support tables on three raw letters over three states, all $3^3$ ternary encodings and query budgets 0, 1, 2. The vectors of counts for minimum labels one, two, three and impossible are respectively $(3,18,6,316)$, $(78,132,6,127)$ and $(343,0,0,0)$. The two computations use different algorithms on the same synthetic assumptions. No blind replication is claimed.

For V6 the witness uses four worlds of masses $1,2,3,4$ divided by ten, three observation trees, six target arrays and all 64 three-tick sequences of horizontal, vertical, signed diagonal and zero input vectors. One implementation computes conditional means and solves the two-coordinate packet equations. The other introduces one control per observed history cell and solves the entire stationarity and endpoint system by rational elimination, including redundant constraints. In the latter representation feasibility implies existence of multipliers since the minimum's gradient annihilates the constraint nullspace. These are finite calculations under the same input contracts.

**Lineage.** This chapter develops the author's question of [steerable commitment](../geometry_of_actualization_2026-09-07/AGENCY_AND_STEERABLE_COMMITMENT.md), the [traversability constraints](../geometry_of_actualization_2026-09-07/TRAVERSABILITY_FORMALISM_AND_PROBES.md), [Specific Coherent Agency](../specific_coherent_agency_2026-09-18/FORMALISM_AND_BENCHMARKS.md) and the [programmable controller proposal](../programmable_agency_control_2026-12-01.md). The assistant-derived models and proofs extend [SUCC’s intervention rule](https://github.com/femboy2112/SUCC/blob/4f36fefefd779962d8dd1f76a36e103bd8972408/docs/CUCC.md) and the separation of query cost from endpoint action in [ACTIONIS AC-02 and AC-05](https://github.com/femboy2112/SUCC/blob/2b4c3c8f533449f3816327ef8654efa971f0da4f/research/2026-12-12/principia_actionis/README.md). No arithmetic or physical hypothesis is required.

**Prior mathematics.** [Chatterjee, Doyen, Henzinger and Raskin](https://arxiv.org/abs/0706.2619) develop observation-based games and antichain algorithms for much broader objectives. V1 uses the elementary safety specialization. [Tomar, Rungger and Zamani](https://arxiv.org/abs/1706.05242) study feedback rates for invariance under uncertainty. V3 prices one retained report at a fixed decision epoch. [Basu, Seo and Varshney](https://arxiv.org/abs/1910.08276) use hypergraphs for function computation with distortion. Here the forbidden sets are derived from future policy failure. [Baggio, Katewa and Pasqualetti](https://arxiv.org/abs/1902.02228) discuss the classical linear minimum-energy problem and its data-driven solution. V5 assumes known dynamics and ties controls across indistinguishable scenarios. A close precedent for V6 is [Dokuchaev’s optimal replication problem](https://arxiv.org/abs/1208.1331), which asks for a minimum-norm adapted process whose ordinary integral matches a Wiener-generated target. The proof here covers a finite observation tree, including loss of actuator rank. These are applications and a synthesis with local derivations. Scholarly priority is unverified.

**Next discriminator.** Give the observer an explicitly bounded journal and two edit opportunities with coupled calibration drift. Exhaust all implementable finite controllers against V1's perfect-recall upper bound, charging observation time and storage in both arms. A persistent gap identifies a memory or implementation obstruction. If a matched automatic policy succeeds, retract any claim that a reflexive episode was necessary. Keep contact, truth-indistinguishability, source adequacy, identity coupling, probe availability and realized action as separate records.
