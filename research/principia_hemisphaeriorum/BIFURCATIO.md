# Principia Bifurcationis · When two specializations can persist

[Volume](README.md) · [Joint performance](BRIDGE.md) · [Finite witnesses](dynamics.py)

A group that rewards repetition can end up choosing **one** orientation together. Explaining a persistent division of labor takes another step. We need to know whether a split survives a small change that pushes *both sides the same way*. D3 derives this test. D5 asks what happens if consequences arrive slowly enough for differentiation to outrun correction.

These are conditional deductions in a proposed application of [File 3, §§7–8](../../foundation/3_formal_apparatus.md). The [earlier metastability audit](../substrate_round2_metastability_2026-09-17.md) explains why slowness and regularity alone cannot yield two basins. We supply extra response laws and give alternatives that reproduce many of the same observations. No human population has been fitted.

## D1 · From contact and focus to a bounded system

For each observer $`i`$ in one context, fix two available, comparably costly operations. One traces a specified action forward to its realized outcome (S). The other starts from a specified outcome or obligation and reconstructs compatible histories, dependencies or affected relationships (F). On common marked cases, record the cost spent on each separately. Record joint operations, neither, access, total budget, performance and changes of task separately too. A shared codebook must decide how a unit qualifies before scoring. Allocate positive eligible budget $`B_i`$ between these two exclusive uses in the model.

```math
B_i=w_{S,i}+w_{F,i},\qquad
m_i=\frac{w_{S,i}-w_{F,i}}{B_i},\qquad
p_i=\frac{1+m_i}{2}.
```

Here $`m_i`$ is a local allocation contrast, distinct from the foundation's observer index. A zero denominator gives a missing contrast. If a tool is forbidden, the forced endpoint records the constraint and falls outside the free-choice model. Keep the raw measures alongside the signed contrast. Both abilities can increase at fixed $`m_i`$.

**Additional assumptions.** The following construction gives one sufficient mechanism.

1. Contact makes both operations available. The action trace of observer $`j`$ has signed mean $`m_j`$ in the chosen units. Role rules and responses to those actions deliver a signed incentive $`(A m)_i+h_i`$ on the next contact. The real matrix $`A`$ includes any immediate self-feedback. Negative entries mean that another's allocation increases demand for the complementary operation. This is a response model conditional on contact. Contact strength itself has no negative sign. The field $`h_i`$ may include an external reward, a baseline-dependent bias or the activation of a prior ambient association. Hold it fixed for autonomous results.
2. Give each observer one mode and two arcs from the anchor to distinct marked contents supporting S and F. Capacities $`v_{i,+},v_{i,-}`$ sum to one. Each is its terminal's entire max-flow. Define $`g_i=v_{i,+}-v_{i,-}`$. With $`R(x)=x/(1+x)`$ the integration readout on each arc, one recovers $`g_i`$ by differencing the two inverse readouts. This assumes the marks and mode are available as in [Identitas I1](../principia_observatoris/IDENTITAS.md). For the chosen identity-preserving focus policy, past integration contributes $`b g_i`$ to the next incentive, $`b\ge 0`$. For instance switching away from an integrated use can carry a cost proportional to its capacity. This is an added feedback path through focus. The contrast is neither the whole graph $`G`$ nor a truth score.
3. At a reconsideration, the share $`q`$ directed to S maximizes expected signed return plus binary entropy in fixed units. The objective and signal are

```math
(2q-1)u_i-q\log q-(1-q)\log(1-q),
\qquad u_i=(Am)_i+b g_i+h_i.
```

Strict concavity and $`\log(q/(1-q))=2u_i`$ give $`2q-1=\tanh u_i`$. Refresh a fraction $`\Delta`$ of the current allocation at that share. This is divisible focus in fast time units. No expectation has been moved through a nonlinear random input.

