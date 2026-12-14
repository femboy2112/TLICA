# When both people are trying

**Research synthesis E1–E4.** The [room and invitation](../../docs/observer-in-practice.md) could go wrong even after both people agree on a goal. What if each knows a different part of the situation and has to do their part before seeing what the other did? A joint solution written down by a third party who can see everything may give neither participant an executable rule.

## E1 · The smallest unavoidable error

Use a finite nonempty set of marked worlds. One observer sees $x$, the other $y$. Each world gives an edge $e=(x,y)$ in a bipartite multigraph with a required signed change $`d_e`$ in a shared scalar quantity. Parallel edges may have different targets. Both people know the task table, see their own report, have the same goal and can supply any real contribution in the chosen units. They agree on deterministic policies before seeing the reports. Neither sees the other's action before committing. No unpriced signal or jointly observable world index is available.

Write $a(x)$ and $b(y)$ for the two contributions. Use uniform error across possible worlds, independent of frequency. On a cycle $C$ take the sum of targets with alternating signs, denoted by $S(C)$. Reversing the convention may flip the sign. Two distinct parallel edges form a cycle of length two.

```math
\min_{a,b}\max_{e=(x,y)} |d_e-a(x)-b(y)|
= \max_{C\ \mathrm{simple}}\frac{|S(C)|}{|C|},
```

with right side zero for a forest. In particular exact cooperation is possible iff all the signed sums vanish.

**Proof.** Every local contribution cancels around a cycle. The remaining signed sum of errors bounds the right side by the left. For the converse put $p(x)=a(x)$ and $p(y)=-b(y)$. For tolerance $\epsilon$ add a directed arc from $y$ to $x$ of length $`d_e+\epsilon`$ and the reverse arc of length $`-d_e+\epsilon`$. The target constraints now say that the increase of $p$ on an arc is at most its length. A negative directed cycle is impossible for such potentials. Conversely in its absence, add an auxiliary source with zero-length arcs to all vertices and take shortest distances as potentials. They are finite because cycles can be removed at no increase in length. The triangle inequalities supply all constraints. Traversing one edge and returning on itself costs $2\epsilon$. Every other simple directed cycle is one of the two signed traversals in the formula. Any closed walk splits into simple cycles. Taking $\epsilon$ equal to the right side proves attainment.

This is the finite additive approximation problem. The alternating sums are exactly the marginally invisible contrasts behind [O-04](../principia_observatoris_cucc_2026-12-14/FORMALISM.md). A signed edge weighting that neither observer can detect in their own marginal is precisely what can block their joint action. This statement refers to signed tests, with no inference of statistical independence.

## E2 · Finite capacities turn paths into constraints

For each local report prescribe a finite closed interval of allowed contributions independently. Convert to potential bounds $`L_v\le p(v)\le U_v`$, reversing signs and endpoints on the second side. Add one vertex $o$ with arcs $o\to v$ of length $`U_v`$ and $v\to o$ of length $`-L_v`$. Subtract $p(o)$ from every potential after solving. The new constraints are then exactly the intervals.

For every directed simple cycle in this augmented graph write its length as $`c_C+k_C\epsilon`$, where $`k_C`$ counts the original arcs traversed. Zero-count cycles are nonnegative by interval consistency. The same proof gives the minimum error as the maximum of zero and $`-c_C/k_C`$ over positive counts. Cycles through the new vertex measure a path mismatch against two endpoint capacities. A single world demanding three with both contributions restricted to the unit interval forces error one on an acyclic support. Declaring both people equally committed would not change this bound.

## E3 · What can one message repair?

Return to unrestricted contributions. Allow a noiseless message $m(x)$ from the first observer before the second acts. The second can now use $b(m(x),y)$. For a fixed tolerance, form a hypergraph on the first observer's reports. Include the set of first-side vertices of every cycle with

```math
|S(C)|>|C|\epsilon .
```

**Theorem.** The minimum message alphabet equals the minimum number of colors with no monochromatic hyperedge. A singleton obstruction makes it infinite. Only reports in the declared support are counted.

**Proof.** Fix an encoder. Each message class induces an independent problem of E1, with its own copy of each second-side report. The first-side reports are disjoint across classes. The combined rules exist iff each problem is feasible. Exactly the cycles with all their first-side vertices the same color survive within a class. This proves both directions, including the case of parallel edges. The proof also works for E2 with the augmented cycles, collecting their first-side reports and checking negativity at the given tolerance.

