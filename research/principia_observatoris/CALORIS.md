# IV · Principia Caloris

## What can come back after leaving the present view?

**Research tier.** Suppose two histories feel the same now. A cue tomorrow can separate their responses. Even a perfectly predicted difference may leave its cause unresolved. This chapter gives an exact test for how much a delayed response discloses when each source family can shift its own baseline. The distinction matters for an observer who can feel a reaction before being able to explain its origin.

[Foundation 3, §§7–8](../../foundation/3_formal_apparatus.md) distinguishes formation from activation, and phenomenal availability from a constructible verification pathway. [Semantic Wake Drag](../semantic_wake_drag_2026-09-26/RECONCILIATION.md) gives another possible location for a delayed effect in the response of others. [O-03 and O-05](../principia_observatoris_cucc_2026-12-14/FORMALISM.md) motivate the calculation. The author's Oily-Macaroni proposal suggests looking for consequences of apparently lost distinctions. The finite model, proofs and probes below are assistant formalizations. They leave the foundation unchanged.

**Operational scope.** A mark binds source family, preparation, observer, time, aperture, admissible cue, measurement scale, error allowance and record of exclusions. SUCC gives the executed chronology. FUCC here pulls a delayed linear effect back to earlier inputs and supplies a decoder. CUCC keeps these on the same marked trajectory. A decoder calculated from a journal adds no fresh observation. Alternative cue schedules are separate runs requiring lawful access and comparable preparations. A body, another observer and an institution can each carry a delay. The calculus assigns none of them by default.

## CAL-1 · Exact reduction with a changing aperture

On a finite horizon split real Euclidean coordinates into recorded $`v_t`$ and hidden $`h_t`$. Neither label entails a value for TLICA's availability flag. Use known linear maps, additive drives $`u_t,w_t`$, and a fixed schedule or a realized schedule whose coefficients are recorded.

```math
\begin{aligned}
v_{t+1}&=A_t v_t+B_t h_t+u_t,\\
h_{t+1}&=C_t v_t+D_t h_t+w_t.
\end{aligned}
```

For orthogonal frame matrices $`E_t`$ with columns ordered visible then hidden, and a physical or abstract step $`L_t`$ in fixed coordinates, take these four blocks from $`E_{t+1}^{\top} L_t E_t`$. This includes changes in the split. With $`L_t=I`$, swapping the two basis vectors reveals a formerly hidden scalar without any dynamical return in the fixed frame. Keep the frame in the journal. Lossy readouts require an explicit observation map or a larger realization.

Write $`T(t,s)=D_{t-1}\cdots D_s`$ for $`t>s`$ and $T(s,s)=I$. Then

```math
v_{t+1}=A_t v_t+u_t+\sum_{s=0}^{t-1}K_{ts}v_s+z_t,
```

```math
K_{ts}=B_t T(t,s+1) C_s,
```

```math
z_t=B_t T(t,0)h_0+\sum_{s=0}^{t-1}B_t T(t,s+1)w_s .
```

**Proof.** Iterating the hidden equation gives $`h_t=T(t,0)h_0+\sum_{s<t}T(t,s+1)(C_s v_s+w_s)`$. Substitution proves the first line. In particular $K$ can vanish when $C=0$ even though changing $`h_0`$ changes the next report. Conversely a nonzero kernel can act with zero initial forcing. For a declared readout vector $p$, the earlier visible effect of a single memory term is $`K_{ts}^{\top}p`$, by the Euclidean pairing. This is a reciprocal description. The total derivative through all feedback paths needs the entire recurrence.

At a fixed schedule and fixed drives, two preparations with equal $`v_0`$ and hidden difference $d$ give identical visible histories through $N$ **iff** $`B_tT(t,0)d=0`$ for every $`0\le t<N`$. Indeed at the first unequal report all earlier memory differences vanish. This proves both directions by induction. Stacking these rows gives a matrix $`O_N`$. A linear question $`\ell^\top h_0`$ is recoverable on the unrestricted hidden space exactly when $\ell$ lies in the row space of $`O_N`$, by orthogonality to its kernel. Restricted support requires checking the differences actually attainable. Unknown drives can counterfeit a response.

For fixed blocks the rows are $BD^t$. In hidden dimension $r$, the first $r$ rows of blocks suffice for the all-time kernel since the characteristic polynomial expresses $D^r$ in earlier powers. A shift toward the first cell with readout of that cell delays the last cell's first response until transition $r$. No uniform cutoff follows for time-dependent gates. Closing all gates for an arbitrary duration and then opening one defeats any shorter horizon.

