# Principia Societatis · Who can still act on the connection?

[Volume](README.md) · [When does a split help?](BRIDGE.md) · [Finite checks](societas.py)

A team can divide its work so well that two people each have a correct account, every observation has been made, and the team is guaranteed to miss a target in some circumstances. A change in who can use **one relation before a deadline** can even change the incentives that made the two roles distinct. Here are conditions under which that happens, and a way for the proposed explanation to lose.

## The institutional object

Use [C1–C3](../principia_observatoris/CARRIER.md) for each actual observer, with private histories, both kinds of processing available in principle, different authorized probes, costs, budgets and consequences for using them. A role fixes a menu for an episode. No assignment changes the person's underlying capacity by definition. SUCC follows acquisitions, handoffs and effects forward. FUCC can pull a proposed consequence test back along those paths or list possible antecedents under a declared relation. The report that a consequence matters, its prediction and its occurrence have distinct marks.

Adopt the [institutional realization manuscript, §§4–9](../distributed_institutional_realization_2026-09-15/MANUSCRIPT_DRAFT_V0_2_0.md). The microstate consists of indexed agents, typed relations and artifacts. The incoming situation stays external. Include clocks, rights of refusal, communication, actions, costs and correction trials in the response signature whenever the task asks about them. Equal signatures on the whole declared domain give the same institutional class. Adding an earlier deadline or a newly authorized appeal can split a class. Equal output on yesterday's requests proves much less.

For this chapter a **collective CUCC realization** of a task consists of a witnessed same-event support, specified transports from local reports, a lawful distributed protocol and its matched readout or action against that task. Distinguish the protocol from a traversed instance. The protocol says what can happen. Its realized trace records who observed, who could withhold, what was sent, when it arrived, which effect occurred and how it was checked. An auditor's full table grants nobody in the system a copy. Errors, missing marks and unmapped sources remain visible. Exact action, exact reconstruction and a guaranteed future correction are three different requirements. This construction confers no phenomenal subject on the institution.

## S1 · Which parts of a task can a team supply?

Take a finite set of marked worlds with positive weights summing to one and a vector target $d(w)$. At each role and decision time $j$ the participant can use exactly a fixed report $`r_j(w)`$, comprising the permitted retained history to that point. They choose an unrestricted real vector $`u_j(r_j)`$ with deterministic endpoint effect $`B_j u_j`$. Effects add. A prohibited direction has no control column. Reports and permitted action spaces are fixed in advance, independent of chosen controls. Actions cannot signal. All participants know the model and minimize the same expected squared endpoint error.

An exact policy exists iff every vector test $v(w)$ satisfying

```math
\sum_{w:r_j(w)=z} p(w) B_j^\top v(w)=0
\quad\text{for all }j,z
```

also satisfies $\mathbb E[v^\top d]=0$. Indeed these are precisely the tests orthogonal to every column of the team policy matrix, one column per role, time, report and scalar control. The column space equals its double orthogonal complement in finite dimension. The best squared error is the squared norm of the projection onto these tests. For two scalar contributions this is the weighted version of the incidence nullspace in [O-04](../principia_observatoris_cucc_2026-12-14/FORMALISM.md) after negating one side. [E1–E4](../principia_observatoris/COORDINATION.md) give **uniform** error and communication obstructions. Squared error prices different failures.

**Explicit interaction formula.** Let the marked worlds now be all independent fair signs $`w_1,\ldots,w_p`$ and let $`r_j`$ reveal precisely the coordinates in $`R_j`$. For each subset $A$ define

```math
\chi_A(w)=\prod_{i\in A} w_i,\qquad
d_A=\mathbb E[d\chi_A],\qquad
U_A=\sum_{j:A\subseteq R_j}\mathrm{im}\,B_j.
```

Empty product is one, empty subspace sum is zero. With Euclidean projection $\Pi$,