**4. The slow write.** In the active contact regime let $`r_+=p_i`$ and $`r_-=1-p_i`$. Use the §8.4 coefficients $`\alpha_\pm=\epsilon\Delta r_\pm`$ and $`\beta_\pm=\epsilon\Delta(1-r_\pm)`$ with $`\epsilon>0`$. They depend on present focus and eligible contact. Each updated capacity is exactly $`(1-\epsilon\Delta)v_{i,\pm}+\epsilon\Delta r_\pm`$, so no clipping occurs for $`\Delta,\epsilon\Delta\in[0,1]`$. Their sum stays one. Repeated ambient co-occurrence could carry the same signal without attention to the association. For this variant, take a fraction $`\eta`$ of writes from a separate ambient record of signed mean $`z_i`$ and replace the imprint target $`m_i`$ below by $`(1-\eta)m_i+\eta z_i`$. The reduced law applies when the two signals track exactly, or when the ambient contribution on these marks vanishes. Independent ambient histories require a larger state. See [osmotic formation versus activation](../trust_kappa_rho_phi_2026-11-12/IMPRINTING_AND_SOCIAL_SCAFFOLDING.md).

Taking simultaneous increments divided by $`\Delta`$ gives the continuous limit

```math
\dot m=-m+\tanh(Am+b g+h),\qquad
\dot g=\epsilon(m-g).
```

The vector field is Lipschitz for fixed finite coefficients. The cube is invariant by the signs on every face, also directly by the convex updates. Small $`\epsilon`$ implements slow writing. The fast variable here is allocation. The independently tracking profile baseline of §8.10 can coexist without feeding back, or enter through a separately specified field. Exchange of the operation labels sends $`(m,g,h)`$ to $`(-m,-g,-h)`$ when costs, permissions and responses transform accordingly. That symmetry is a testable restriction on the setup.

## D2 · What actually produces the cubic

Use a single observer, or a synchronized population with common row sum $`a`$, common input $`h`$ and identical initial states. Set $`J=a+b`$. Equilibria have $`g=m`$ and satisfy

```math
h=H_J(m)=\mathrm{artanh}(m)-Jm,\qquad -1<m<1.
```

**Fold and stability theorem.** For $`J\le 1`$ there is exactly one equilibrium. For $`J>1`$ put

```math
x_f=\sqrt{1-1/J},\qquad
h_f=Jx_f-\mathrm{artanh}(x_f)>0.
```

There are three equilibria for $`|h|<h_f`$, two distinct ones at equality and one beyond. Outer branches attract. The interior branch is a saddle. At zero field, the symmetric state changes from attracting to unstable as the two attracting states emerge. Arbitrarily small wells do not guarantee two orientations in the presence of a fixed bias.

**Proof.** The slope $`H_J'(m)=1/(1-m^2)-J`$ and the infinite limits give the counts. The maximum at $`-x_f`$ has height $`h_f`$. For $`D=1-m^2`$ the Jacobian has determinant $`\epsilon(1-JD)`$ and trace $`aD-1-\epsilon`$. Positive determinant forces negative trace since $`b\ge0`$. Negative determinant gives the saddle. D3 proves attraction at the unique critical equilibrium. The nonzero folds have nonzero curvature, a simple zero eigenvalue and transverse field forcing (the first equation has derivative $`D`$ in $`h`$ and the left null vector has nonzero first entry). At $`h=0`$ the series for $`\mathrm{artanh}`$ gives $`m^2=3(J-1)+O((J-1)^2)`$ on the emerging branches.

**Settled hysteresis.** Start below the negative threshold and raise the field in steps, allowing full relaxation after each step. The negative branch survives up to its fold. Beyond it only the positive equilibrium remains. Descending exchanges the two signs. Indeed the flow preserves coordinatewise order also in the input, by the nonnegative cross derivatives and a first-crossing comparison. At increased field the old equilibrium is a lower solution bounded above by the continued lower equilibrium whenever it exists. D3 gives convergence in this finite-equilibrium case. The same argument with inequalities reversed gives descent. This proves branch selection under that protocol, without specifying a finite sweep-rate switch or mistaking transient lag for multiple equilibria.

**Controlled dynamical reduction.** Fix $`b,\epsilon`$ with $`\epsilon>0`$. Near threshold write

```math
J=1+r^2 d,\quad h=r^3 H,\quad
m=rM,\quad g=m+r^3Y,\quad s=r^2t
```