## CAL-2 · Joint noise and the limits of averaging

For a fixed schedule, stack $`Z=(h_0,w_0,\ldots)`$ over the finite horizon and let $R$ be the row map to the stacked $z$ above. For any joint ensemble of finite second moment,

```math
N_z=\mathrm{Cov}(z)=R\,\mathrm{Cov}(Z)\,R^\top .
```

Subtracting means and expanding the outer product proves the formula, including all mixed terms. Random visible drives or a random initial reading can be appended as further columns when computing the full response. Feedback through recorded coordinates gives a strictly lower triangular block operator $M$ on the unknown future visible readings, with earlier readings and drives placed on the right. Thus $`v_{\mathrm{future}}=(I-M)^{-1}(z+g)`$, with $g$ the known or jointly sampled remainder. The inverse is a finite power sum. The covariance of a readout $`p^\top v_{\mathrm{future}}`$ vanishes exactly when $(I-M)^{-\top}p$ belongs to the kernel of $\mathrm{Cov}(z+g)$, by positive semidefiniteness. If schedules depend on the trajectory, apply the formula conditionally and add the covariance of conditional means when recombining.

An average of $n$ independent centered unit-variance ticks has variance $1/n$. Repeating one such tick $n$ times leaves unit variance. For deterministic $W$ positive semidefinite and a random mismatch $\Delta$,

```math
\mathbb E[\Delta^\top W\Delta]
=(\mathbb E\Delta)^\top W(\mathbb E\Delta)
+\mathrm{Tr}(W\,\mathrm{Cov}(\Delta)).
```

Expand about the mean. A centered hidden drive can therefore raise mean squared mismatch. For fixed reactivity $\tau$ this expression times $\tau^2$ gives the mean **square** of the posited salience in §8.9. If weights change with the histories, condition on them. The result alone predicts no felt event.

## CAL-3 · Delayed retrieval against uncertain source baselines

Consider a scalar test on synthetic replicate preparations. Each family $j$ has its own trajectory and unknown offset $`b_j`$. The preparations share an initial trace $q\in\mathbb R$ by construction. Across families, common orientation, clock alignment, calibration and equality of the target are assumptions open to challenge. A copied family counts once. Condition on known $a,c,\lambda$, fixed inputs and binary cues $`s_i`$, with the family index suppressed.

```math
\begin{aligned}
q_0&=q,\qquad q_{t+1}=\lambda q_t,\\
h^1_{t+1}&=h^2_t,\qquad h^2_{t+1}=c v_t+s_t q_t,\\
v_{t+1}&=a v_t+u_t+h^1_t+\eta_t.
\end{aligned}
```

Fix the initial visible state, both initial delay cells and all side information independently of $(q,\lambda)$, allowing identical initial readings in the competing worlds. Trial lengths $`n_j`$ are positive integers and loss and corruption counts are nonnegative integers. The first two transitions have $`\eta_0=\eta_1=0`$. For $`i=0,\ldots,n_j-1`$, put $`\eta_{i+2}=b_j+e_{ji}`$ and set unused cues to zero. Measuring $`n_j`$ returns costs $`n_j+2`$ transitions plus preparation and recording. Feedback uses the actual visible history. The bound on $e$ below is in the **adjusted equations**. Uncalibrated sensor errors on $v$ require propagating them through the subtraction first.

The two cells imply $`h^1_{i+2}=c v_i+s_i\lambda^i q`$. Put $\lambda^0=1$ even at zero. Hence the raw-to-adjusted transformation is

```math
r_{ji}=v_{i+3}-a v_{i+2}-u_{i+2}-c v_i
=b_j+x_{ji}q+e_{ji},\qquad x_{ji}=s_i\lambda^i .
```

With the first three readings and inputs retained the transform is invertible by forward substitution. Thus witnesses of ambiguity with common initial readings survive in the raw chronologies. For fixed $j$, center each vector by its ordinary sample mean, denoting the result by a tilde. Define

```math
W_j=\|\widetilde x_j\|^2,\qquad
W_{-k}=\min_{\lvert D\rvert\le k}\sum_{j\notin D} W_j .
```

Here $D$ is a subset of the distinct families. $`W_j`$ measures signal sensitivity after removing that family's offset. For two cues $(0,1)$ and $\lambda=1$, the normalized difference $(-1,1)/\sqrt{2}$ is a Haar detail and the normalized constant is its complement. Only the detail cancels the offset. More generally the orthogonal complement of constants carries the contrasts. This deterministic projection in sample space differs from conditional expectation over possible histories.

