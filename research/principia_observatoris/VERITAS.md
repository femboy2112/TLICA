# II · Principia Veritatis

## The wager

Can an observer preserve **every prediction it can test**, yet forget a distinction needed to describe its own stochastic development? Yes. Keeping the realized pairing, predicting every observable trajectory, and having an autonomous law on the retained states impose different conditions. We derive the exact gap and a sharp bound on the replication needed to reveal it. This is a research synthesis of standard tools. It asserts no priority or human mechanism.

### Vt1 · Every typed operation has a reciprocal question

Use the finite marked history carrier of [C1](CARRIER.md). For a partial typed operation $g:D\subseteq X\to Y$, retain its graph with event marks. Its converse sends an output to its possible inputs. For a scalar question $h$ on $Y$, its effect on $D$ is $`g^*h=h\circ g`$. Domain predicates must accompany the pullback. For a finite transition kernel $K$ acting on row laws, the question becomes the column $Kh$. For composable kernels,

```math
\langle pK,h\rangle=\langle p,Kh\rangle,\qquad (KL)h=K(Lh).
```

Both identities follow by the finite sums over intermediate states. This is FUCC as **backwards evaluation**. Bayesian reconstruction requires an additional prior and positive observation mass. Converse, effect, posterior and inverse differ. A realized transition together with a question evaluated on its marked branch supplies CUCC. An expectation across possible branches belongs in the prediction ledger. Only matched trials permit comparison of the two.

| Object | Forward record | Reciprocal question and failure test |
| --- | --- | --- |
| Intrinsic law, index and persistence | Instance satisfying a fixed law, marked root, token continuation | Pull back the invariant. Root agreement alone fails to distinguish two persistence assignments. |
| World, body, contact, source | Encounter and admitted substrate response | Which world causes could yield this receipt? An overlay and direct sight may coincide. |
| Availability, focus, probe family and weight | Present flag, selected item and executed test | Which capacity and weighting rules could select it? One sample cannot determine the whole distribution. |
| Path and $\phi$ | Chosen derivation, depth and robustness | Which missing premise or changed probe would defeat it? Equal grades need not preserve the tested predicate. |
| Journal, tools, ambient writing | Record kept or lost and transition into a usable tool | Which earlier traces can affect the next response? Tool loss and never having learned may coincide. |
| $G$, $R(G)$, field and reactivity | Imprint, integration profile and mismatch | Pull a future capacity loss or salience contrast back to the edit. Tight cuts can tie and a zero mismatch can conceal the change. |
| Action, refusal and self-edit | Actual effect and remaining resource | Which predecessor policies could still meet a deadline? A successful output alone leaves the mechanism ambiguous. |
| Other observer, shared ground and institution | Attributed expression and response | Which compatible relayers and role assignments survive? Public agreement need not preserve private corrections. |

This is a construction for each modeled **map**. For a static object take the indexed inclusion or reader, declaring what is being tested. A constant reader has a perfectly valid, uninformative reciprocal. No operation here constructs a person or grants access to their private history.

### Vt2 · Two quotients for a stochastic observer

Let $X$ have $n$ states. At each tick a permitted request $a$ produces a finite public output $z$ and next state $y$ with joint matrix

```math
T_{az}(x,y)=\Pr(z,y\mid x,a),\qquad \sum_z T_{az}\mathbf 1=\mathbf 1 .
```

Include prices, public vetoes and observation-induced changes where relevant. For unavailable actions use only a genuinely legal refusal protocol, or compare equal public menus first and pad illegal entries by identical absorbing refusals that reveal no extra information. Include continuously visible readings and menus in every public output and supply the initial read. Terminal color indicators alone test only the endpoint. Two fair colors that repeat versus alternate have the same marginal at each tick and different joint traces. When testing only endpoints, initialize the span below with all terminal indicators including the constant, then propagate each instead of just the constant. Below use just the constant terminal test unless stated. Record the chosen contexts. The inputs control requests, never hidden noise. Policies use the observed transcript, with the same randomization law at a common history.