for bounded $`d,H`$ and bounded initial $`M,Y`$. As $`r\downarrow0`$ on any fixed finite interval of slow time, $`M`$ differs by $`O(r^2)`$ from the solution with the same initial $`M`$ of

```math
\frac{dM}{ds}=\frac{\epsilon}{\epsilon+b}
\left(dM-\frac{M^3}{3}+H\right).
```

**Proof.** Write primes for slow time, $`F(M)=dM-M^3/3+H`$. Taylor expansion on bounded sets gives

```math
M'=F(M)+bY+O(r^2),\qquad
r^2Y'=-\epsilon Y-M'.
```

Then $`Z=Y+F(M)/(\epsilon+b)`$ obeys $`r^2Z'=-(\epsilon+b)Z+O(r^2)`$. Its initial component decays exponentially with time constant $`r^2/(\epsilon+b)`$. The integral of its absolute value over the interval is $`O(r^2)`$. Substitution into the first equation and the scalar Gronwall inequality give the claimed error. To justify the bounds, first stop at the boundary of a box extending one unit beyond the bounded reduced trajectory in $`M`$. Choose the $`Y`$ bounds larger than both the initial magnitude and the maximum of $`|F|/(\epsilon+b)`$ on that box by one. For sufficiently small $`r`$ the second equation points inward there and the error estimate prevents a first exit in $`M`$.

Thus to leading order the proposed coefficients in fast time are $`\alpha=c(J-1)`$, $`\beta=c/3`$ and additive field $`c h`$, with $`c=\epsilon/(\epsilon+b)`$. Slow feedback changes the clock even when the fixed points stay put. This limit does not commute freely with freezing $`g`$ or sending $`\epsilon`$ to zero. A different response can even reverse the cubic sign. For instance $`\tanh(u+u^3)`$ has the same linear slope and odd symmetry but cubic coefficient $`+2/3`$.

## D3 · Which pattern can grow and persist?

Suppose $`A`$ is symmetric, with common $`b,\epsilon`$ and constant $`h`$. Write $`K=A+bI`$ and $`\Phi(x)=\int_0^x\mathrm{artanh}(s)\,ds`$. Define

```math
E=\sum_i\Phi(m_i)-\frac12 m^\top K m-h^\top m
+\frac b2\|g-m\|^2.
```

**Global test.** The system has no nonconstant periodic orbit. For $`\lambda_{\max}(K)\le 1`$ there is a unique globally attracting equilibrium, even at equality. For $`\lambda_{\max}(K)>1`$ and zero field, the origin is unstable and there are at least two opposite nonzero minimizers in $`m`$. This alone does not say which signs coexist *within* a population.

**Proof.** After any positive time, $`m`$ stays away from the boundary by boundedness of the inputs. The $`m`$ gradient is $`\mathrm{artanh}(m)-u`$. Since the inverse hyperbolic tangent has slope at least one, pairing with $`\dot m=\tanh u-m`$ gives

```math
\dot E\le -\|\dot m\|^2-b\epsilon\|g-m\|^2 .
```

Every limit point lies on a trajectory with constant $`E`$ by compactness and continuity. For $`b>0`$ these are equilibria. At $`b=0`$ apply the argument to $`m`$ alone, with $`g`$ tracking a convergent $`m`$ whenever $`m`$ converges. For finitely many equilibria convergence follows from connectedness of the limit set (intersection of nested compact connected tail closures). The reduced function at $`g=m`$ attains its minimum in the interior since the one-sided slopes of $`\Phi`$ diverge at the endpoints. It is strictly convex when $`K\le I`$ in quadratic form order, because $`\Phi(x)-x^2/2`$ has strictly increasing derivative. Above threshold the Hessian at zero has a negative direction and the zero-field function is even, giving the two distinct minima.

**Local test at any equilibrium.** Set $`D=\mathrm{diag}(1-m_i^2)`$. Linear exponential stability holds exactly when $`D^{-1}-K`$ is positive definite. A negative direction gives instability, while a zero mode without negative directions requires nonlinear analysis. Indeed for $`b>0`$ the Jacobian is the negative product of two matrices

