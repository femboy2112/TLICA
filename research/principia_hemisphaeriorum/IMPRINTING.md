# Principia Imprinting · When a temporary role can outlast its reward

[Research dossier](README.md) · [Smooth allocation dynamics](BIFURCATIO.md) · [Exact witnesses](imprinting.py)

Suppose a team pays one member to audit the sequence of actions behind a decision. Others start bringing that person every chronology question. The bonus ends. The work may continue because the team has changed what the auditor encounters. It could also continue through habit, private preference, new skill or an unrecorded obligation. A photograph of the team cannot decide among these histories.

This chapter gives one mechanism with a sharp prediction. **A level of social support that maintains a role already in use can fail to initiate it, even with unlimited repetitions.** At the boundary, a distinction between finite and limiting observations matters. All laws below are research choices. Nothing here identifies a human's private graph.

## IM1 · One slow write, two distinct readings

Follow the [marked carrier](../principia_observatoris/CARRIER.md) and adopt [File 3, §§8.4, 8.7, 8.9–8.11](../../foundation/3_formal_apparatus.md), including Posit G, conditionally. Index people by $`i`$ and ticks by $`t`$. Use $`m`$ for task allocation, $`b`$ for the feedback coefficient of the smooth model and $`z`$ for the **centered fast baseline**. An outside model supplies each person's history, context and available actions. No inside policy may read an inaccessible outside variable.

For one person fix a mode, root and two historically marked non-core contents. Their only incoming edges are distinct direct root edges. Use a signed chart $`g`$ of slow structure $`G`$ on $`[-1,1]`$ with

```math
C_\pm=w_\pm=\frac{1\pm g}{2},\qquad
\rho_\pm=\frac{C_\pm}{1+C_\pm},\qquad
f_\pm=\frac{2\pm g}{4},\qquad
B_\pm=\frac{2\pm z}{4}.
```

The sole edge to each terminal realizes its max-flow. $`B`$ is the actual baseline profile. All three profiles equal one at the root. This chart deliberately distinguishes capacities $`w_\pm`$ from the allocation weights $`w_S,w_F`$. An orientation can change in one task while the edges stay fixed. Here the contrast $`\rho_+-\rho_-=4g/(9-g^2)`$ strictly increases with $`g`$. Thus persistence in this chart really does change a measured identity contrast. An arbitrary hidden variable need not do so.

Let $`x`$ in $`[-1,1]`$ be the signed **write target** extracted from marked contact, or from an executed self-write, and $`0<d<1`$ the learned fraction. A focus-driven event can implement this rule when the declared focus and source-contact maps supply the coefficients

```math
\alpha_\pm=d(1\pm x)/2,\qquad \beta_\pm=d(1\mp x)/2.
```

Apply the two edge events with the same frozen input. Expanding the §8.4 update gives $`w_\pm'=(1-d)w_\pm+\alpha_\pm`$ within bounds. For [ambient imprinting](../trust_kappa_rho_phi_2026-11-12/IMPRINTING_AND_SOCIAL_SCAFFOLDING.md) we separately posit the same net update without requiring attention to the association. No foundation rate follows. Hold the old target for one interval of length $`\Delta t`$, then write. The sampled equations are

```math
g'=(1-d)g+d x,\qquad
z'=r z+(1-r)g,\qquad r=e^{-\gamma\Delta t},\quad \gamma>0.
```

Both intervals are invariant by convexity. Small $`d`$ relative to $`1-r`$ gives a slow write and fast tracking. The second law follows by integrating the foundation relaxation. Changing only $`\rho`$ leaves it unchanged at fixed $`f,\gamma`$. A change in the target moves the baseline. A change in weights alone can still reveal a previously invisible mismatch, as in [Identitas I3](../principia_observatoris/IDENTITAS.md). For example $`g=-1`$ makes $`\rho_+=0`$, so the existing error on that coordinate contributes zero to the weighted sum. A positive write away from this endpoint can expose it.