For a finite request/output word $w$ let $`v_w=T_{a_1z_1}\cdots T_{a_jz_j}\mathbf 1`$. The linear span $V$ of these columns gives **trace equivalence** $x\equiv y$ when all columns agree there. Equality on fixed words suffices for every finite adaptive experiment. For each transcript its probability is the word probability times the common product of policy probabilities. Conversely open-loop requests recover every such word probability. This assumes a common legal protocol. It gives equality of laws, not exact identification from one draw.

Compute $V$ starting at the constants, repeatedly adding $`T_{az}V`$ by linear span. After at most $n-1$ strict increases the space stabilizes since equality at one round implies invariance thereafter. Thus a difference has a word witness of length at most $n-1$. This is the classical weighted-automaton argument. A fixed endpoint task $g$ is a reader of the trace class iff it is constant there. A linear combination of word probabilities is a stronger demand.

**Autonomous quotient theorem.** Write $\mathcal A(V)$ for the unital algebra generated by $V$ under pointwise products. Its elements are all functions constant on trace classes. The trace quotient supports an exact joint output and next-class kernel iff

```math
T_{az}\mathcal A(V)\subseteq\mathcal A(V)\quad \text{for every }a,z .
```

In general iterate adjoining all such images and taking the generated algebra, starting with $\mathcal A(V)$. The final partition is the coarsest autonomous refinement and is independent of the order of additions under fair scheduling.

**Proof.** For a class $i$ and each other class $j$ choose a function $`f_j`$ separating them. The product

```math
\prod_{j\ne i}\frac{f_j-f_j(j)\mathbf 1}{f_j(i)-f_j(j)}
```

is its indicator. Conversely sums and products preserve class constancy. Now $`T_{az}\mathbf 1_i`$ gives exactly the mass of output $z$ with destination in $i$. Constancy is necessary and sufficient for the pushed joint law. Every exact autonomous summary retains all word probabilities by induction. Its algebra must therefore contain the starting algebra and every later iterate. Each strict step increases dimension, bounded by $n$. This proves minimality and uniqueness. There is no assumption of stationarity of the initial distribution. An erased history that would change a transition law under a future query invalidates the state hypothesis itself.

A concrete **CUCC obstruction** even with a single transition is a fair bit $s$, with $f=s$ in one world and $f=1-s$ in another, then stop. Each marginal predictive process is identical. The same-mark test $s=f$ distinguishes perfectly. Pairing observations independently would manufacture a third law. In C2 the two deterministic reports used the same outside branch. Integrating out noise separately destroyed precisely that coupling.

### Vt3 · How many copies of a retained mark would expose a failure?

Take any two admissible candidate laws on a common set of $k\ge2$ distinct predictive classes. After one output and action these may be the **subprobability** laws of the next predictive class. Imagine a special instrument that can hold this post-step class fixed and start independent replicas of an experiment there, with fresh future noise and no disturbance across replicas. This is a preparation hypothesis, generally unavailable to a lived observer. The test measures a distribution over **many** preparations. It does not read an expectation on one trial.

**Disclosed, sharp uniform bound.** At most $k-1$ replicas per held mark suffice to separate any two different such laws by some product of continuation tests, allowing the empty product and agreed current output. If the one-step unnormalized laws agree in total, a differing product gives a differing conditional law whenever the common mass is positive. No smaller uniform bound works over this class of models. For $k=2$ distinct laws with equal total are already separated by a linear test.

**Upper bound.** Apply the indicator proof of Vt2 on the union of the candidate supports. Each separator may be chosen as one word probability. A product of $r$ word probabilities is the conditional probability of simultaneous success under $r$ independent continuations from that same hidden class. Expanding the indicator gives a linear combination of such probabilities of orders $0$ through $k-1$. Disagreement on a class mass forces disagreement on one of those terms. Signed coefficients are analytical contrasts. They are not potential outcomes of a single trial. One can stop earlier at the first degree whose product span contains the target or sees the given signed difference.