```math
\min_u \mathbb E\left\|d-\sum_j B_j u_j(r_j)\right\|^2
=\sum_A \|(I-\Pi_{U_A})d_A\|^2 .
```

**Proof.** Distinct sign products have zero inner product because at least one unmatched sign has zero mean. There are as many products as worlds. The products indexed by subsets of $`R_j`$ similarly span all local functions. Thus the team supplies precisely $`U_A`$ for coefficient $A$, independently across coefficients. Project each vector, realize the projections by summing preimages in the allowed controls, and apply orthogonality. This also proves the exact criterion $`d_A\in U_A`$ for every $A$.

Consequently a specialization improves action exactly when its total captured squared coefficient norm increases, for the same target, law, budget and loss. Each required subset can be treated as a hyperedge. Even complete coverage by the **union** of reports can leave every useful interaction uncovered at the decision points. For instance, give all three pairs of signs to three different workers. For target $`(w_1w_2w_3,w_1w_2w_3)`$ the loss is two. Give one worker all three signs after the first coordinate has been irrevocably set and let them control the second. Loss becomes one. Restore control of both and it becomes zero. This combines [Vt5](../principia_observatoris/VERITAS.md) with the actuator constraint in [D1](../principia_observatoris/DEADLINES.md).

The subset formula needs the product law and literal coordinate reports. For a coded message or incomplete support use the original policy matrix. With action-dependent disclosure or a binding capacity constraint, even the linear policy space can fail. An assigned action is legal only on its entire information set.

## S2 · A specialization reversal and the value of one message

Consider four independent, equally costly signs. The two $x$ reports encode results of forward event tests. The two $y$ reports encode results of reciprocal consequence tests. As a toy task, each product scores agreement of two signed checks as +1 and mismatch as −1. The team can supply two additive real contributions to

```math
d=a(x_1x_2+y_1y_2)+b(x_1y_1+x_2y_2).
```

These are synthetic reports drawn from a complete factorial design. The labels distinguish operations, with no inference that actual event and consequence reports are independent. Each person may read two signs. S1 gives the following exact losses.

| Two reports per person | Mean squared error |
| --- | --- |
| Specialize by operation, both x and both y respectively | $2b^2$ |
| Mix operations, first index and second index respectively | $2a^2$ |
| Mix operations, first x with second y and vice versa | $2(a^2+b^2)$ |

Thus specialization beats the best of these mixed assignments iff the magnitude of $a$ exceeds that of $b$. Interchange the weights to reverse the verdict. Mixed teams with identical allocation ratios can differ by the full cost of two interactions. No scalar orientation profile can recover which records met.

**Sharp one-bit repair.** With a noiseless message from the first specialist before the second acts, even allowing every deterministic binary encoder, the first loss drops exactly to $b^2$. The index-aligned mixed loss similarly drops to $a^2$. Two bits suffice for zero. For a nonzero missing weight, two bits are necessary for zero.

**Proof.** Write $X,Y$ for the two private sign pairs. The locally known terms can be supplied exactly. The remaining interaction has form $c X^\top Y$ with $c=b$ or $a$. For a fixed code $M(X)$, the second person can supply $c\mathbb E[X\mid M]^\top Y$. The residual is orthogonal to every first-side table by centering $Y$ and every second-side table by conditioning. Its squared norm is

```math
c^2\left(2-\mathbb E\|\mathbb E[X\mid M]\|^2\right).
```

For a nonconstant binary code the centered functions of the message span a single normalized direction $f$. The captured term is the sum of squared inner products of $f$ with the two orthonormal signs, at most one. Sending either sign attains it. A constant message captures zero. Zero error for nonzero $c$ requires recovering $X$ exactly, hence four messages. Equivalently for [E3](../principia_observatoris/COORDINATION.md), distinct rows cannot share a color since their difference depends on $Y$. This full-support example has pairwise conflicts. E3's sparse six-cycle shows why the general obstruction needs hyperedges of higher order.