**Memory and counterexample.** Iterating the first equation gives

```math
g_T=(1-d)^Tg_0+d\sum_{t=0}^{T-1}(1-d)^{T-1-t}x_t.
```

This is also the backward query on the history. At a fixed endpoint the coefficient of each past target is its displayed weight, holding the other targets fixed. Closed-loop effects require propagating their changes too. With $`d=1/4`$, $`r=1/8`$ and initial zeros, one tick at $`x=0`$ or $`1`$ leaves the same $`z=0`$ and the same silent action under the threshold $`1/2`$ below. Two more common unit inputs produce $`7/16`$ versus $`37/64`$. Only the second crosses. Deleting $`g`$ on agreement of baseline and current action fails the [future-safe test](../principia_observatoris/CARRIER.md). If subsequent $`x`$ is always zero and $`d`$ fixed positive, every trace fades. If $`d`$ is allowed to vanish, even passive retention can imitate reinforcement. For a sequence of rates the surviving initial coefficient is the product of $`1-d_t`$.

## From encounters to a population

For each tick distinguish the following operations.

1. Contact brings raw events with source, time and local basis. Preserve those marks, including missing sources. A local allocation $`m_i`$ can depend on prior writes, role, context, incentives and observed history. In the smooth chapter taking $`x_i=m_i`$ gives its slow equation in the small-step limit with $`d=\varepsilon\Delta t`$ and continuous $`m_i`$. The threshold model below changes the response law.
2. A policy produces an attempted action. Rights, costs and institutions determine the realized action $`y_i`$. An institution may pay for an audit, forbid an edit or redirect the next request to a specialist. Reported belief, expressed affect and scored ability on separate forced tasks are distinct records. Any can remain unchanged when $`y_i`$ changes.
3. A response network returns new contact to each observer. In the simplest case the signed target for the end-of-tick write is $`x_i=\sum_j W_{ij}y_j`$. Rows receive, columns send, weights are nonnegative and row sums at most one. Unused mass has target zero. Self-edges represent self-returning traces. All messages here arrive by the write. Unknown transport, vetoes or longer delays need additional states. Keep action and receipt apart.
4. Recompute the two profiles from the written $`g_i`$. Iterate. Ambient acquisition can precede any explicit verification. The contact measure $`\kappa`$ does not equal $`x`$ or $`d`$. Preserve source adequacy $`\sigma`$, identity $`\rho`$, phenomenal availability, probe weighting $`\mu`$, toolkit closure and pathway-dependent $`\phi`$ independently. Even perfect imitation can propagate error.

An initial endowment may affect feasible skills or rates. Early development enters through earlier writes, cultural transmission through the contact map, strategic adjustment through the current policy, social expectations through predicted responses, and institutional constraint through legal actions and realized routing. Even if a first observation gave $`g_1`$ exactly, initial $`g_0=1/4`$ with $`x_0=0`$ and initial zero with $`x_0=3/4`$ both give $`3/16`$ at $`d=1/4`$. The same future then conceals the difference. An initial condition cannot assign an innate cause.

## IM2 · How an allocation can support its own return

As a deliberately sharp alternative to smooth response, set $`m_i=g_i`$ in the unconstrained task and make realized action $`y_i`$ equal $`+1`$ for $`g_i\ge\theta_i`$, $`-1`$ for $`g_i\le-\theta_i`$, and zero in between. Each $`0<\theta_i<1`$ is a **role action** threshold. It says nothing about developmental onset of Mode B. In this specialization the substrate implements the response automatically. The person need not observe the chart. The orientation still leaves both tasks feasible under reassignment.

