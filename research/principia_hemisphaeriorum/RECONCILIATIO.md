# Principia Reconciliationis · Who can still change the outcome?

[Volume](README.md) · [Frames F1–F7](../principia_observatoris/FRAMES.md) · [Deadlines D1–D3](../principia_observatoris/DEADLINES.md) · [Coordination E1–E4](../principia_observatoris/COORDINATION.md) · [Replay](reconcile.py)

One team says “covered” when the change has been posted. A second uses the same word when an affected person has a workable alternative. Suppose both statements are true under their own definitions. If the second team checked last week's plan, **even perfect translation can produce a false claim about today**. Repair needs a common event, a warranted interpretation and a remaining power to act. Losing any one changes the problem.

## R1 · From a possible account to a warranted account

Use the finite carrier of [C1–C3](../principia_observatoris/CARRIER.md). A marked history includes event, source family, time, version, legal domain, raw observation, path of translations, permissions and any hidden alternatives relevant to future actions. For each live source model $`s`$ let $`H_s`$ be its admissible joint histories. Preserve alternative source models until calibrated away. At an authorized transcript $`z`$, form

```math
K(z)=\{(s,h):h\in H_s,\ Z_s(h)=z\}.
```

Here $`Z_s`$ includes only the actually available evidence and any explicit unavailable markers. Raw and translated reports are separate columns. For a coordinator with private evidence, intersect with its local evidence cell. Do not put a private column into a public transcript for free.

* A simultaneous realization exists iff $`K(z)`$ is nonempty. Empty means reject the proposed assembly and inspect the source map.
* A single answer for target $`T_s(h)`$ is warranted relative to that family iff $`K(z)`$ is nonempty and its target image is a singleton. This is the factorization test on a disjoint union tagged by source. Necessity follows by identical inputs. Sufficiency follows by choosing the common value. Apply to the target **including** provenance if attribution is required.
* For a set of acceptable outputs $`E_s(h)`$, replace singleton by nonempty intersection across the cell. Ranking, rights and refusal can restrict these sets. Equal evidence does not force equal values. Two parties can also prefer different members of a nonempty intersection.

These are tests relative to a declared support and reliable collection. **Source adequacy in reality needs an external check** that the actual generative history and relevant failures are covered. A copied source stamp cannot provide that check. Removing a false source by independent calibration can justify a stronger claim. Deleting an inconvenient source from the model produces the same narrowing on paper.

**False gluing.** On marked dates 0 and 1, let the only realized pairs (posting passed, route usable) be $`(1,0),(0,1)`$. The first observer reports a genuine pass from date 0 and the second a genuine pass from date 1. Both reports can coexist as a two-date history. No single date supports the assembled $`(1,1)`$. Conversely the pair may be possible yet uninformative about which source produced it. F1's common label, F2's consistent section, realized support and identified explanation are four different tests.

**Restricted Yoneda.** Represent a cultural convention by a finite labeled transition table of permitted requests, outcomes, disabled actions and amendments. Restrict the [F6 nerve](../principia_observatoris/FRAMES.md) to tests a speaker can lawfully access. For example the bare-state and public-label probes see identical pending and revised states under two charters. An edge for “appeal acknowledged” returns to pending in one, moves to revised in the other. Retain state labels and both endpoint inclusions. Naturality would have to send the loop to a loop, so the identity matching fails. F6's complete elementary family recovers finite relational structure up to isomorphism. A list of frequencies, an unmarked word or a restricted sample of conversations need not contain those maps. This is the limit of transport from [Affective Yoneda](../affective_yoneda_2026-11-07/FORMALISM.md).

## R2 · A criterion for correction under private information