**Why a graph of pairwise conflicts can fail.** Let first-side reports be A, B, C. Second-side reports are AB, BC and CA. Each is incident to exactly its two named letters. The only nonzero demand is one on (A, AB). Any two first-side reports admit an exact policy because the restricted graph is a path. The six-edge cycle on all three forces error $1/6$. One bit breaks the cycle and permits exact cooperation. A test suite exercising each pair in isolation passes every time.

## E4 · A sharp price even on complete support

Now take one edge per pair, with $n$ rows and $n$ columns, $n\ge 2$. Let $R$ be the largest absolute alternating sum on a rectangle divided by four. Denote the E1 optimum by $E$. Then

```math
R\le E\le (2-2/n) R .
```

**Proof.** Any simple cycle of length $2r$ visits $r$ distinct rows. Draw the chords from its first row to all its nonadjacent columns in cyclic order. Completeness makes those edges available. The resulting $r-1$ rectangles sum to the cycle with the internal chords cancelling in opposite directions. Thus its normalized signed sum is at most $4(r-1)R/(2r)$, which increases up to the displayed bound. Rectangles themselves are cycles.

**Sharp family and exact message tradeoff.** Put $`d_{ij}=1`$ if $i\le j$ and zero otherwise. The difference between two ordered rows is the indicator of an interval, so every rectangle has absolute sum at most one and some attain one. In any subset of $s$ rows with $s\ge2$, keep the matching columns in the same order. The diagonal has sum $s$, while moving each row to the preceding selected column cyclically gives sum one. These two matchings form a single cycle. The upper bound, using at most $s$ distinct rows, is therefore exact. One row gives zero error. With at most $m\ge1$ messages the best possible error is

```math
E_m=\frac{s-1}{2s},\qquad s=\lceil n/m\rceil .
```

Some class has at least that many rows, and balanced classes achieve the bound by E3. Thus even when every pairing is possible, pairwise tests can underprice the coordination error by a factor approaching two. The formula assumes real-valued effects. Discrete all-or-nothing decisions need a different feasibility test.

## How to challenge the interpretation

In the staircase case one observer knows a requirement level and the other knows the available level. The desired total depends on whether they match in the specified order. Both observers can know that rule perfectly. The obstruction lies in implementing it with the two local reports. Pooling the reports would solve the unrestricted one-edge-per-pair problem immediately. If pooling fails on that support, examine the task, authority, costs, actual actions and willingness separately. If a missing pairing enters the experiment, recompute the cycle tests before carrying a certificate forward. Absence from a sample cannot license a structural zero.

[Deadlines](DEADLINES.md) isolates **when** a distinction is needed by one controller. Here the distinction is **who can use it**. A next experiment gives each observer a separate deadline and compares a predecision message with a delayed message of equal cost. A declared right to withhold removes a channel. Nothing in the optimization creates authority to demand disclosure.

**Lineage and ledger.** [Diliberto and Straus](https://msp.org/pjm/1951/1-2/pjm-v1-n2-p04-p.pdf) study approximation by sums of functions of fewer variables. E1 uses the classical alternating-path idea with an elementary graph proof. E2 uses difference constraints. Compare [Witsenhausen's side-information problem](https://ieeexplore.ieee.org/document/1055607/) and [F7](FRAMES.md), where a recipient must recover the target. In E3 only the sum of two actions has to succeed, which permits higher-order obstructions. E3–E4 are deductions for this formulation with no claim to historical priority. The four mathematical results are Disclosed under their contracts. Universal sufficiency of pair checks is Refuted. Attribution of a real disagreement to this mechanism is UNVERIFIED. [Replay](coordination.py) compares the cycle and policy tests on finite fixtures.

**Observed.** [Exact receipt](receipts/coordination.json). The sweep covered all 19,683 three-by-three assignments with each cell absent, zero or one, including an empty negative control under the zero-error convention. Cycle enumeration and the directed constraint solver agreed on all 98,415 encoder partitions. On 27,564 positive thresholds reducing tolerance by 1/120 caused rejection. The integer-demand cycle lengths through the ten-edge controls divide 120. All 74 partitions in the staircases of sizes two through five gave the predicted largest-class error. A duplicated demand preserves the answer. Two parallel demands of one and negative two force error 3/2 at every tested budget. Five interval checks include the capacity-limited single edge.
