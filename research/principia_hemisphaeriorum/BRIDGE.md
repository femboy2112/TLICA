# When does a split help?

[Volume](README.md) · [Dynamics](BIFURCATIO.md) · [Distributed action](SOCIETAS.md) · [Exact enumerator](bridge.py)

A school needs to establish both that a timetable changed and which connection a pupil would miss. Either scheduler can check both. If one checks the update and another reconstructs the route, their results must meet in time, with the right timetable version. Can improving exchange make it advantageous for them to **become more different**?

## B1 · Optimal orientation under a fallible join

Give each person two opportunities on one marked case. Let $`x,y\in[-1,1]`$ be the two **expected** allocation contrasts for this context. On each opportunity person one chooses a forward check with probability $`(1+x)/2`$, person two with probability $`(1+y)/2`$. The alternative is a reciprocal check. Draw independently across people and slots, with replacement. Checks of a given kind yield the same valid component. Neither component alone certifies the target. A single person with both can certify it locally. Otherwise pooling succeeds if both components exist across people and an independent authorized connection is open by the deadline, with probability $`q`$. Assume a certified answer can be used immediately. Score failure to certify, including a justified hold, without rewarding guesses. Here the local route requires no extra permission. [Reconciliation](RECONCILIATIO.md) studies when that assumption breaks.

**Theorem.** Over all two-person allocations, the unique optimal pair is $`(0,0)`$ through $`q=2/3`$. Above that threshold the only optima are the two orders of $`(m,-m)`$, with

```math
m^2=\frac{3q-2}{2-q}.
```

**Proof.** Write $`A=(1+x^2)(1+y^2)`$. With a closed connection both must have repeated a check to fail. This has probability $`A/4`$. With an open connection all four checks must coincide. Adding the all-forward and all-reciprocal probabilities gives $`(A+4xy)/8`$. Thus

```math
L_q(x,y)=\frac{(2-q)A+4qxy}{8}.
```

At fixed $`u=|xy|`$, the inequality $`x^2+y^2\ge 2u`$ is tight exactly at equal magnitudes, while opposite signs minimize the last term. The minimum at that product magnitude is

```math
L_q(m,-m)=\frac{(2-q)(1+u)^2-4qu}{8},\qquad u=m^2.
```

Strict convexity in $`u`$ gives the stated clipped vertex on $`[0,1]`$. At zero product the equality conditions force both to vanish. Subtracting the balanced loss shows that an **existing** split improves performance precisely when

```math
u>0,\qquad q>\frac{4+2u}{6+u}.
```

In particular full specialization needs $`q>6/7`$. At $`q=4/5`$, balanced failure is $`3/20`$, optimal failure $`2/15`$ at $`u=1/3`$, and full specialization fails with probability $`1/5`$. The best partial split helps while the strongest split hurts. Removing all contact between the two people sets $`q=0`$, even if each checks flawlessly.

## B2 · Coupling production to use

Suppose the antisymmetric branch of the allocation dynamics has stationary equation $`m=\tanh(Jm)`$ with $`J>1`$, and that conditional sampling in the ensuing task follows B1. The threshold for **beneficial** separation is the rising curve above evaluated at the positive root squared. Indeed $`\mathrm{arctanh}(m)/m`$ increases strictly from one to infinity by integrating $`1/(1-s^2)`$ and taking the average on $`[0,m]`$. The right side of the threshold increases with $`u`$ by differentiation. For any fixed $`2/3<q<6/7`$ the branch first helps and then hurts as feedback grows. The crossover is

```math
u_c=\frac{6q-4}{2-q},\qquad
J_c=\frac{\mathrm{arctanh}(\sqrt{u_c})}{\sqrt{u_c}}.
```

This is a comparison **conditional on occupying that branch**. Neither the sampling optimum nor its symmetry proves an attractor. Conversely, if the gain of a role model is $`J=K(1-q)`$ as in [Societas](SOCIETAS.md), any positive split requires $`q<1-1/K`$ for $`K>1`$. For $`K\le3`$ there is no overlap with B1's region of beneficial splits. This last comparison requires a second task where the role bias transfers as the check bias. Succeeding at one task can train a liability on another. Test that transfer independently.

**Endogenous obstruction.** Let the conditional chance of successful pooling when needed be $`q(u)`$ on the opposite, equal-magnitude family. Then failure is $`(1+u)^2/4-q(u)(1+6u+u^2)/8`$. Local improvement in the variable $`u`$ has negative first derivative exactly if $`6q(0)+q'(0)>4`$. Equality requires higher orders. Even an initially reliable connection can lose its advantage if differentiation erodes trust or delays translation. The same formula permits facilitation. Measure opportunities including **failed** joins, with aligned source keys, legal access and cutoff. A pooled rate over successful exchanges is the wrong denominator.