Here is one way to combine the separate deadline, edit and information tests. Work with finite histories at dates $`0,\ldots,N`$, perfect recall of eligible local information and a fixed, known protocol. At each date, each participant $`i`$ has local history $`r_i(h)`$ including the public prefix. A **prescription** is a table $`p_i`$ from such local histories to actions, including messages, holds, refusals and self-edits. Commit in advance to the tables as functions of public history. Hidden changes in consent, clocks, memory, capacity, grant and context live in the history. A tuple $`p`$ is safe at $`K`$ if in every member its local evaluation is authorized and jointly legal, pays costs and meets all requirements due now. A required reversible shared edit must satisfy F4 on the affected domain, simultaneously for the still possible sources as in F4a. A one-way amendment with no undo promise needs its own weaker contract.

For each safe tuple, apply it in **every** possible history, extend by every permitted environmental outcome and split the extensions by the next public observation $`o`$. Write $`K_{p,o}`$ for the nonempty resulting cells. Insist every allowed move has a successor, including an explicit failure state when appropriate. Hidden private observations remain inside each cell. Let $`W_N(K)`$ mean that a safe terminal tuple exists, meeting final targets including any required R1 reports. Then

```math
W_t(K)\iff
\exists p\ \mathrm{safe\ at}\ K\quad
\forall o\ \mathrm{attained},\ W_{t+1}(K_{p,o}).
```

**Theorem.** This test is necessary and sufficient for a deterministic, decentralized, source-relative guarantee through the deadline at every initial nonempty public cell. Terminal claims must be true on every compatible history. If issuing a public certificate requires a common decoder, require identical certificate outputs on the corresponding public cell.

**Proof.** Restrict a successful policy to the current prefix. Its local tables are admissible, and failure on any next prefix would yield an allowed losing history. Conversely choose a witnessing tuple and splice in one winning continuation per attained public observation. Everyone knows that observation. Inside a branch every action still uses only the owner's local history. Backward induction proves both directions. A choice of a different table per *hidden* history would break this proof. If recall is forcibly erased, encode the actual machine and check identical prescriptions wherever the controller must forget, or enumerate full controllers up front. A public planner remembering erased prefixes can otherwise smuggle information back.