**Theorem.** Allow up to $l$ identified missing families and an additional $d$ unidentified families whose reports can be arbitrary. Family identities, schedules, coefficients and the grouping of dependent reports are trusted. Assume the sum of squared errors over the genuinely clean, retained returns is at most $\epsilon^2$. Offsets are unrestricted constants per family. For $`W_{-(l+2d)}>0`$, the sharp worst-case absolute error for estimating $q$, minimized over all estimators, is

```math
\mathcal E_*=\frac{\epsilon}{\sqrt{W_{-(l+2d)}}}.
```

When that weight is zero the worst-case error is unbounded even for noiseless clean returns. No probability of correctness or distributional independence enters this result.

**Proof.** For each hypothesized clean subset $S$ omitting at most $d$ of the retained families, accept a candidate $p$ when

```math
\sum_{j\in S}\|\widetilde r_j-p\widetilde x_j\|^2\le\epsilon^2.
```

These are exactly the feasible parameters, taking the union over $S$. Subtracting means minimizes the squared error over each offset. An empty union rejects the assumed model or budget. For two feasible values the clean subsets intersect in a set $J$ missing at most $l+2d$ families overall. The triangle inequality on this common set gives

```math
\lvert p-p'\rvert\sqrt{\sum_{j\in J}W_j}\le 2\epsilon .
```

The midpoint of the extreme feasible values has worst-case error at most the claimed radius. This is a minimax point estimate and can lie in a gap between feasible intervals. Keep the actual union for reporting.

For sharpness take a minimizing deletion set, allocate up to $l$ of its members to known losses, and split the rest into two disjoint groups of size at most $d$ each. On the common remainder set $`r_j=0`$. Compare $q=\pm t$, using offsets $`-q\bar x_j`$ and errors $`-q\widetilde x_j`$ there. Each world spends exactly $`t^2W_{-(l+2d)}`$. On one disjoint group record the clean, zero-error prediction for the positive world and allow corruption in the negative world. Reverse the roles on the other group. The same records now support both values. Take $t$ equal to the stated radius, or arbitrarily large if the weight is zero. Every estimate misses one of the two values by at least $t$. This also proves the impossibility claim.

**Consequences.**

- With no corruption or loss the minimum-norm linear decoder is $`\widehat q=\sum_j\langle\widetilde x_j,r_j\rangle/\sum_j W_j`$ for positive total weight. It annihilates every family constant and takes value one on the stacked signal. Cauchy–Schwarz forces every such decoder to have norm at least $`1/\sqrt{\sum_j W_j}`$, attained here.
- For $\lambda=1$ and $`k_j`$ open cues, $`W_j=k_j(n_j-k_j)/n_j`$. Recovery requires at least $l+2d+1$ families that each try both cue settings. Balancing cue counts within each family maximizes each weight, hence every worst-retained sum for fixed trial counts and equal cue costs. A hundred all-open families and a hundred all-closed families still have zero weight. A difference between families can be entirely an offset.
- With decay, variation in $\lambda^i$ can separate a trace from a constant offset even under a constant open cue. As $\lambda$ approaches one in this design the sensitivity tends to zero and the positive-noise bound diverges. Permitting a free offset at every tick erases identifiability altogether. A wrong source grouping or wrong decay law invalidates the certificate.

In plain terms, losing a known source costs one comparison. If a source can give a misleading report and we cannot tell which one it is, two rival explanations may each reject a different source. The theorem prices that extra uncertainty in this particular measurement design.

### CAL-3B · What does it cost to learn the decay as well?

The preceding bound assumes known decay. Can a finite observer learn the rate at which the hidden trace disappears while measuring its initial strength? Keep the design and nuisance model of CAL-3. Now $q\ne 0$ and $0\le\lambda\le 1$ are both unknown. Set $\epsilon=0$. Choose all schedules before the measurements, using consecutive returns beginning at $i=0$ in each trial. Count $`n_j+2`$ transitions for each scheduled family, including trials subsequently lost. Assume the binary cues are equally available and count no additional setup costs.

**Theorem.** Write $k=l+2d$. The minimum total number of transitions sufficient to guarantee exact recovery of the pair $(q,\lambda)$ against the permitted losses and corruptions is

```math
5(k+1).
```