## B3 · A countermodel with identical allocation means

With probability $`r`$ within each person copy the first check into the second slot. Otherwise draw afresh. Copy coins are independent across people. Marginal allocations stay fixed. On the opposed branch the probability of two identical checks within a person becomes $`D=(1+r+(1-r)u)/2`$. The probabilities of two forward and two reciprocal checks for the positive member are $`(D+m)/2`$ and $`(D-m)/2`$, interchanged for the partner. Failure is now

```math
(1-q/2)D^2-qu/2.
```

For $`0\le r<1`$, minimizing on that branch yields positive $`u`$ exactly for $`q>2(1-r^2)/(3-r^2)`$ by the derivative at zero and strict convexity. At $`r=1`$, any positive $`q`$ favors full opposition and $`q=0`$ gives failure everywhere. In the other direction a planned rotation that always checks each kind once gives zero failure at zero mean for every $`q`$. The apparent threshold can move or disappear entirely.

The tests should therefore retain **ordered slots**, independent source marks and opportunity costs. Match marginal allocations, vary repetition and transport separately, and measure the event-level residual against these three formulas. Distinctive evidence for B1 needs the conditional cell laws as well as the boundary. Four checks determine neither human capacities nor cultural destinies.

## B4 · A robust policy when only individual histories are calibrated

Keep each person's own two checks independent with fixed bias as in B1, but allow **any coupling between people**. Preserve the independent pooling opportunity. At zero biases, draw a fair ordered pair for the first person. Copy it for the second to get success $`1/2`$ for every $`q`$. Flip only its second entry to get success one since exactly one person now has both checks. Each person's pair is still uniform on all four words. Mixing the two couplings fills the entire possible interval, since the first person alone succeeds half the time.

**Theorem.** Maximizing guaranteed certification over fixed allocations before an adversary chooses a coupling gives
```math
\max_{x,y}\min_{\mathrm{couplings}}\Pr(\mathrm{certify})
=\frac{1}{2-q},\qquad (x,y)=\left(1,-\frac{q}{2-q}\right)
\quad\text{attains it}.
```

**Proof.** Put $`t=\min(|x|,|y|)`$. The smaller probability of repeating is $`a=(1+t^2)/2`$. Match the two agents on the more biased agent's preferred repeated word for a mass at least $`(1-t)^2/4`$, which both have. Then match the rest of the less biased agent's repeats with arbitrary unused repeats of the other. Sufficient mass remains by subtraction. Complete the coupling arbitrarily. Failure is at least

```math
(1-q)a+q(1-t)^2/4.
```

Taking $`x=1,y=-t`$ makes this exact for every coupling. Minimizing the quadratic gives $`t=q/(2-q)`$ and failure $`(1-q)/(2-q)`$. No uniqueness is asserted. If an extra rule requires $`x=-y`$, both repeat probabilities equal $`a`$. Both signs can be matched to their smaller mass simultaneously, then residual repeats paired across signs. This maximizes both failure events, giving worst loss $`(1-q)a+q(1-t)^2/2`$. Minimization yields $`t=q`$ and guaranteed success $`(1+q^2)/2`$. Symmetric opportunity budgets and balanced allocations are different constraints. A worst-case policy need not be desirable under burden, dignity or rotation requirements outside this loss.

**Direct diagnostic.** Code each check $`+1`$ for forward, $`-1`$ for reciprocal. Let $`U_i`$ be the mean sign of person $`i`$'s two checks and $`M_i=U_i^2`$. Both repeat iff $`M_1M_2=1`$. All agree iff $`(M_1M_2+U_1U_2)/2=1`$, with this expression zero otherwise. The exact excess failure over independent re-pairing with the same person-specific word laws is

```math
(1-q/2)\mathrm{Cov}(M_1,M_2)+(q/2)\mathrm{Cov}(U_1,U_2).
```

The comparison is an artificial reference distribution, never permission to join records across events. Compute inside strata with a common task, version, access and exogenous gate, retaining raw event-level outcomes. Cancellation can hide dependence, so report both terms. Correlated gate failures or conditional changes in skill require the joint law again. This is a small transport problem. The explicit coupling supplies the bound, and the [enumeration](bridge.py) checks it by searching integer couplings on a grid.