This finite specialization draws on [strong planning under partial observability](https://doi.org/10.1016/j.artint.2006.01.004) and [common-information prescriptions](https://arxiv.org/abs/1209.1695). No tractability claim. If the last action is an unconstrained additive scalar repair, its exact feasibility within a cell is E1's cycle test. With linear pooled controls and fixed observations D1 gives a simpler criterion. E3's message coloring still has to fit the actual direction and date. An institution may retain a quotient only if future tests, local information, authority and outcomes survive the compression. A sufficient check is to retain a bijection of eligible local cells, the same safe tables and corresponding successor cells recursively. Then induction preserves $`W`$. A shared status alone can fail F5.

## R3 · The extra bit that corrects the source

Use all eight triples of bits $`(x,y,c)`$. A sees a posted switch $`x`$ and the current dictionary convention $`c`$. B sees the raw relational flag $`v=y\oplus c`$ where $`y`$ is the underlying exception. The required joint decision is $`z=x\oplus y`$. The flag's transport is XOR by $`c`$. Both people must return $`z`$ in their own records. The stronger contract also requires both to record $`c`$ correctly. Bits are noiseless, one named sender per public slot, schedule fixed in advance, no timing channel. No change of the inputs is allowed. The recipient can use their own report.

**Sharp cost.** The decision takes two bits and the source-aware record takes three. B sends $`v`$ and A sends $`a=x\oplus c`$, after which $`a\oplus v=z`$. To record the convention too, A sends $`c`$. Necessity follows by fixing A's input and varying $`v`$, which requires a B bit. Fixing B's input requires distinguishing two values of $`a`$ for the weak task or all four values of $`(a,c)`$ for the strong one. Replies from B cannot increase the number of transcripts at fixed B input beyond two to the power of A's slots. This proves both bounds even for interactive coding.

| Schedule and conditions | Shared decision | Decision and source |
| --- | --- | --- |
| A then B | Yes | No |
| A then B then A | Yes | Yes |
| A then A then A | No | No |
| A then B then A, with A restricted to messages factoring through $`a`$ and public history | Yes | No |

The last line follows from flipping $`x,c,y`$ together. Both $`a,v`$ and the decision survive. The source flips. A prohibition on distinguishing those two A inputs survives any amount of such messaging. If the last A bit is permitted only after an authorized self-review, and the review consumes one extra slot, a four-slot schedule of review, A, B, A suffices. For a three-slot deadline either the review or one indispensable bit is lost. **Mode B** here is a self-directed change in what one is prepared to inspect or express. The toy charges one step for a successful change, assumes it is possible, and gives it no power to override a veto. A hold can be the only safe choice. It does not earn a completion point.

**Wake and path.** If the dictionary toggles between emission and interpretation and the decoder uses the current key on an old flag, the decision flips. Repair needs the emission version or the intervening parity. In an append-only stream with $`A_t`$ new independently relevant amendments at tick $`t`$ and capacity $`C_t`$ to reconcile oldest first, the outstanding count after service is

```math
B_t=\max(0,B_{t-1}+A_t-C_t)
=\max_{0\le j\le t}\sum_{k=j+1}^{t}(A_k-C_k),\qquad B_0=0.
```

Expand the recursion, including the empty sum. With sustained excess arrivals the count diverges. To clear all work through $`t`$ by date $`t+d`$ requires and suffices that subsequent capacity through that date cover $`B_t`$, by oldest-first service. This can fail with balanced long-run averages. A compressed parity header defeats this count if only the final toggle matters. Conversely, a flip followed by setting a flag to zero and the opposite order give different final flags. Counts then lose the path. This sharpens [semantic wake drag](../semantic_wake_drag_2026-09-26/README.md) only for stated service and compression rules.

## R4 · When a false attribution becomes easier to keep

Adapt the [earlier evidence filter](../facts_feelings_dissonance_2026-09-28/README.md). Under a false commitment, independent source families yield contrary signs with probability $`p>1/2`$ and confirming signs otherwise. A symmetric rival reverses those probabilities. A naive observer adds or subtracts the usual log likelihood increment $`L=\log(p/(1-p))`$ on retained evidence, ignores selection, retains confirmations always and contrary signs with probability $`r`$. Expected drift **toward the false commitment** per opportunity is $`L(1-p-pr)`$. Suppose a share $`b`$ of independent opportunities instead receives a consented protected review retaining both outcomes, the rest using $`r`$. Negative drift occurs iff

```math
r+b(1-r)>\frac{1-p}{p}.
```

This follows by conditioning. For $`p=3/4,r=1/5`$ the strict threshold is $`b>1/6`$. A selection-aware observer with observed missingness has a different likelihood. A family guarantee across time requires more. For independent opportunities and time-varying conditional rules, if conditional drift is at most $`-\delta<0`$ in every history, bounded martingale differences imply eventual negative average drift almost surely. Indeed the centered increments have orthogonal cross terms and bounded variance. Chebyshev along square times has summable error probabilities, so convergence holds there by the first Borel–Cantelli lemma, and bounded increments fill the gaps. Otherwise persistence can be a transient, an endogenous filter or genuine lack of new evidence.

Model identity-linked suppression as a **hypothesis** $`r=r(\rho,\mathrm{context})`$. Fix facts and reverse the favored label, then independently vary evaluation privacy, source visibility and the ability to decline. Log offered, accepted, retained and actually used tests. A family of copied endorsements supplies one draw. Uncertain dependence requires recomputing over rival source partitions. The same pattern can arise from access costs, real differences in reliability, disagreement about stakes or a legitimate refusal. The equation does not diagnose any of these. Under asymmetric power, restore a protected channel or postpone the irreversible step if authorized. An institution that can listen but cannot be corrected still fails the stronger contract.