```math
\begin{pmatrix}D&0\\0&(\epsilon/b)I\end{pmatrix}
\begin{pmatrix}D^{-1}-A&-bI\\-bI&bI\end{pmatrix}.
```

Taking the positive square root of the first factor gives similarity to a symmetric matrix with reversed inertia relative to the second factor. Its quadratic form before sign reversal is controlled by completing the square, leaving $`D^{-1}-K`$ plus a positive squared difference. For $`b=0`$ use the triangular equations directly. Thus the first instability at zero follows the top eigenmode of $`K`$, in line with the broader [nonlinear network opinion literature](https://arxiv.org/abs/2009.13600). If all entries of $`A`$ are nonnegative and the graph connected, maximizing the Rayleigh quotient allows an all-positive eigenvector. Taking absolute values cannot decrease the quotient, and a zero in a nonnegative maximizing eigenvector would force zeros at every neighbor. Opposite signs along an edge would strictly increase the quotient upon taking absolute values. Hence the first unstable direction favors agreement.

**Two interacting communities.** On group-constant states let $`A`$ have diagonal $`p`$ and off-diagonal $`q`$. With zero field, simultaneous and opposite motions have gains $`J_+=p+q+b`$ and $`J_-=p-q+b`$. A nonzero equal-and-opposite equilibrium $`(x,-x)`$ exists exactly for $`J_->1`$, with $`x=\tanh(J_-x)>0`$ up to label exchange. D2 already guarantees stability *within* that line. The missing test is

```math
(1-x^2)J_+<1 .
```

It follows by applying the local test to the common shift. Reversing the strict inequality produces a saddle. Thus weak **positive** cross-reinforcement can admit stable split and consensus together. With $`q<0`$ the split can instead be the first instability.

The four-agent witness uses two equal groups with each row split uniformly inside each group (including self). The two extra within-group contrast modes have gain $`b=0.4`$ and are stable. Hold $`J_+=1.6`$ fixed. At $`q=0.1`$ the common-shift gain is $`0.538469`$ and the split survives either common perturbation. At $`q=0.25`$ it is $`1.195281`$ and the same perturbations produce opposite consensuses. A simulation initialized on the exact contrast line would hide this failure. Neither limit state certifies [joint agency](SOCIETAS.md). Directed or changing networks need separate tests.

**Corollary · Stability can exclude every useful split.** Couple the two-community law to the two-observer trial of [B1–B2](BRIDGE.md), assuming that each representative's equilibrium contrast transfers unchanged to the independent sampling protocol. Write $`Q`$ for timely pooling probability, distinct from cross-reinforcement $`q`$. Fix common-shift gain $`J_+>1`$, with freedom to vary $`q\ge0`$ and compensate in $`p`$. A linearly exponentially stable equal-and-opposite split that strictly improves certification over balanced sampling exists for some such allocation of reinforcement **if and only if**

```math
Q>\frac{6J_+-2}{7J_+-1}.
```

Indeed for $`u=x^2`$ the two strict tests require $`u>1-1/J_+`$ and $`Q>(4+2u)/(6+u)`$. The second threshold is increasing. This proves necessity by substitution. For sufficiency choose $`u`$ just above the first bound and set $`J_-=\mathrm{artanh}(\sqrt u)/\sqrt u`$. At the bound, the average of $`1/(1-s^2)`$ from zero to $`\sqrt u`$ is strictly less than its endpoint $`J_+`$. By continuity $`q=(J_+-J_-)/2`$ remains positive. Set $`p=J_+-q-b`$. A nonzero split here requires $`0\le q<(J_+-1)/2`$ because $`J_-=J_+-2q`$ must exceed one. No further restrictions on $`p`$ or coupling of $`Q`$ to $`q`$ are assumed.

At $`J_+=1.6`$ this threshold is $`38/51`$. Even with $`Q=3/4`$ the acceptable window is narrow, $`3/8<u<2/5`$. The stable split at $`q=0.1`$ is too strong to help. The unstable one at $`q=0.25`$ would help if held. Taking $`x=5/8`$ satisfies both. This comparison would change under B3's correlated sampling or B4's adversarial coupling.

## D4 · Metastability without an identity mechanism

Consider a competing finite process with $`b=h=0`$. Use even $`N`$ binary allocation slots, each refreshed at rate one. If $`k`$ are S, set $`m_k=2k/N-1`$. Each slot samples D1's choice using the mean over all *other* slots with denominator $`N`$. The upward and downward rates are

```math
u_k=(N-k)\frac{1+\tanh(J(m_k+1/N))}{2},\qquad
d_k=k\frac{1-\tanh(J(m_k-1/N))}{2}.
```

The drift $`2(u_k-d_k)/N`$ differs from $`\tanh(Jm_k)-m_k`$ by at most $`|J|/N`$. This is the continuous-clock version of the mean-field heat-bath chain studied by [Levin, Luczak and Peres, §2](https://arxiv.org/abs/0712.0790). Its unique stationary weights are proportional to

```math
W_k=\binom Nk \exp(NJm_k^2/2).
```

Indeed $`W_k u_k=W_{k+1}d_{k+1}`$ by taking the ratio, and all neighboring moves are possible. The stationary mean is zero. Yet starting at $`\ell>N/2`$ the expected time to first reach a tie is

```math
T_\ell=\sum_{k=N/2+1}^{\ell}
\frac{\sum_{j=k}^N W_j}{d_k W_k}.
```

**Proof.** The first-step relation for $`s_k=T_k-T_{k-1}`$ is $`d_k s_k=1+u_k s_{k+1}`$ starting at $`u_N=0`$. Multiply by $`W_k`$, telescope downward, then sum from the tie. For fixed $`J>1`$, choose $`\ell`$ nearest the positive well $`x=\tanh(Jx)`$ in the $`m`$ grid. Then

```math
\lim_{N\to\infty}\frac{\log T_\ell}{N}
=\frac{Jx^2}{2}-\Phi(x)>0 .
```

To see this, the factorial estimate for the binomial gives $`N^{-1}\log W_k=\log 2+Jm_k^2/2-\Phi(m_k)+O(\log N/N)`$ uniformly, with continuous endpoint values. The leading term increases from zero contrast to $`x`$ then decreases by D2. On the summation range $`d_k`$ is bounded above and below by positive constant multiples of $`N`$. At most quadratically many summands contribute, and the term $`k=N/2+1`$, $`j=\ell`$ attains the limiting exponent. For fixed small $`N`$ with the nearest point at the tie, take a larger grid before applying the formula.

For $`J=1.4`$ the expected times rise from about 26 to 201,954 fast units between 16 and 128 slots. Persistence can be extremely long even though the finite chain forgets its starting side. This rival has no slow identity feedback. These numbers concern mathematical slots and a first passage, with no estimate of how many years a culture takes to change.

## D5 · When differentiation outruns consequences

First suppose corrective information is **absent until** time $`T`$ in a positive contrast mode with $`b=0`$ and immediate gain $`a>1`$. A seed $`0<m_0<L`$ below the positive equilibrium reaches $`L`$ before correction exactly if

```math
T>\int_{m_0}^{L}\frac{dx}{\tanh(ax)-x}.
```

Separation of variables proves it. At fixed $`L`$ this time is $`\log(1/m_0)/(a-1)+O(1)`$ as the seed shrinks. This is a deadline for a *specified* consequence, such as an irreversible commitment at $`L`$. It says nothing about whether later repair is possible.

Now let consequences return continuously through an exponential lag $`y`$, with corrective gain $`c`$ and rate $`\delta`$. Keep $`b=h=0`$ and assume $`a>1`$, $`c>a-1`$, $`\delta>0`$.

```math
\dot m=-m+\tanh(am-cy),\qquad \dot y=\delta(m-y).
```

**Lag theorem.** Fast correction $`\delta\ge a-1`$ gives global convergence to zero in the invariant square. For $`0<\delta<a-1`$ every nonzero initial state has a periodic orbit as its limit set.

**Proof.** The only equilibrium is zero since $`a-c<1`$. The trace there is $`a-1-\delta`$ and the determinant $`\delta(1-a+c)>0`$. Below the threshold the origin is a hyperbolic source. A small repelling neighborhood excludes it from every other forward limit set. The square is compact and forward invariant, so the [Poincaré–Bendixson theorem, 6.32](https://www.math.purdue.edu/~yipn/543/Lec-23-PoincareBendixson-sp25.pdf) applies. No uniqueness claim about cycles is required.

At or above threshold put $`u=am-cy`$. Differentiating and substituting the two first-order equations gives

```math
\ddot u+(1+\delta-a(1-\tanh^2 u))\dot u
+\delta(u-(a-c)\tanh u)=0 .
```

The restoring term has the sign of $`u`$, and the damping is positive except possibly at zero. Half the squared speed plus the integral from zero of the restoring term decreases at the rate given by damping times squared speed. Constant energy along a trajectory requires $`u=\dot u=0`$ throughout. Hence $`u`$ tends to zero by the compact limit-set argument of D3. The two original filters then converge to zero.

The common equilibrium survives on both sides of the transition. In the slow case, what looks like two enduring orientations in separate snapshots could be repeated reversals. This result uses a distributed lag, with no transfer of its threshold to a fixed time delay or the full imprinting system. If $`A,h`$ vary with time even a stable model can be driven into oscillation.

## D6 · What the scalar forgets

**Construction against scalar closure.** Take two contexts with equal budgets and states $`(x,y)`$, each following D1 with $`b=h=0`$ and gains $`2`$ and $`1/2`$ respectively. States $`(1/2,-1/2)`$ and $`(-1/2,1/2)`$ have the same pooled contrast zero. Their pooled derivatives are opposite, approximately $`\pm0.258338`$. Even within one context, identical $`m`$ with different $`g`$ gives different motion at positive $`b`$. A pooled autonomous law fails whenever such histories are reachable. Keep the vector and its task labels.

**Construction against inference from a histogram.** Given any distribution of $`x`$ supported in a compact subinterval of $`(-1,1)`$, choose $`A=b=0`$ and assign field $`\mathrm{artanh}(x)`$. Every observer now has a unique attracting equilibrium $`x`$. This reproduces continuous spectra, two peaks or an apparent middle. Switching fields can reverse one person without changing capacity. A settled response curve versus $`h`$ also cannot separate $`(a,b)`$ from $`(a+b,0)`$ by D2.

**A possible separating experiment.** For differentiable scalar data with known input and calibrated time unit form $`R=\mathrm{artanh}(m+\dot m)-h`$. On the D1 model $`R=am+bg`$, so

```math
\dot R=a\dot m+\epsilon Jm-\epsilon R.
```

If the columns $`(\dot m,m,-R)`$ over sampled times have rank three, the coefficients uniquely recover $`a,\epsilon J,\epsilon`$ and hence $`b`$. Rank collapses at equilibrium or with $`b=0`$. An unknown time-varying field can impersonate any memory trajectory. Even a successful fit identifies only the declared feedback law. Distinguishing identity from a slow institutional incentive with the same filter requires independently changing what is retained or observed. Differentiation amplifies noise, so compare held-out trajectories and intervention responses before interpreting a fit. See [verification](VERIFICATIO.md) and [imprinting](IMPRINTING.md).

## Reproduction and scope

Run `python3 -I -B research/principia_hemisphaeriorum/dynamics.py` from the root. [Source](dynamics.py) emits the settled sweep, both signs of the four-agent challenge, passage times, lag statistics and pooled derivatives. D2 uses the two primitive arc writes, a subcritical and a symmetric null, and compares to the inverse equilibrium equation. Each field lasts 400 time units. D3 uses 300 units, initial $`g=m`$ and shared perturbations $`\pm0.02`$. Both use step 0.05 and $`\epsilon=0.2`$. D4 compares the stationary sum with direct first-step recursion. D5 uses $`a=c=1.5`$, $`(m,y)=(0.1,0)`$, midpoint steps 0.02 and 0.01, and samples the last 100 of 300 units. The slower correction gives excursions to about $`\pm0.661`$ while the faster case decays below recording precision. These are numerical checks under shared assumptions. The claims for unbounded times rely on the arguments above.