## S3 · Can failure of collective closure select opposing roles?

Use S2 with a **restricted** menu. Each of two cohorts supplies a randomly matched worker. Either worker can choose the x role (sign +1) or the y role (sign −1). Roles are public before task execution. The actors have identical goals, know the task and use optimal tables for the realized roles and available messages. Role choice precedes the reports. Without a message, duplicating a role adds $a^2$ to the $2b^2$ loss of complementary roles.

Suppose an authorized outside service can publish the single signed comparison

```math
P=x_1x_2y_1y_2
```

in time with probability $q$, independent of reports and roles. The availability flag is known at action time. This is a separate service with access to the pairing, beyond the private budgets of S2. Price its use separately. With $P$ either worker recovers the other pair's product. The remaining cross terms are orthogonal to each local table even with $P$, since reversing both unobserved signs keeps the report and reverses the cross terms. So timely delivery eliminates **only** the duplication penalty. An independent sign from a different case has exactly the same marginal distribution and eliminates nothing. A late sign also eliminates nothing. The expected excess cost of duplicating a role is now

```math
D=(1-q)a^2.
```

**Conditional bifurcation.** Assume continuous population shares with role means $s,t$. An opportunity for revision replaces the role by a draw with probabilities proportional to the exponential of negative expected task loss times sensitivity $\lambda\ge 0$. Each cohort revises at unit rate. The loss difference between x and y is $Dt$ in the first cohort. Writing $K=\lambda a^2/2$ and $J=K(1-q)$, the deterministic share model is

```math
\dot s=-s-\tanh(Jt),\qquad
\dot t=-t-\tanh(Js).
```

These are means of binary assignments, or mean allocations if each paid read is one unit in its assigned direction. They do not measure individual identity. The matching structure and revision rule are additional assumptions.

Every equilibrium lies on $s=-t$. Otherwise $s+t$ and $\tanh(Js)+\tanh(Jt)$ have the same sign for positive $J$, contradicting stationarity. At $J=0$ the conclusion is immediate. The line is invariant, with $z=s=-t$ obeying

```math
\dot z=-z+\tanh(Jz)
=(J-1)z-J^3 z^3/3+O(z^5).
```

For $J\le1$ only zero survives. For $J>1$, strict concavity of the positive branch, slope $J$ at zero and value below one at one give exactly one positive fixed point and its negative. At either nonzero root the slope $J(1-z^2)$ is less than one by strict concavity. The two eigenvalues are $-1\pm J(1-z^2)$, proving local stability. Zero has a growing antisymmetric mode iff $J>1$. A population mean pooled equally across the two cohorts is zero on **both** polarized branches.

[B1–B2](BRIDGE.md) ask the converse question on another task. A more reliable channel can make splitting the checks more profitable if **different** roles need to pool their results. In S3 the extra bit helps **duplicate** roles recover a missing term. Comparing the thresholds requires measuring both channel reliabilities, and a separate transfer hypothesis about role preference across tasks.

**Finite qualification.** With $n$ workers in each cohort, revise one uniformly chosen worker at a time against the other cohort's empirical mean using the same logit rule. Let $H$ count same-role pairs among all $n^2$ possible matches. At finite sensitivity the unique stationary probability of each labeled assignment is proportional to

```math
\exp(-\lambda D H/n).
```

Indeed changing one role changes $DH/n$ by that worker's expected loss difference. The two-way update probability ratio is exactly the corresponding weight ratio, establishing detailed balance. Every assignment is reachable and self-loops have positive probability. Global sign reversal preserves the law. Both stationary means are zero. Since $H=n^2(1+st)/2$, pairing states with a flip of just the first cohort gives a strictly negative mean product for any positive $\lambda D$, even below the deterministic threshold. A negative correlation alone cannot diagnose a bifurcation. No infinite-population limit theorem is required for either statement.

