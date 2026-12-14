# III · Principia Identitatis

**Research tier · finite marked graphs, moving seminorms and a stochastic example.** A record of how closely each content is integrated can hide the way integrations depend on one another. In one mode, paired challenges suffice to predict every first-order loss. Average the modes first and even complete pair data can fail. In time, a newly relevant content can reveal a discrepancy that every previous weighted report missed.

## Contract and provenance

Fix one indexed observer $m$ and the postulated historical token equivalence of [File 3, §§6.2, 7.2, 7.6 and 8.9–8.10](../../foundation/3_formal_apparatus.md). Use finitely many modes with fixed positive weights $`a_k`$ summing to one, finite directed graphs, marked root $`o=\hat\iota_m`$, non-core terminals $x$ and arc capacities $`w_e\in[0,1]`$. For each mode retain the max-flow $`C_x`$, its normalization $`\rho_x=C_x/(1+C_x)`$ and the full profile. Only then take the scalar projection $`\sum_k a_k\rho_x^k`$ where declared. The anchor has $`\rho_o=1`$ by convention. The historical equivalence identifies contents across time. Neither it nor a root-preserving graph isomorphism establishes personal continuity. No inference here orders worth, preservation priority, commitment, truth or phenomenal availability.

These are research deductions for Leah's architecture, extending [O-06 and O-07](../principia_observatoris_cucc_2026-12-14/FORMALISM.md). [SUCC](https://github.com/femboy2112/SUCC/blob/4f36fefefd779962d8dd1f76a36e103bd8972408/docs/CUCC.md) tracks the actual graph and baseline updates. One FUCC presentation certifies capacity by a cut, another transports a terminal tracking query back to admissible past inputs. CUCC requires the same marks, mode, time and perturbation schedule on both sides. Perturbations below are legal copies of a synthetic state, restored before each query. No access to a person's graph or consent to manipulate one is implied.

## I1 · What two losses disclose about many