**Sharpness and the failure of autonomous forgetting.** Put $d=k-1$ and $`p_i=i/d`$ for $0\le i\le d$. At intermediate state $i$ the only informative action tosses a coin of bias $`p_i`$ and destroys it. Then the run stops. Two entry states emit the same public symbol and select $i$ with probabilities $\binom di/2^{d-1}$ on even or odd indices respectively, zero elsewhere. Both are laws by the binomial identities. A product of $r$ continuation events is a polynomial of degree at most $r$ in $`p_i`$ including arbitrary randomized postprocessing. Adaptive use of up to $r$ replicas gives sums of such terms by branching on transcripts. The signed difference of their expectations is a scaled finite difference of order $d$. It vanishes for every $`r<d`$, since differencing lowers degree. For $d$ heads the absolute gap is

```math
\frac{d!}{2^{d-1}d^d}.
```

This follows by taking $d$ differences of the leading monomial. At $d\ge2$ the entry states agree on **every ordinary future trace**, yet the next-class distributions have disjoint supports. Individual intermediate states are distinguishable by their biases. Therefore the trace quotient is not autonomous. Drawing a fresh $i$ for every replica fails at every order when $d\ge2$. Each coin is then independently fair under both sources. A repeated journal entry also fails because it is just a copy of one outcome.

**Boundary.** The theorem prices conditional replication, not total samples or universal identification. The gap can be tiny. If a class is never observed under a given action, a conditional test on it cannot be executed. A global count of predictive classes can overestimate the required degree. If nested branching experiments are operationally lawful, repeat the algebra closure in Vt2 with those tests. If they are unavailable, the closure is an outside simulation guarantee and the inside observer may remain trace-limited. This is a concrete distinction between formal completion and lawful acquisition.

### Vt4 · Zero, truth and the limit of checking

For a lawful deterministic report $O$, target $Y$ and candidate source map $\sigma$, record the **attained** fiber $`B_o`$. On a nonempty fiber, target and source resolution are the two tests

```math
|Y(B_o)|=1,\qquad |\sigma(B_o)|=1.
```