**Construction.** Give each of $k+1$ distinct families the sequence $(1,1,0)$. The last reading calibrates the offset. The first two contrasts then give

```math
q=r_0-r_2,\qquad \lambda=\frac{r_1-r_2}{r_0-r_2}.
```

At least $2d+1$ families remain and at most $d$ are corrupt, so a strict majority reports the correct pair. Count malformed replies against the corruption allowance. At $q=0$ no cue sequence identifies $\lambda$ because all trace terms vanish. Small nonzero $q$ makes the ratio sensitive to errors. No noisy ratio guarantee follows.

**Lower bound.** Any successful design must still distinguish distinct pairs after arbitrary deletion of up to $k$ families. Otherwise partition the deleted families into known losses and two competing corruption sets as in CAL-3 and exhibit identical records. Let $m$ families have at least three returns. If $m\ge k+1$ the cost bound follows. Otherwise delete all $m$ in this argument. A one-return family is absorbed by its offset. With two returns the only nonconstant question, up to sign, is one of

```math
q,\qquad \lambda q,\qquad (1-\lambda)q.
```

Indeed subtract the first return from the second for each binary pair. Let $N$ count informative two-return families. A most frequent question occurs at least $N/3$ times. If the remaining questions together occur at most $k-m$ times, deleting those families leaves at most one question. None of the three alone identifies the pair. For example $(2,1/2)$ agrees with $(2,1/4)$, $(4,1/4)$ or $(4,3/4)$ on the respective questions. The offsets can match the first readings in each family. Thus $2N/3\ge k-m+1$ is necessary. Total cost is at least

```math
5m+4N\ge 5m+6(k-m+1)>5(k+1).
```

This proves optimality for the specified trials. A free offset calibration, reuse of one trajectory across nominally different families, different clocks, or schedules chosen after losses change the problem. The design exploits a closed cue to estimate nuisance variation. An observer who seeks only repeated activation can miss the most informative measurement.

## CAL-4 · Distinguishing retained effects from retained causes

Take independent fair sampling of a sign $q$ for each synthetic preparation, then choose $b=q$, $b=-q$, or a second independent fair sign. Use $(0,1)$ cues, $\lambda=1$ and zero error. The residual pair is $(b,b+q)$. Every ensemble has zero means. Its covariance is

```math
\begin{pmatrix}1&1+m\\1+m&2+2m\end{pmatrix},
\qquad m=\mathbb E[bq]\in\{1,-1,0\}.
```

The second reading alone has variance $4,0,2$ respectively. The signed difference always recovers $q$. Thus cancellation in a single response can coexist with perfect retrieval from the joint record. If only the first reading is available, it already determines $q$ when the relation $b=q$ is known and gives no information about $q$ under independence. Correlation calibrations matter.

**Countermodels.** With all gates closed a permanent trace and a blank register give identical visible reports. At $\lambda=0$ a first open cue writes a response before the register is erased. Relative to blank, the first change at $`v_3`$ is $q$ and the difference at $`v_4`$ is $a q$ even though every later adjusted trace term vanishes. Conversely if that first gate was closed, erasure leaves no return in this model. A history-only predictor with a stored coefficient $q$ and the displayed scalar recurrence matches every trajectory exactly. Assigning the same delayed term to an external responder also matches it. A successful decoder identifies a target under a stipulated source class. It cannot locate the mechanism by fit alone.

**Accounting.** For finite random source $X$, deterministic journal $Y=f(X)$ and extra record $E$, the entropy chain rule yields

```math
H(X)=H(Y)+I(X;E\mid Y)+H(X\mid Y,E).
```

Thus a lost journal distinction can be recoverable through $E$, partly recoverable, or absent even there. For a fair sign $X$ with a constant journal the trace stores one bit if $E=X$ and zero if $E$ is reset to a constant. For a fixed square-integrable target the nested projection gain from adding $E$ is the squared norm of the conditional-mean innovation by O-03. Rescaling the numerical target changes that squared norm while leaving the bit count unchanged. Physical heat additionally requires a physical process, reservoir, Hamiltonian and thermal assumptions. TLICA's reactivity and the experimental error budget supply no such conversion.

## Evidence, lineage and next discriminator

Run the following from the repository root. [The witness](caloris.py) uses standard-library fractions and prints JSON with raw held-out traces, inputs, adjusted readings, coefficients of the target, covariance matrices and counts.

~~~sh
python3 -I research/principia_observatoris/caloris.py
~~~