Fix one mode, terminal and set $D$ of marked positive arcs open to weakening. Define the capacity of a source side $S$ containing $o$ and excluding $x$ by summing $`w_e`$ over arcs $\partial^+ S$ directed out of $S$. The maximum flow equals the minimum of these sums. Indeed, every flow is bounded by every cut. A maximizer exists by compactness, and the vertices reachable from $o$ on its residual arcs exclude $x$ or we could augment. Across this cut forward arcs are saturated and reverse flows vanish. Equality certifies both optimizations. All minimizing sides are closed under intersection and union, since relative to that same maximizer they are precisely the allowed sides with no outgoing residual arc. See [Ford and Fulkerson, §1](https://doi.org/10.4153/CJM-1956-045-5) and the directed closure theorem of [Picard and Queyranne, Theorem I through Corollary 3](https://publications.polymtl.ca/5993/1/EP-R-79-15_Picard.pdf).

**Theorem I1.** The baseline and all singleton and pair one-sided loss slopes on $D$ determine the slope in *every* simultaneous nonnegative loss direction on $D$. With $`C=C_x(w)`$, $d$ zero off $D$, and $\mathcal M$ the minimizing sides, write

```math
L(d)=\lim_{h\downarrow0}\frac{C-C_x(w-hd)}{h}
=\max_{S\in\mathcal M}\sum_{e\in\partial^+S}d_e .
```

A one-mode profile instrument can use $`C=\rho_x/(1-\rho_x)`$ before differencing. The loss slope of $`\rho_x`$ itself is $L(d)/(1+C)^2$. A finite step in the **capacity** formula is exact provided $hd\le w$ and $`h\sum_e d_e`$ is strictly less than the gap to the next higher cut value (infinite if absent). This follows by taking the minimum of finitely many affine functions. Large losses may activate a formerly slack cut.

**Proof of reconstruction.** Retain each arc $e$ with $`L(1_e)=1`$. Connect two retained arcs exactly when $`L(1_e+1_f)=2`$. Every subset of $D$ contained in an active outgoing cut is a clique. Conversely, let $B$ be a nonempty clique. For each $e,f\in B$ choose a minimizing side $`S_{ef}`$ crossing both, using the singleton test when $e=f$. For fixed $e$, the intersection over $f$ contains the tail of $e$ and excludes **every** head in $B$. The union of these intersections over $e$ is still minimizing and crosses every arc in $B$. Therefore

```math
L(d)=\max_{B\text{ a clique}}\sum_{e\in B}d_e ,
```

including the empty clique. The equality uses nonnegative losses. If every positive arc is marked, maximal cliques even recover the distinct positive-arc signatures of the minimizing cuts. Strict containment would increase their common capacity. Zero arcs and vertex assignments can remain ambiguous. This is a probe bound, with no claim that enumeration of cliques is fast.

**Single-probe failure.** Compare a two-arc chain plus a direct bypass with two disjoint two-arc paths. Every arc has capacity $1/2$. Mark both chain arcs in the first graph and the first arc of each path in the second. Baseline flow to the terminal is one, either marked loss of $1/4$ leaves $3/4$, and simultaneous losses leave $3/4$ versus $1/2$. The probe instrument here only sees the marked losses and terminal.

**Mode averaging destroys sufficiency, even for the entire scalar profile.** Use a directed chain with one initial arc of capacity $1/2$ followed by three marked arcs. In mode $`S\subseteq\{1,2,3\}`$ marked arc $i$ has capacity $1/2$ if $i\in S$ and one otherwise. The two rivals give equal mode weights to the four even or the four odd subsets respectively. A probe subtracts arbitrary amounts in $[0,1/4]$ on selected marks in every mode. Every prefix flow equals $1/2$ minus the largest selected loss on a member of $S$ in that prefix, with empty maximum zero. Every projection to two membership bits is uniform in both rivals. Thus **all** profiles observed through the scalar projection coincide through order two. With loss $1/4$ on all three, the final scalar value is

```math
\frac14\cdot\frac13+\frac34\cdot\frac15=\frac7{30}
\quad\text{versus}\quad \frac15.
```

Only the even rival includes the empty set. For equal infinitesimal losses the slope ratio is also $3/4$ to one. In the full factorial with final scalar response, the even-minus-odd difference is zero on the seven lower cells and $1/30$ on the triple, so the alternating third difference of that contrast is $1/30$. The inverse normalization cannot undo averaging. Even this split does not identify the actual history that produced the modes.

## I2 · Propagation and susceptibility require a response law

**Directed comparison.** Let $`A_{uv}=w_{uv}`$ (zero for a missing arc), $P=A/d$ for a fixed $d$ above the maximum row sum and $`q=\max_u\sum_v P_{uv}<1`$. For the posited leaky propagation $`z_{j+1}=z_jP`$ on row signals, the accumulated impulse response is $`H=(I-P)^{-1}=\sum_{j\ge0}P^j`$. Then

```math
H_{ox}>0\iff C_x>0,\qquad H_{ox}\le\frac{C_x}{d(1-q)^2}.
```

Both positivity conditions mean a positive path exists. Every walk to $x$ crosses a minimizing cut. Summing weights with one crossing distinguished overcounts walks and yields at most $`\sum_{(u,v)\in\partial^+S} H_{ou}P_{uv}H_{vx}`$, bounded as stated by the row sums. The derivative with respect to $`w_{uv}`$ is $`H_{ou}H_{vx}/d`$ by differentiating the inverse with $d$ fixed. A slack arc in a positive chain can therefore affect propagation while its flow slope is zero. This directed Green operator preserves reachability, with a response scale chosen independently of the foundation.

**Reciprocal comparison.** Only now impose equal capacities $`c_e>0`$ in both directions of each undirected edge on a connected $n$-vertex graph. Use each edge once as a conductance. Let $B$ be signed incidence, $L=B\,\mathrm{diag}(c)B^\top$, $`j=e_o-e_x`$ and $L^+$ invert $L$ on the zero-sum subspace, zero on constants. If $`0<\lambda_2\le\cdots\le\lambda_n`$ are the nonconstant eigenvalues, the effective resistance satisfies

```math
\frac{1}{C_x}\le R=j^\top L^+j\le\frac{n-1}{C_x},
\qquad
\frac{2}{\lambda_n}\le R\le\frac{2}{\lambda_2}.
```

**Proof.** The flow $i=\mathrm{diag}(c)B^\top L^+j$ has divergence $j$. It minimizes $`\sum i_e^2/c_e`$ with value $R$, since the cross term with every divergence-free difference vanishes. Cauchy–Schwarz across a minimum cut gives the lower bound. Cancel opposite flows and remove cycles from a maximum flow. Its simple paths have length at most $n-1$, so its total absolute edge flow is at most $`(n-1)C_x`$. Divide by $`C_x`$ to get a unit flow, use $`|i_e|\le c_e/C_x`$ for this competitor and sum. The spectral bounds follow by expanding $j$ of squared length two. A single edge and an equal-weight path attain the respective flow bounds. Compare the variational setup in [Rossignol, §2](https://arxiv.org/abs/1206.3856). Reversing a lone directed edge preserves its unoriented picture while killing the forward capacity, ruling out unconditional symmetrization.

The [HIGGS response model](../tlica_higgs_phenomenological_mass_2026-10-21/FORMALISM.md) concerns another observable. For $M\ddot y+\Gamma\dot y+Ky=J$ with positive scalar coefficients and a known constant step from rest, equilibrium $J/K$, initial acceleration $J/M$ and initial right jerk $-\Gamma J/M^2$ separate stiffness, inertia and drag if $J\ne0$. Holding the graph fixed leaves these coefficients free without an extra coupling law. As in the [SUCC inverse on the complement of the nullspace](https://github.com/femboy2112/SUCC/blob/4f36fefefd779962d8dd1f76a36e103bd8972408/docs/GEOMETRY_FRONTIER.md), a small graph gap permits large response for some drives, while a drive orthogonal to the low mode avoids that contribution.

## I3 · A sharp bound when identity weights change support

By File 3 §8.9, $f$ and $b$ are profiles. They equal one at the anchor and lie in $[0,1)$ on each of $n$ fixed non-core coordinates. Work on the latter, with $`W(t)=\mathrm{diag}(\rho_i(t))`$ measurable with entries in $[0,1]$, $`r=\|\Delta\|_{W}`$, $V=\tau r$ and $\Delta=f-b$ in the ambient signed vector space. Every admissible profile pair satisfies $`|\Delta_i|<1`$ and $r\le\sqrt n$. Follow the primitive tracking law on **all** coordinates including weight zero. On smooth pieces the product rule gives

```math
\frac{d}{dt}\frac{r^2}{2}
=\Delta^\top W\dot f-\gamma r^2+\frac12\Delta^\top\dot W\Delta.
```

A cut switch need not be differentiable. The finite minimum formula makes each profile coordinate absolutely continuous along absolutely continuous capacities, so the identity still holds almost everywhere there. At an instantaneous graph switch with continuous mismatch, the jump in $r^2$ is $`\Delta^\top(W_+-W_-)\Delta`$. A simultaneous mismatch reset must instead use the two actual quadratic values.

**Theorem I3 · Induced gain.** Prescribe the entire weight path independently of the drive. On $[0,t]$ let $\dot\Delta=u-\gamma\Delta$, $`\gamma>0`$, $\Delta(0)=0$, where $f$ is absolutely continuous with arbitrary integrable $u=\dot f$ satisfying $`\|u(s)\|_{W(s)}\le1`$ almost everywhere. The exact supremum of $r(t)$ in this **ambient linear problem** is

```math
K(t)=\sup_{\|y\|_2=1}\int_0^t e^{-\gamma(t-s)}
\left(\sum_i\frac{y_i^2\rho_i(t)}{\rho_i(s)}\right)^{1/2}ds .
```

Here $0/0=0$ and a positive numerator over zero gives infinity. A common finite gain bound over all times exists exactly when $`\sup_t K(t)<\infty`$. For nonzero initial conditions the extra term is bounded by $`e^{-\gamma t}\|\Delta(0)\|_{W(t)}`$, with the **current** weights.

**Proof.** Variation of constants and the Euclidean dual norm turn the problem into a supremum over $y$ and inputs of the integral pairing $a=W(t)^{1/2}y$ with $u(s)$ times the discount. If an $`a_i\ne0`$ sees zero weight on a set of positive measure, arbitrarily large signed pulses there prove divergence. Otherwise the pointwise supremum is $`h_y(s)=(\sum_i a_i^2/\rho_i(s))^{1/2}`$ by Cauchy–Schwarz. Where $`0<h_y(s)<\infty`$, choose $`u_i(s)=a_i/(\rho_i(s)h_y(s))`$ on positive coordinates and zero elsewhere. Set the input to zero on the remaining times. Truncate by setting this vector to zero wherever its Euclidean length exceeds $N$. The resulting bounded inputs approach the claimed integral by monotone convergence, including divergent integrals. Taking the supremum over $y$ finishes the proof. This is a weighted, time-dependent application of peak-gain duality, cf. [Pearson and Boyd](https://web.stanford.edu/~boyd/papers/ell_one_optimal.html) for the classical discrete scalar setting.

**Transfer to admissible profiles.** On a finite time interval write $`U_t(u)=\mathrm{ess\,sup}_{0\le s\le t}\|u(s)\|_{W(s)}`$. Then $K(t)$ is also the least nonnegative constant in $`r(t)\le K(t)U_t(\dot f)`$ for all absolutely continuous profile paths with bounded drives and zero initial mismatch under this tracking law, with the value infinity if no finite constant works. Equivalently, take the supremum of the ratio for positive denominators (zero for an empty family), counting any positive output at zero input seminorm as infinite gain.

For the upper bound use linearity and normalize by $`U_t`$ when positive. If $`U_t=0`$ and $K(t)$ is finite, arbitrary ambient rescaling forces zero output. For sharpness the proof above used bounded input trials, each with finite ordinary integral. For each trial separately, choose $`\epsilon>0`$ so small that $`\epsilon\int_0^t\|u(v)\|_2\,dv<1/4`$. Set every non-core initial coordinate to $1/2$ and use

```math
f_i(s)=\frac12+\epsilon\int_0^s u_i(v)\,dv,\qquad
b_i(s)=\frac12 e^{-\gamma s}+\int_0^s\gamma e^{-\gamma(s-v)} f_i(v)\,dv.
```

The field stays inside $(1/4,3/4)$ and the baseline is a convex average there. Both anchor values stay one. The mismatch and input seminorm scale by the same $\epsilon$, preserving every ratio and every positive response at zero seminorm. Thus even infinite **gain** is compatible with a uniform absolute bound on mismatch. This sharpness statement assumes these scaled field paths are admitted for the prescribed $W$. A particular coupled graph and field law may allow fewer trials.

**Discriminators.**

- Fixed positive weights give $(1-e^{-\gamma t})/\gamma$. If $W(t)\preceq e^{2\eta(t-s)}W(s)$ for all $s\le t$ and $`\eta<\gamma`$, the bound is at most $1/(\gamma-\eta)$, recovering O-06. The comparison forbids reactivation from a zero axis.
- For $0\le t\le1$, one legal root edge of capacity $t^p/(2-t^p)$, $`p>0`$, yields $\rho(t)=t^p/2$. The ratio inside the square root contributes $(t/s)^{p/2}$. Discount on this interval lies between $e^{-\gamma}$ and one. A uniform induced gain bound holds **exactly for $`p<2`$**, by integrating $s^{-p/2}$. Keeping the weight fixed after one preserves that verdict. Divergence concerns the ratio over admissible trials.
- Even with zero drive, a linear reset $\Delta^+=J\Delta^-$ has a finite bound $r^+\le q r^-$ for all states iff $`J\ker W_-\subseteq\ker W_+`$. Necessity follows by testing null vectors. Sufficiency follows by factoring through $`W_-^{1/2}`$ and taking the finite operator norm on its range. An identity reset can fail this test. A zero pre-switch report can precede a strictly positive reading, even for a small dormant mismatch inside the profile bounds.

**Nonlinear slow feedback.** For coupled paths a maximizing trial in I3 may be illegal. A TLICA application of this variant requires a forward-invariant domain of admissible profiles with fixed anchor. The following dissipation condition alone does not ensure invariance. Suppose instead that global absolutely continuous trajectories satisfy $`\dot b=R_t(\Delta)`$ with $`\Delta^\top R_t(\Delta)\ge\alpha\|\Delta\|_2^2`$ and $f=F(t,G)$ differentiable in a fixed graph chart. Assume

```math
\|\partial_t F\|\le L,\quad \|D_G F\|\le k,\quad
\|\dot G\|\le\varepsilon(c_0+c_1\|\Delta\|_2)
```

in compatible norms, with nonnegative constants. If $`\beta=\alpha-k\varepsilon c_1>0`$, then

```math
\limsup_{t\to\infty}r(t)\le\frac{L+k\varepsilon c_0}{\beta}.
```

Indeed $`d\|\Delta\|_2/dt\le L+k\varepsilon c_0-\beta\|\Delta\|_2`$ almost everywhere, by the chain rule off zero and vanishing derivative almost everywhere on the zero set. Integrate with factor $e^{\beta t}$ and use $W\preceq I$. This controls even rapid reweighting with bounded ambient drive. The inequality is sufficient. Failure of the margin alone proves no instability. A uniformly bounded nonnegative $\tau$ transfers the bounds to $V$. No state of consciousness follows from a value of $V$.

## I4 · Metastable graphs invisible to profile histories

Use the exit-versus-mixing criterion in [Dynamical Substrate](../dynamical_substrate_axioms_2026-09-08.md), distinct from a drifting well in the [historical differential model](../differential_field_model_2026-09-12/WORKING_MODEL.md). Compare the reflected-chain approach of [Beltrán and Landim](https://arxiv.org/abs/1305.5987). Our discrete example can be solved directly.

**Construction and proof.** Include $o\to u$ of capacity $1/2$. In regime $s=+1$ add $o\to x$ of capacity $1/2$, in $s=-1$ add $u\to x$ of that same capacity. An independent leaf $o\to z$ has capacity redrawn uniformly from $`\{1/4,1/2\}`$ each step. Flip $s$ independently with probability $`0<p\le1/2`$ per step. The four-state chain is irreducible. Within a regime the leaf mixes exactly in one step even conditional on survival. The probability of no exit for $k$ steps is $(1-p)^k$, giving mean residence $1/p$. As $p\downarrow0$, residence divided by local mixing time diverges and the rescaled exit time has exponential survival $e^{-t}$ by taking $k=\lfloor t/p\rfloor$.

Yet the unperturbed profile always has $`\rho_u=\rho_x=1/3`$ and only the independent leaf varies. For matched initial leaf laws, **every finite profile history has the same law** as in an independent redraw of the regime or a frozen regime. On a marked copy, weaken $o\to u$ by $1/4$. Then $`\rho_x`$ remains $1/3$ in the direct case and falls to $1/5$ in the chain. Repeated non-invasive copies would reveal the transition law in distribution. Irreversible probes of an actual process need a new transition model.

**A second route with a price.** On the $x$ coordinate use the extra field coupling and centered baseline

```math
f_{\mathrm{actual},j}=\frac12+\frac{s_j}{4},\qquad
b_{\mathrm{actual},j}=\frac12+\frac{b_j}{4}.
```

Keep other non-core coordinates matched at $1/2$ and both anchor values at one. This jump model is separate from I3’s continuous-drive estimate. With piecewise constant field and unit-time tracking the centered coordinate evolves by $`b_{j+1}=a b_j+(1-a)s_j`$ for $a=e^{-\gamma}$, allowing $a=0$ as a discrete limit. For $`|b_0|\le1`$ both actual coordinates stay in $[1/4,3/4]$. The squared actual mismatch on $x$ is $`(s_j-b_j)^2/16`$. In stationarity put $\lambda=1-2p$. The dynamics gives $`c=\mathbb E[s_j b_j]=\lambda(ac+1-a)`$ and $`v=\mathbb E[b_j^2]=a^2v+2a(1-a)c+(1-a)^2`$. The stationary baseline exists by the absolutely convergent geometric sum of past signs. Solving yields

```math
\mathbb E[(s_j-b_j)^2]=1-2c+v=\frac{2(1-\lambda)}{(1+a)(1-a\lambda)}.
```

This increases strictly with $p$ for fixed $`0\le a<1`$. If only a scaled magnitude is observed, unknown gain or a changed field map can confound that inference. The fast tracking law contracts at factor $a$ for a shared drive. The slow regimes come from the specified graph dynamics, never from that contraction alone. This proves a metastable realization, leaving its endogenous origin and any human application open.

## I5 · When the complete covariance still cannot locate the delay

[Caloris](CALORIS.md) distinguishes a delayed response from its source. The same problem occurs even with a known two-state architecture. Continue I4 in stationarity with $`0<a,\lambda<1`$ and assume an additional **signed**, noiseless record $`Z_j=g(s_j-b_j)`$ with fixed unknown $`g>0`$. The gain absorbs the factor $1/4$ from the centered coordinates. A sign is additional information beyond a nonnegative magnitude.

**Theorem I5.** Two parameter triples $(a,\lambda,g)=(4/5,3/5,3)$ and $(3/5,4/5,4)$ give identical means and autocovariances at **all** lags. Yet the joint distribution of two consecutive signed readings identifies $p$ and $a$ in this family, even without knowing $g$.

**Proof.** Each centered sign process has covariance $\lambda^{|k|}$ at lag $k$ by conditioning successively on the previous sign. On $|z|=1$ sum the two geometric series for its bilateral covariance transform. The filter taking signs to mismatch has lag series $1-(1-a)z/(1-az)$. Expanding both factors in the output covariance multiplies the input transform by the squared modulus of this filter and by $g^2$. All series converge absolutely. Thus

```math
\sum_{k\in\mathbb Z}\mathbb E[Z_0 Z_k]z^k
=\frac{g^2(1-\lambda^2)|1-z|^2}
{|1-az|^2|1-\lambda z|^2}.
```

Swapping $a$ and $\lambda$ preserves the denominator, and the numerator coefficient in both cases is $144/25$. Fourier coefficient uniqueness proves the equality. This uses the standard [linear-filter spectral identity](https://www.statslab.cam.ac.uk/~rrw1/timeseries/t.pdf#page=21).

In contrast, $`b_j`$ is a weighted average of past signs with strictly positive weights summing to one. Both signs occur almost surely in the infinite past since $`p>0`$. Hence $`-1<b_j<1`$, and the sign of $`Z_j`$ is exactly $`s_j`$. The probability of a sign change is $p$, here $1/5$ versus $1/10$. Conditional on no change, $`Z_{j+1}/Z_j=a`$ exactly, here $4/5$ versus $3/5$. The sign and ratio require temporal pairing and a stable measurement convention. They cannot be read off a covariance. A single observed switch does not estimate a population probability exactly.

**Can the magnitude alone suffice?** Yes, under a specific measurement law. Let $`Y_j=|Z_j|`$. This can model $V$ only under extra assumptions such as one active mismatch and constant positive $`g=\tau\sqrt{\rho_x}/4`$. The zero point must be known and readings noiseless. The update gives

```math
Y_{j+1}=\begin{cases}
aY_j & \text{without a switch},\\
2g-aY_j & \text{with a switch}.
\end{cases}
```

Since $`0<Y_j<2g`$, arbitrarily long constant runs place positive probability arbitrarily near zero. Appending a switch puts mass arbitrarily near $2g$. Thus the essential supremum of the marginal law is $2g$. Whenever $`Y_j<g`$, crossing above $g$ is equivalent to a switch. Consequently

```math
p=\mathbb P(Y_{j+1}>g\mid Y_j<g),\qquad
a=Y_{j+1}/Y_j\quad\text{on }\{Y_j<g,\ Y_{j+1}<g\}.
```

Both conditioning events have positive probability. These are statements about the **population law**. A short observed maximum is not the essential supremum. With unrestricted positive time-varying gain, any strictly positive finite target sequence can be matched by taking the gain at each step equal to that target divided by the latent absolute mismatch. This defeats identification from magnitudes without a scale model.

## Receipt, limits and next test

Run from the repository root with `python3 -I research/principia_observatoris/identitas.py`. The [witness](identitas.py) uses integer and rational arithmetic. Its JSON records the factorial responses and moment outputs. A mismatch raises an exception. Each predicted cell must agree exactly, while the single-probe, parity and hidden-axis rivals must split in the stated direction.

| Status | Scope and discriminator |
| --- | --- |
| Disclosed | I1–I5 follow under their respective hypotheses. The probe design, switching example and moving-weight criterion are applications and syntheses. No literature priority claim. |
| Observed | 2,187 four-vertex capacity assignments, 78,125 weighted subset forecasts and 256 further forecasts on a six-vertex cycle example. Augmenting paths check cut minima and realized losses. All eight parity cells evaluated. |
| Observed | 64 directed support checks, 38 connected reciprocal resistance checks, 243 discrete scalar endpoint comparisons, zero-support controls, dyadic lower-bound inputs and nine four-state moment solves. I5 checks 17 common lags by direct recursion, rejects a wrong-gain control and tests signs, ratios and the magnitude threshold at known gain on 64 length-six histories per rival starting at zero centered baseline. The pulse and endpoint trials use ambient units before scaling. Discrete checks do not certify the continuous theorem. |
| Refuted | Universal sufficiency of singleton probes, of pairs after averaging, of a pre-switch seminorm or of passive profile histories for identifying metastability. All-lag covariance alone cannot distinguish the I5 rivals. |
| UNVERIFIED | Identification from noisy, nonrepeatable perturbations. No calibration here establishes that a particular human realizes these graph variables. |

**Next discriminator.** Use held-out graphs with a known cut gap and controlled errors on measured capacities. For a step $h$ below the gap condition, each singleton or pair slope is an integer. If both capacity readings err by less than $h/4$, rounding the loss divided by $h$ is exact by the triangle inequality. Outside that regime retain ambiguous edges. Compare forecasts against a mode mixture, a changing graph during the probe and a fixed graph with observation noise. A triple discrepancy without verified marks, gap and repeatability cannot by itself distinguish those explanations.