Keep undefined-source tags distinct from an asserted empty set. A singleton undefined tag resolves only that status. A result about the real target additionally needs the actual source within the family and faithful observation. An empty fiber rejects the joint assumptions. This includes [issue #30](https://github.com/femboy2112/TLICA/issues/30) with $o=0$. For $O(a,b)=a-b$ both $(0,0)$ and $(1,1)$ report zero. Equality is resolved, absence is not. Quantizing small differences to zero can even destroy equality resolution. In the stochastic case replace deterministic fibers by positive-likelihood support for zero-error single-trial claims. Different predictive laws with overlapping support remain ambiguous on the overlap.

If an observer keeps a nested sequence of executed records, let $`P_j`$ be conditional expectation in one fixed $L^2$ model. The innovation $`P_{j+1}-P_j`$ is an orthogonal projection because $`P_iP_j=P_{\min(i,j)}`$. Different increments are orthogonal. For a class of mass $m$ split in proportions $p,1-p$ with child means $u,v$, its contribution to squared-error reduction is precisely

```math
m p(1-p)(u-v)^2 .
```

Subtract the common weighted mean in both children and sum. A normalized Haar contrast takes values $\sqrt{(1-p)/(mp)}$ and $-\sqrt{p/(m(1-p))}$ there and zero outside, for positive masses. Its squared coefficient is the displayed quantity. In a finite binary tree with positive leaf masses the constant and all binary split contrasts are orthonormal and as numerous as leaves, hence complete for leaf-measurable functions. A many-way split admits different orthonormal bases of its zero-mean subspace. No canonical emotional frequency follows.

For a fixed square-integrable target the partial projections are Cauchy by the bounded sum of squared increments. Their limit is projection on the closed union span, equivalently $L^2$ of the generated sigma algebra. Indeed indicators of sets in the union of increasing algebras belong to the span, and monotone limits of such indicators converge in $L^2$ on a probability space, so the monotone class theorem supplies the rest. This recovers the projection identity **almost surely up to null sets in the identification of functions**, with convergence proved here in mean square. A lawful but probability-zero state can remain unidentified. An accessible square-integrable biased estimate adds its own squared distance to the optimal projection. Forgetting can shrink the algebra or make consecutive algebras incomparable. A scalar $\phi$ is none of these errors. One new falsifying probe may lower the grade while increasing the information available.

For a complete *family* of compatible reports the objective observer is the quotient by equality of all such reports, with contexts retained. This is a quantifier over tests, not the journal of a single possible experiment. Restrictions of finite realized images give an inverse system. Its limit contains the realized quotient injectively. Compact source and closed value fibers suffice for surjectivity by finite intersection. Eventually-zero binary streams violate it for the all-ones thread. If a continuous target with finite discrete range factors through the complete family of continuous finite reports on compact $X$, a finite subfamily already suffices. Indeed the compact subset of $X^2$ on which targets differ is covered by the open sets on which one report differs. A finite subcover separates every disagreeing pair. The result says nothing about joint affordability. Without compactness take positive integers, queries “equal to $j$?” and the parity target. The family resolves it and each finite subfamily misses both parities.

### Vt5 · Higher interactions, probes and prior art

On full binary support a law difference invisible on every proper marginal is a multiple of the checkerboard sign $`(-1)^{\sum_i x_i}`$. Summing in one coordinate forces a sign reversal on each cube edge, and the cube is connected. Removing one corner kills this direction by zero extension. On arbitrary realized support use the kernel of the stacked marginal maps, with the feasibility condition that both perturbed laws stay nonnegative. For a full factorial response the alternating sum is a signed contrast between **cells**. It is not automatically a causal effect. Missing one unrestricted cell leaves the highest interaction unidentified because its coefficient is nonzero. See [the experiment](TESTBED.md) for a missing convention and [the frames chapter](FRAMES.md) for sourcewise versus pooled correction.

[Replay](veritas.py) checks finite differences both by enumeration and integer identities, autonomous refinement versus trace span, incomplete cubes and exact weighted projections. The existence of a useful replication procedure on human histories is **UNVERIFIED**. The discriminating next test replaces perfect preparation by bounded cross-replica drift and a measured common-noise component. A redrawn source is the decisive negative control. A null result at insufficient degree is predicted by both rivals.

- [Shalizi and Crutchfield](https://arxiv.org/abs/cond-mat/9907176) use predictive equivalence of histories for processes. Here controlled word laws are distinguished from lumpability of a specified hidden-state chain.
- [Littman, Sutton and Singh](https://papers.neurips.cc/paper_files/paper/2001/file/1e4d36177d71bbb3558e43af9577d70e-Paper.pdf) develop predictive representations from action-conditional tests. [Kiefer's notes](https://arxiv.org/abs/2009.01217) survey the linear equivalence tools used in Vt2. The polynomial argument in Vt3 is finite interpolation and finite differencing applied to a new experimental question in this corpus.
- [SUCC COMPLETIONIS](https://github.com/femboy2112/SUCC/tree/4f36fefefd779962d8dd1f76a36e103bd8972408/research/2026-12-12/principia_completionis), [DAEMONIS](https://github.com/femboy2112/SUCC/tree/4f36fefefd779962d8dd1f76a36e103bd8972408/research/2026-12-12/principia_daemonis) and [Semantic Optics](../semantic_optics_2026-10-01/FULL_YONEDA_CLOSURE.md) motivate the distinct questions of future-safe erasure, operational separation, morphism recovery and adequate world coverage. No product of marginals substitutes for a paired record.