**Pulse test.** Starting at zero, $`T`$ ticks of a constant imposed positive target $`u`$ give $`u[1-(1-d)^T]`$. A finite crossing exists exactly when $`u>\theta`$. For an isolated positive return of strength $`p`$ after withdrawal, persistent activity requires and suffices that the pulse crossed and $`p\ge\theta`$. Indeed, from below threshold all subsequent writes vanish in that case of no activity. From above, a return at least at threshold preserves the interval by convexity. A smaller return forces exit in finite time by convergence to $`p`$ if activity were maintained. The bound concerns a change in the **write** during the temporary role. Compliance that only changes public output while leaving the target at zero produces no such effect.

**Signed invariant cells.** Fix an action pattern $`s`$ with entries $`0,\pm1`$. Write $`v=Ws`$. Its whole action cell is forward invariant exactly when

```math
s_i v_i\ge\theta_i\quad(s_i\ne0),\qquad
|v_i|\le\theta_i\quad(s_i=0).
```

While in this cell, every $`g_i`$ approaches $`v_i`$ by a strict convex update. These inequalities suffice, including equality for an inactive coordinate because its old value has positive weight. If one fails, convergence to an exterior point contradicts staying forever. A fixed point in the cell requires **strict** inequality on inactive coordinates. A trajectory can have a constant action label and converge to a point carrying another label. Two communities with equal internal return $`p`$ and cross-return $`q`$ can sustain opposite labels exactly when $`p-q\ge\theta`$ for common threshold and $`p+q\le1`$. Same-sign maintenance only needs $`p+q\ge\theta`$. Role separation here can arise without any opposed proposition.

**Recruitment theorem.** Restrict to nonnegative initial states and fixed $`0<d_i<1`$. Let $`A`$ consist of the initially active people, and put $`W_i(U)=\sum_{j\in U}W_{ij}`$. Suppose $`W_i(A)\ge\theta_i`$ on $`A`$. Starting with $`A`$, repeatedly adjoin every $`i`$ with $`W_i(A)>\theta_i`$, using the enlarged set each round. The resulting least closed superset is exactly the eventual active set.

**Proof.** The original members stay active by the lower bound on their return. Each strict addition crosses in finite time under at least its indicated constant input and stays active. Induct over the finite rounds. Outside the final set inputs never exceed threshold while only members act. Strict convexity keeps every outsider strictly below at every finite tick. This also proves no earlier activation outside that set. Without initial support transient activity can vanish before it recruits anyone. The equality result can fail for a full replacement $`d_i=1`$.

## IM3 · A precise obstruction to undo

Start all active and positive. A fixed consenting set $`D`$ can continuously replace its own net targets by zero. Other targets still follow the network. This is a strong intervention assumption. It neutralizes writes, leaving current expression and existing structure free to evolve. Call a nonempty group $`U`$ supporting if $`W_i(U)\ge\theta_i`$ for every member.

**Theorem.** A finite duration of this intervention after which everyone stays inactive exists exactly when $`D`$ intersects every supporting group. More generally, under continued intervention the eventual active set is the union of all supporting groups disjoint from $`D`$.

**Proof.** Each such group sustains itself. Begin with all nodes and delete the members of $`D`$, then repeatedly delete any member receiving less than its threshold from the remaining set. The first deletions eventually fall below threshold because their targets are zero. After each earlier layer has gone silent permanently, a deleted member has a strict upper bound below threshold on all future inputs. It too falls silent permanently. The procedure stops in a finite population. The remainder is empty or supports itself, and no disjoint supporting group could have been deleted. When all are silent, releasing the intervention leaves all inputs zero. Conversely a surviving group also persists after release. This proves both directions.

Thus the smallest set in this fixed protocol is a minimum hitting set. The theorem does not optimize adaptive timing, cost, availability or rights. Under the [Voluntas gate](../principia_observatoris/VOLUNTAS.md) count a self-write only with actual positive slack, effective capacity, authorization and realized firing. The mechanism can exist without that event. A finite stopping time computed from inaccessible states is no implementable policy unless an admissible clock bound or receipt is available. For a unit self-loop at $`d=1/4`$, $`\theta=1/2`$, $`g_0=1`$, two neutral ticks leave $`9/16`$ and activity returns toward one. Three leave $`27/64`$ and activity decays. An automatic change in routing can impose the same target sequence. Classifying the cause as self-direction requires separate evidence. Nor does silence establish reconciliation or improved accuracy.