- **Disclosed within the model.** CAL-1 and CAL-2 use finite linear algebra. CAL-3 adds the exact radius under offsets, delayed cues and family loss or corruption. CAL-3B prices joint recovery with unknown decay. CAL-4 gives explicit counterexamples. These results concern a mathematical instrument, without a historical priority claim.
- **Observed.** 1,399 exact checks. All 64 binary schedules on three families of two cues were compared with all eight family subsets. Direct state evolution was compared with history recursion. An alternative estimator used all within-family pair differences weighted by inverse family size, exploiting $`\sum_{i<k}(x_i-x_k)(r_i-r_k)=n\langle\widetilde x,\widetilde r\rangle`$ by expansion. These calculations share a model and fixtures. The best weights after deleting zero through three families were $3/2,1,1/2,0$. The unidentified-corruption test looked for a competing opposite sign after replacing one family. It survived exactly when at most two families had a cue contrast. The noisy forged example admits both signs at squared budget $1/2$ and rejects both at magnitude $101/100$.
- **Observed holdout.** Outside that enumeration the lengths were three and five, $a=-2/3$, $c=1/5$, $\lambda=1/2$ and the target $-7/3$. Both estimators recovered it at weight $7/15$. Omitting feedback failed exact prediction. The permanent-trace mutant's point estimate was $-77/144$. The held-out case tests algebra under changed dynamics with known coefficients. No fitted learning curve or empirical superiority follows.
- **Observed joint calibration.** The two-return question counts were tested on 84 triples of total size at most six. Four three-return families faced one deletion and one false reply under all twelve distinct placements, with two strengths and three decay rates. The null strength left the rate unidentified. The recovered $(5/2,2/3)$ then predicted a fresh six-cue trajectory from its initial readings, known inputs and first closed-cue return used solely for the new family's offset. The remaining five returns were withheld.
- **Refuted.** Mean cancellation guarantees silence, every erased cause loses every effect, and between-family variation alone suffices for the permanent-trace design. The receipts are the sign ensembles, erasure recurrence and constant within-family schedules above.
- **Conjectured extension, human application UNVERIFIED.** An inaccessible earlier association could later influence a report. The mechanism's location is **Dark** under the matched history-only and external-response alternatives. The next synthetic test independently resets the internal trace, external register or neither after identical prefixes and crosses each reset with cue on/off. Require a response difference in the predicted lag and register, with a matched sham reset. Equal outcomes leave the mechanism unresolved. A split under the wrong reset falsifies the proposed location. If isolated intervention or correct source registration is unavailable, report that limit. No human intervention or phenomenological diagnosis is licensed.

**Provenance.** The [SUCC geometry sum rules](https://github.com/femboy2112/SUCC/blob/4f36fefefd779962d8dd1f76a36e103bd8972408/docs/GEOMETRY_FRONTIER.md#what-a-finite-hidden-sector-has-to-return) require a finite hidden sector and a closed unitary step. Such unitarity is not assumed here. [DAEMONIS DM-01–04](https://github.com/femboy2112/SUCC/blob/4f36fefefd779962d8dd1f76a36e103bd8972408/research/2026-12-12/principia_daemonis/README.md) separates loss, storage and heat. [PONTIS VOLANI PV-04–06](https://github.com/femboy2112/SUCC/blob/ae37afec6973b83a1ea911f36b86667e0f7a262e/research/2026-12-13/principia_pontis_dynamica/FLYWHEEL_NOISE.md) motivates checking a response-weighted covariance and nonlinear averaging. No gravitational or quantum premise enters these proofs.

**Primary comparisons.** [Mori (1965)](https://doi.org/10.1143/PTP.33.423) derives a generalized Langevin equation in statistical mechanics. CAL-1 uses direct block elimination and imposes no equilibrium fluctuation law. [Montanari et al. (2022), Eq. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8740740/) gives the functional-observability row-space criterion. [Foucart and Liao](https://arxiv.org/abs/2111.02601) study optimal recovery with inaccurate data under Hilbert-space model constraints. [Fawzi, Tabuada and Diggavi, Prop. 2](https://arxiv.org/abs/1205.5073) give the related twice-the-corruption support test in sensor estimation. CAL-3 derives its own scalar bound after eliminating unknown family baselines. [Reeb and Wolf, §2.1](https://arxiv.org/abs/1306.4352) specify the initially thermal, uncorrelated reservoir and joint unitary process behind their physical accounting. Those hypotheses cannot be inferred from a journal.
