# When did I need to know?

**Research synthesis D1–D3.** Someone asks for a change. You understand it by the end of the conversation. The other person is still angry because they needed an answer *while they could do something about it*. What would count as an explanation of that mismatch? We isolate one possibility. The part that arrived late might be precisely the part that could no longer be changed.

Take two choices about a shared event. The venue must be booked now. The wording on the invitation can change tomorrow. A message that resolves only the wording can be perfectly informative and practically useless for the first decision. Likewise, “I told you in time” does not settle whether the listener received the distinction the decision required. Compare [the everyday account](../../docs/observer-in-practice.md).

## D1 · The least information required at each deadline

Use [V6](VOLUNTAS.md) on a finite full-support set of worlds $\Omega$. The information available at each tick is a fixed nested partition, including what the observer remembers. Controls are unconstrained real vectors, chosen after the current report. The objective is the **exact** known-form world-dependent displacement $d(\omega)$ at the endpoint, achieved by a sum of deterministic linear input effects $`B_tu_t`$, for $t=0,\ldots,N$. There is no hidden new sensor in the response. Assume deterministic positive definite cost matrices. Define

```math
U_t=\sum_{s=t}^N\mathrm{im}\,B_s,\quad U_{N+1}=\{0\},
\qquad H_t(\omega)=\Pi_{U_{t+1}^{\perp}}d(\omega).
```

Here the sum is a subspace sum and $\Pi$ is Euclidean orthogonal projection. $`U_t`$ is the image of V6's remaining Gramian $`L_t`$ since the nullspace of its nonnegative quadratic form is precisely the intersection of the kernels of $`B_s^\top`$ for $s\ge t$.

**Theorem.** An adapted exact plan exists iff every $d(\omega)$ lies in $`U_0`$ and each report history through time $t$ determines $`H_t`$. In particular the partitions by $`H_t`$ are nested and constitute the unique coarsest sufficient filtration on this support whenever the initial range condition holds. Equivalently, for each pair of worlds their first required separation is the first tick $t$ at which

```math
d(\omega)-d(\omega')\notin U_{t+1}.
```

Pairs with the same displacement need never split. This least history is an information requirement. Access to it is a separate [carrier and source problem](CARRIER.md).

**Necessity.** The entire sum lies in $`U_0`$. Two equal histories through $t$ imply identical past and current controls, so every remaining difference must be supplied by $`U_{t+1}`$. This is exactly equality of the projected targets.

**Sufficiency, by construction.** Begin with zero accumulated effect. Before tick $t$ maintain a residual $`r_t=d-\sum_{s<t}B_su_s`$ in $`U_t`$. Its component orthogonal to $`U_{t+1}`$ is known because $`H_t`$ and the past controls are known. Since $`U_t=\mathrm{im}\,B_t+U_{t+1}`$, a fixed right inverse on the image of $`\Pi_{U_{t+1}^{\perp}}B_t`$ supplies a current control matching that component. Now $`r_{t+1}\in U_{t+1}`$, and the last residual is zero. Projection onto an earlier required subspace factors through every later one by nesting. Thus the required reports themselves are an admissible filtration abstractly, and necessity forces any other sufficient filtration to refine it. This proves minimality without presupposing a scalar cost.

**Distinction from V6.** The least filtration can be expensive. For two unit-price scalar inputs adding to a fair sign learned at the final tick, only the last input can respond, so the minimum expected half squared cost is $1/2$. If the sign arrives one tick earlier, the inputs can split it and cost $1/4$. Both filtrations are viable. By contrast a needed direction lost before the sign arrives gives impossibility. The [Haar ledger](VERITAS.md) alone cannot decide either case.

**Coupling to VIII.** In the two-tick example $d=(y,c)$, the first actuator moves horizontally and the second vertically. Reveal everything at tick one. At tick zero the required report is exactly $y$. Under full support neither the serial number, $c$ alone nor the masked reading $r=y\oplus c$ alone suffices. A calibrated pair $(r,c)$ does. If the [testbed](TESTBED.md) supplies the only predecision channel, the best probability of securing that certificate in $L$ preparatory units is V8.1's $`1-p^{\max(0,L-d_{\mathrm{practice}}-3)}`$ under its independence and authorization assumptions. This is certificate probability, not optimal expected success under guessing. A common outage defeats the independent-retry law.

## D2 · Why a channel of the right total size can still fail

Suppose a single sender sees the world at the outset and can send one noiseless symbol from an alphabet of size $`m_t\ge1`$ just before action $t$. No other inputs inform the receiver. The sender is permitted to distinguish all worlds, both parties keep the transcript, the whole code is fixed in advance and no channel depends on a control. Use the tree of nonempty $`H_t`$ cells, retaining repeated levels, with the whole support as parent at level $-1$.

For each final cell set $`b_N(C)=1`$. Proceed up the tree by

```math
b_t(C)=\left\lceil
\frac{\sum_{D\text{ child of }C}b_{t+1}(D)}{m_{t+1}}
\right\rceil .
```

**Theorem.** Under D1's initial range condition the channel permits exact control iff $`\sum_{C\text{ at }0}b_0(C)\le m_0`$.

**Proof.** By D1, words through a given level used by distinct cells there must be disjoint. Each nonempty final cell uses at least one word. A prefix through $t$ has at most $`m_{t+1}`$ one-step extensions. Backward counting therefore forces at least $`b_t(C)`$ prefixes for each cell. Conversely assign disjoint first symbols to the required slots of the initial cells. For each parent distribute its children's required slots injectively among the extensions of its slots, possible by the displayed inequality. Continue down. Each world sends the word assigned to its final cell. Every prefix decodes its required cell and D1 supplies the controls. This proves both directions. Extra capacity may encode part of a later distinction early. A disclosure restriction can forbid precisely that step.

**Counterexample to counting alone.** There are two venue classes. The first has three possible wording requests, the second just one. With two symbols at each of two ticks the cumulative capacities are two and four, equal to the numbers of required cells. But the first class needs two prefixes and the second needs one. The first alphabet is short by one. Redistribute the four requests two and two and feasibility returns, with no change to either cumulative count. Both trees are realized by horizontal then vertical actuators, with class and within-class index as target coordinates.

## D3 · A genuinely finite sender

If the sender learns only $`H_t`$ at time $t$ and retains all earlier cells, anticipation is impossible. With deterministic encoding each cell has just one available prefix by nesting. Exact communication now requires and suffices that every parent has at most $`m_t`$ children at tick $t$, including the root. Distinct children must split immediately and a local enumeration achieves this. The three-and-one example with alphabets three then two separates the regimes. A fully informed sender can use an extra early symbol. A sender learning the second distinction tomorrow cannot.

These results combine [effect pullback](VERITAS.md), [controllability](VOLUNTAS.md) and [zero-error communication](FRAMES.md). D2 uses elementary tree packing. With side information, conflicting goals, noisy signals, constrained inputs, endogenous information, or a right to withhold, its sufficiency proof can fail. Under constraints two worlds can separately reach the endpoint with no common admissible first move. Use the information-state recursion of V1. No theorem turns communication capacity into consent.

**Ledger.** D1–D3 are Disclosed in the displayed model. [deadlines.py](deadlines.py) tests D1 against full simultaneous constraints. [packing.py](packing.py) tests D2–D3 against explicit encoders and includes the capacity-preserving mutation. The cumulative-count rule is Refuted. Explaining any particular interpersonal conflict by a missed deadline remains Conjectured. A next test is to permit a costly, consented deferral that reopens one actuator, then compare it with an equally costly extra message that leaves the deadline fixed.