For prior art compare [Morris (2000), Contagion](https://doi.org/10.1111/1467-937X.00121) on cohesive groups in strategic local interaction and [Watts (2002)](https://pmc.ncbi.nlm.nih.gov/articles/PMC122850/) on threshold cascades in random networks. The present proofs use finite directed weights, leaky writes and explicit release. Importing a cascade result alone would miss the boundary distinction. No priority claim.

## IM4 · What susceptibility can and cannot select

Take the uncoupled frozen-background [TLICA–HIGGS response](../tlica_higgs_phenomenological_mass_2026-10-21/FORMALISM.md), stipulating its slow scalar equals $`g`$ here. At static equilibrium with stiffness $`K=k_0^2+\ell^2g^2>0`$ a drive $`J_r`$ gives $`q=J_r/K`$. This response is blind to the sign of the imprint. At opposite orientations susceptibility can match exactly. Neither stiffness nor damping writes the graph without an additional path.

**Conditional counterexample to steady persistence.** Replace the static action threshold in a unit self-loop with an action requiring both $`g\ge1/3`$ and $`q\ge4/5`$, using $`k_0=\ell=J_r=1`$ and $`d=1/4`$. Assume the equilibrium response is read each tick. Then

```math
\frac37\ \longrightarrow\ \frac47\ \longrightarrow\ \frac37.
```

The responses are $`49/58`$ and $`49/65`$, so the targets are one and zero. Both switching tests have strict margins and the two-step slope is $`9/16`$ locally, hence the cycle attracts a neighborhood. Remove the response gate and both points instead move toward one. A changing sensitivity can destabilize a persistent role **if it controls the action that regenerates the contact**. Finite response speed requires retaining response and velocity. No such coupling is established in people.

## Discriminating probes and receipt

Run `python3 -I -B research/principia_hemisphaeriorum/imprinting.py`. All numbers in the checks are integers or rationals.

- IM1 compares 729 signed histories with the closed sum and separately records the hidden-state example.
- IM2 crosses pulse orientation, two or three ticks and retention or removal of the first source column without renormalizing. It keeps raw and sign-aligned action changes. At three ticks with full routing, roles 1, 2, 3 activate at release times 0, 4, 8. Role 4 approaches threshold from below. Removing the first source eliminates the sustained result in either orientation.
- IM2–IM3 compare direct integer dynamics with enumeration of closed and supporting sets on all 343 three-node matrices having entries zero or one half and row sums at most one. Rate is one quarter and threshold one half. Every strict crossing input here is one or zero, so three ticks suffice per layer and nine cover all layers. Across 1,525 supported starts and 2,744 neutralization cases, changing recruitment to weak or maintenance to strict would disagree in 597 and 1,485 cases respectively. A second complete design crosses slack, effective capacity, request and duration in the one-node example. Its conditional gate is deterministic.
- IM4 checks the rational orbit. The proofs cover the stated models. The enumerations are regression tests and share the constructed premises.

**Human hypothesis still open.** In a voluntary longitudinal task, vary temporary incentives and subsequent independent routing separately within person. Track raw exposure, allocations, permitted action, transfer to new tasks, delayed private reports and performance under equally available forced tasks. Predeclare return strengths on both sides of a calibrated interval and test predictions in withheld groups. Equal durable carryover with verified removal of the relevant returns challenges the fixed positive leak model. Instant symmetric adoption and loss challenges its threshold lag. Ongoing concealed incentives, unmeasured contacts, near-zero plasticity or poorly calibrated thresholds leave the source unresolved. Exact equality cannot be certified from rounded human measurements. Ordinary social reinforcement can reproduce these laws without a SUCC/FUCC distinction. The extra hypothesis must earn predictive discrimination on independently typed tasks.