**Discriminator.** Hold the case mix, incentives and alphabet fixed. Cross delivery time with actual versus independently resampled pairing. Increase $q$ through $1-2/(\lambda a^2)$ when $\lambda a^2>2$. Only the timely matched channel is predicted to remove the deterministic instability. Increasing the magnitude of $b$ raises total loss, yet leaves selection unchanged here. Affective response needs its own measurement. At $a=0$ role selection disappears despite a possibly large residual. A response to $b$ at fixed duplication penalty would challenge this model. A logit choice model given the same loss table predicts the same split. Evidence for an additional identity mechanism requires an independent persistence test after role and payoff equalization. This mechanism explains possible **role sorting**, with no implication of contempt, belief conflict or named cultural camps.

## S4 · Which future question can the institution still correct?

An archive must summarize three independent fair signs $X$ before learning which audit $i$ will be permitted. A later reviewer sees $i$, an independent fair sign $`Y_i`$ and the summary, and must estimate $`X_iY_i`$ under squared loss. There is no other record. Since multiplication by $`Y_i`$ is invertible, [C3](../principia_observatoris/CARRIER.md) requires exactly eight symbols for zero error over all three audits. A summary sufficient for one audit can be destructive for another. If future tools can compose, recompute the response quotient over their lawful closure.

With **one bit**, the three answers to “best” differ.

- Best uniform mean loss is $2/3$. The S2 orthogonality argument covers three signs. A named bit attains the bound while sacrificing the two other audits entirely.
- Best deterministic worst-audit loss is $3/4$. The majority sign attains it by giving conditional means of magnitude $1/2$ on every coordinate.
- With a shared draw independent of the data and an audit chosen before the draw, selecting one coordinate uniformly achieves worst expected loss $2/3$. The mean bound for each fixed draw proves optimality. The choice of coordinate is known to the reviewer. Charging for the shared draw or revealing it to the agenda setter before selection changes this contract.

**Deterministic lower bound.** A constant bit loses one. Let the smaller code cell $C$ have size $k$ between one and four. For coordinate $i$ write $`u_i=\sum_{x\in C}x_i`$. The explained squared norm is $`u_i^2/[k(8-k)]`$ by averaging both cell means. Some coordinate has absolute sum at most one third the sum of the three absolute values. Reflect signs to make all sums nonnegative. The sum of absolute values is then at most the sum of the largest $k$ vertex totals on the sign cube, namely 3, 4, 5 or 6 respectively. Squaring and dividing by $9k(8-k)$ gives at most $1/4$ in every case. Thus some audit loses at least $3/4$.

This is a concrete institutional choice. One retention rule minimizes typical error while a different rule protects the least served review. Neither choice determines who has authority to define the audits, what may be retained, or how to remedy an earlier loss.

## Evidence and prior work

**Disclosed** under the contracts above. These deductions use classical tools. See [O'Donnell, chapter 1](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf) on the sign basis, [Blume](https://doi.org/10.1006/game.1993.1023) on stochastic strategic revision and [Collet](https://arxiv.org/abs/1406.4044) on two-population mean-field dynamics. The specific connection here is the derivation of the role payoff from what the authorized protocol can jointly accomplish. Historical priority and explanatory gain over ordinary role incentives remain unverified.

**Observed in the finite model.** Run [societas.py](societas.py) with standard-library Python. Exact orthogonalization of report-indicator policy tables checks 64 report assignments and the two-direction deadline example independently of the sign expansion. It tests all 16 binary encoders on each of two assignments, all combinations of both roles, delivery time and same-case versus wrong-case source, with two weight ablations. Microscopic balance and grouped weights agree for two and four workers per cohort at $\exp(\lambda D/n)$ equal to one or two. At two, the respective mean products are $-15/41$ and $-85695/135809$. Direct cell estimation checks all 256 binary archives. Shared synthetic inputs limit independence. **UNVERIFIED** for human populations.
