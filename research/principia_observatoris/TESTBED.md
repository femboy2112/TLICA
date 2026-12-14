# VIII · Principia Verificationis — Which question did the probe buy?

**Research model.** A reader can ask for a serial number or spend the same unit on a measurement that becomes useful only after a partner calibrates it. The serial number splits the most candidate worlds. Buying it first can use the only unit that would have made the target knowable before a deadline. If the task changes to identifying the generator, the same purchase is essential.

## Experiment contract

This is an assistant-designed finite construction following [O-01, O-02 and O-10](../principia_observatoris_cucc_2026-12-14/FORMALISM.md). All identities, events, instruments and histories are synthetic. World truth is outside the policy. Recovery means a certificate valid on every remaining candidate, with the true generator included. A lucky guess earns no certificate. Agent A must certify the target, the installed generator, or both. Agent B can transmit a calibration subject to separate permission, readiness, time and erasure constraints.

**Design and challenge sets fixed before the first execution.** Enumerate every hidden state. The development panel uses 2 addresses and 3 serials at partner and context settings 00, 01, 10. Challenge panels use 3 addresses with 5 serials and 4 addresses with 7 serials, both at all four settings, including the unseen joint setting 11. No parameter fitting or random split. Compare a fixed transported decoder against untransported copying and the two functions on the missing corner consistent with the three training settings. Verify the law on all budgets 0 through 8, prior practice counts 0 through 3, erasure probabilities 0, 1/3 and 1, and all three tasks. No phasor or probability of truth is needed.

**Pass.** Explicit information-state search must equal the derived deadline law. Direct pair counts must agree with partition counts. Correct transport must recover every held-out target. Greedy must lose target certification at the sharp deadline for a working relay. A simpler rule with the right calibrated sign should tie the transported decoder. If so, reject any claim of special predictive power for the larger architecture.

**Fail.** A silent wrong certificate, a broken mutation control, or one discrepant rational result defeats the corresponding statement. Distinct frame laws fitting the development panel alone are **ambiguous**. A missing factorial cell blocks the corresponding contrast. A failed or unexecuted relay carries no calibration value. An empty candidate fiber is conflict. Agreement inside a family excluding the true source cannot certify the actual source.

## The common event and the two histories

Fix integers $`n>k\ge 2`$. A world is $w=(y,j,c,u)$ with target bit $y$, address $`0\le j<k`$, polarity bit $c$ and serial $`0\le u<n`$. All $4kn$ combinations occur. The outside source map for the raw content returns the singleton containing device $(j,c,u)$. The source task identifies this installed device even when R is never taken. A certificate of provenance for an **executed** reading would additionally require the R journal entry and would cost the same as the joint task here. Source adequacy also requires the correct event and calibration relation. Neither the serial alone nor the target identifies this device. The outside oracle labels synthetic rows for scoring. The agents receive only the results of paid operations.

The partner setting $a$ and context $b$ are public bits, fixed during each run. They select a coding convention for B. Each run has a common instrument version, local event identifier and frame. The code reuses a local event identifier in separate simulations. A packet from another run is outside that scope. Mark agreement alone would offer no protection against forgery. The episode clock, cutoffs, practice state, raw observations and transported values are separate fields. No field includes a hidden address before its measurement.

| Unit operation | Who receives what | Prerequisite |
| --- | --- | --- |
| R | A reads $r=y\oplus c$ | Raw sensor |
| D | A receives a renamed copy of $r$ | R retained |
| Z | A receives serial $u$ | Registry |
| J | B reads $j$ | Address interface |
| K | B uses the retained key to read $v=c\oplus (ab)$ | J retained |
| P | B attends to one practice event | One tick |
| T | A receives the marked $(j,v)$ packet or sees an erasure | J, K, readiness, channel and permission |

Each measurement may be taken at most once. P and failed T may repeat. The only B-to-A data channel is T. No free side channel through timing, action choice, erasure or refusal is allowed. A schedule may depend on successful delivery, failed attempts and public counters. An address directs K locally. No scheduler sees the outside oracle. A successful packet lets A undo the binary frame by $c=v\oplus (ab)$. Each task is assessed on the *same* fixed event. An R obtained from another device is not a paired observation. In the [SUCC contract](https://github.com/femboy2112/SUCC/blob/4f36fefefd779962d8dd1f76a36e103bd8972408/docs/CUCC.md), the ordered physical replay is SUCC, reciprocal search for compatible worlds is FUCC, and the actual marked pair with its surviving fiber supplies a finite CUCC instance. Inverting the report relation alone cannot supply an unpaid K result.

### How the history changes access

Each observer has a distinct root and two directed graphs on actors' own vertices $I,p,q,x$. The two paths to the content are $I\to p\to x$ and $I\to q\to x$ with capacities $(1,w)$ and $(s,1)$ respectively. The two modes use $s=(1/8,1/2)$ for A and $s=(1/4,1/8)$ for B. A starts with one previous practice event and keeps that history. B has $h$ previous events. A practice event has full focus and unit contact with the practice content. It writes only the $p\to x$ edges using $w^+=w+\alpha(1-w)$ from zero, with $\alpha=(1/2,1/4)$ and no decay. This is one discrete instance of [File 3, §§7.2 and 8.4](../../foundation/3_formal_apparatus.md). Each practice action changes the standing graph, whose weights remain fixed during measurements.

In each mode, the disjoint paths carry $C=w+s$ and cutting the two bottleneck edges attains that capacity. Thus $\rho=C/(1+C)$. The testbed checks all four rooted cuts. Readiness is the **stipulated** condition $\rho^{B,1}\ge 1/2$. Since $w=1-2^{-h}$ in this mode, the additional practice required is $d=\max(0,2-h)$. This is a deliberate coupling to a filter in the toy model. No universal psychological threshold, identity valuation, truth criterion, consent rule or human time scale follows. A scalar history counter with the same threshold predicts these episodes equally well. To distinguish the graph from that rival, change the capacity of the second path at fixed history.

## V8.1 · Sharp cost of knowing what and knowing from where

Assume a permitted working channel and a known coding convention. Let $L$ count all remaining units. T independently erases with probability $p$ per attempt, independently of the world. Let $`r_*=3`$ for either task alone, $`r_*=4`$ for their conjunction. The maximum probability of earning the specified certificate by the deadline is

```math
V(L,h)=1-p^{\max(0,L-d-r_*)},
\qquad p^0=1.
```

**Proof.** To certify $y$, A needs R. Without it, flipping $y$ alone preserves every accessible reading. A also needs the calibration. Without delivery, flipping $y,c$ together preserves R, D and Z. The protocol requires J and K before T and at least $d$ practices. Thus three measurement units are necessary. For the source, serial variation forces Z and changing the address leaves A's local data unchanged before delivery. J and K are again prerequisites. For both tasks the union R, Z, J, K is necessary. These indistinguishable alternatives exist at every possible report because support is full. Counting only the prerequisites leaves at most $`\max(0,L-d-r_*)`$ opportunities for successful delivery on a certifying run. Buying the required probes, then retrying until success or timeout, attains the bound. Every success certifies the requested task by direct decoding. For $`0<p<1`$ a positive chance of failure remains at every finite deadline. At $p=0$ even one feasible attempt suffices.

**Dependence control, added after the initial experiment.** For a world-independent sequence of potentially correlated erasures indexed by attempt, replace $p^m$ by the probability that the first $m$ attempts all fail, including probability one for the empty prefix. The same lower bound on prerequisites and the same schedule work. This statement requires the loss process to ignore scheduling times and hidden values. A common latent outage with marginal loss $1/3$ gives success $2/3$ for every positive attempt count. Independent losses give $8/9$ at two attempts and $242/243$ at five. The [receipt](testbed.json) enumerates every binary loss word of lengths one through five in both models and checks the potential-attempt marginals. Identical one-step quality can conceal sharply different returns to another attempt.

### Matched histories and an unreachable limiting threshold

A second follow-up varies only the first-mode capacity $s$ of B's $I\to q$ edge. After $m$ more practices, delivery readiness is equivalent to

```math
1-2^{-(h+m)}+s\ge 1
\quad\Longleftrightarrow\quad 2^{-(h+m)}\le s.
```

For $`s>0`$ the proof of V8.1 still applies with $d$ the least nonnegative integer $m$ meeting this inequality. At $s=0$ the limiting profile touches the gate but no finite practice opens it. Finite certification then has value zero for all three tasks. This is a concrete difference between a formal limit and an attainable state. A strict inequality at the gate would change the answer even for positive dyadic capacities.

In the largest panel with $h=1$, perfect transmission and four units remaining, changing $s$ from $1/4$ to $1/2$ changes target certification from impossible to certain. The receipt includes six settings over budgets 0 through 8. Counting prior events alone fails on this expanded design. A counter given the second capacity as well implements the same threshold exactly. This isolates the extra input required within the model, while leaving the choice of psychological mechanism open.

### V8.2 · A greedy reversal

For unresolved unordered pairs $M$ from [O-10](../principia_observatoris_cucc_2026-12-14/FORMALISM.md), a unit probe splitting $N=4kn$ worlds into $s$ equal groups removes

```math
\binom{N}{2}-s\binom{N/s}{2}
=\frac{N^2}{2}(1-1/s).
```

A scheduler scoring immediate distinctions in the union of local journals ranks Z strictly first since its $n$ outcomes exceed the $k$ of J and the two of R. P makes no immediate distinction, and K, D and T are initially unavailable. At $L=4+d$ even the best continuation after Z achieves zero target certification. The target schedule earns $1-p$. The very same Z is indispensable for source certification. This counterexample holds for every $`n>k\ge2`$ and gives a strict loss for every $`p<1`$. It refutes the promotion of **all-world pair reduction per unit** to a universal decision rule. A task-specific rule that just pays the required prerequisites ties the optimum.

[Golovin, Krause and Ray, §3 (2010)](https://proceedings.neurips.cc/paper_files/paper/2010/file/1e6e0a04d20f50967c64dac2d639a577-Paper.pdf) study equivalence class determination with expected cost and class-sensitive weighted edges. Here the classes are target fibers, source fibers or their intersection. The specific counterexample compares an all-pairs heuristic against deadline success with keyed access and paid communication. It leaves their approximation result untouched. The mathematics uses standard decision trees, finite partitions and dynamic programming. Priority for a general algorithm is neither needed nor claimed.

## V8.3 · Which provenance did the ablation remove?

Assume full permission, readiness, sufficient budget and successful delivery whenever T is legal. Consider four acquisition families R (including its D copy), J, K, Z with binary presence indicators $r,j',k',z$. K uses the address from J. Distinct acquisition families do not imply independent evidence. In particular J enables K, D is deterministic given R, and all probes concern the same event. Each factorial cell has three views.

- **Post-processing** removes fields from an already paid joint record. A retained raw K value can still decode polarity with its frame after dropping J. This presupposes the earlier lawful acquisition.
- **Pooled rerun** removes the family's acquisition tool before the experiment and counts the union of both journals. Without J the K operation is illegal, even if the K tool remains.
- **Rerun at A** counts only what reaches A under the protocol. Without K, T cannot send J. The test compares the predicted local fields with actual replay for every acquisition mask.

In both rerun views the target indicator is $rj'k'$, the source indicator is $j'k'z$, and the joint indicator is $rj'k'z$. This follows from the indistinguishable alternatives in V8.1. On the full binary design, the alternating contrast over each minimal required set is one with other factors absent. Over all four factors the contrast is zero for each individual task and one for joint certification. Indeed each missing required factor zeros the product, and a redundant factor cancels between opposite settings. The script rejects an incomplete factorial. These contrasts diagnose the protocol, including prerequisites. They do not identify a human interaction mechanism.

For the 60-world panel, the [raw cells](testbed.json) use bit order R, J, K, Z. Empty observation leaves 1,770 pairs. R, J and Z eliminate 900, 1,200 and 1,440 pairs respectively. Leave-one-family-out results are below.

| Removed | Retrospective pairs | Pooled rerun pairs | Rerun pairs at A | Target at A | Source at A |
| --- | ---: | ---: | ---: | --- | --- |
| Nothing | 0 | 0 | 0 | Yes | Yes |
| R with D | 30 | 30 | 30 | No | Yes |
| J | 60 | 150 | 150 | No | No |
| K | 30 | 30 | 150 | No | No |
| Z | 120 | 120 | 120 | Yes | No |

After dropping J retrospectively, the target **still** resolves. Removing the key prospectively destroys that capacity. Removing K leaves J in B's private journal. The pooled view has R, J and Z, whereas A sees only R and Z. Pooling changes the unresolved pair count even where it leaves both certificate decisions unchanged.

### Coordinates and wrongful certainty

Use the empirical content “the raw report is correct” in the concrete trace $(y,j,c,u)=(0,1,1,2)$ at setting 11. The raw bit and its copy both read one. A model restricting every generator to $c=0$ certifies the wrong target internally. In the 112-world panel, A has 28 candidates in that restricted model after R and D. Z reduces them to four. Neither B’s private measurements nor the first erased relay changes that count at A. The arriving calibration contradicts all four. Restore the omitted source family before updating. The report alone never entitled the observer to exclude it.

The [path controls](testbed.py) use a deliberately narrow convention with three cases. These are raw content alone, a consistency check, and a consistency check plus calibration. A standalone calibration without the copy is a valid route to the target in V8.1. It lies outside this particular layered $\phi$ experiment. The code rejects that input instead of declaring $\phi$ undefined. A consistency check requires R and D. A second check compares the implication of the calibration with the raw claim, using J, K and T. Depth $`n_\phi`$ counts the indexed perspective step plus declared verification layers available in toolkit closure, distinct from ticks and repetitions. This convention reserves the unique structural cogito position in [File 1, §2](../../foundation/1_foundations.md). The first layer tests $`q_1=1_{D=R}`$, which always gives one. It is a deliberately uninformative coherence test. The second uses $`q_2=1-c`$. For these diagnostic panels A has one historical event and $\vec\rho^A=(5/13,3/7)$ at the tracked node. The phenomenal availability flag for the content is set to one. Neither value licenses any answer.

- The true outside map selects the singleton generator, with stipulated contact $\kappa=\chi$ there. Contact intensity is independent of whether the report agrees with the target.
- Closure lists what the tools can construct. $Q$ lists applicable probes in this context. On the available probes use weights proportional to $(1,\kappa f)$ for binary focus $f$, extending by zero outside $Q$. Effective weight, permission, attempts, retained results and execution remain distinct. Equal weights can conceal a blocked channel versus a permitted but unfocused probe.
- With a path and all positive-weight probe results, report the symbolic pair $`(n_\phi,\epsilon)`$ for $`\phi=1-n_\phi\delta-\epsilon`$ with $`\epsilon=\sum_i\mu_i(1-q_i)`$. Zero-weight components require no result. The receipt distinguishes **undefined** for no constructible verification path in this toolkit from **withheld** when a required result is missing. These values implement the Tier 3 form of [File 3, §7.3](../../foundation/3_formal_apparatus.md) using the [EPIC pathway distinctions](../tlica_epic_path_geometry_2026-10-03/FOUNDATION_EXTENSION_GATE.md).
- With only the consistency layer, the false claim obtains $1-2\delta$ in the deliberately weak convention. Full contact and focus after delivery give $1-3\delta-1/2$ while the target becomes exactly recoverable. With contact $1/2$ the error term becomes $1/3$. This comparison concerns a fixed false claim under changing probes. It separates verification depth, coherence, achieved discrimination, source adequacy and independence. No single total score is computed.

### Frame holdout

On settings 00, 01 and 10, the laws $v=c$ and $v=c\oplus(ab)$ are observationally identical. No rule learning only from these cells can certify the fourth. In the challenge panels, untransported $r\oplus v$ fails on all 172 worlds at 11 and succeeds at the other three settings. Its full partner-by-context contrast in error rate is one. The stipulated transported rule recovers the 688 challenge rows. A simpler Boolean lookup using the same calibration also gets every row right. Copying R directly misses exactly half. The extra information comes from the calibrated relation. Its sign must be supplied or tested at the missing corner, for example with a trusted known-polarity device. The challenge rows are fresh structural controls from the same synthetic specification, with no independent sample of human behavior.

**Why the sign matters even with unlimited retries.** At the same public setting 11, allow an unknown bit $\theta$ with $v=c\oplus\theta$. The two triples $(y,c,\theta)$ and $(1-y,1-c,1-\theta)$ at fixed address and serial give identical R, D, J, K and Z. Every paid replay has the same visible trace under matched erasures, while both $y$ and the generator polarity differ. Thus neither certificate is attainable at any finite budget in this widened model. The witness checks the wrong-convention twin for all 172 challenge worlds at 11.

## Execution and scope

Run from the repository root with Python 3. The default execution compares the entire recomputed receipt with [testbed.json](testbed.json) and raises on mismatch. The second command streams the full machine-readable record.

```sh
python3 -B research/principia_observatoris/testbed.py
python3 -B research/principia_observatoris/testbed.py --emit
```

The [implementation](testbed.py) uses exact fractions. The [Fellowship](https://github.com/femboy2112/SUCC/blob/4f36fefefd779962d8dd1f76a36e103bd8972408/docs/CUCC.md) assigns operational checks. Frodo replays the legal event sequence, Sam retains the marked clocked journals, Sméagol groups all candidate worlds by reported values, Gollum challenges the grouping by direct pair enumeration and corrupted inputs, the Ring records surviving ambiguity, and Gandalf searches lawful schedules. The Aletheia Interferometry diagnostics are predictive overlap, family normalization, paired retrospective and prospective deletions, and complete factorial contrasts. The labels do not provide independent witnesses.

The deadline search enumerates reachable paid operation sets and both erasure successors. It can merge schedules with the same flags, remaining time and graph state here because observations commute once prerequisites hold, loss is independent, and all fibers have the same number of remaining task values at a fixed mask. The code checks this last symmetry. Full raw rows are retained for each frame. Deadline search and family tables run once per panel since changing frame merely permutes the binary K alphabet. This reduction would require rechecking with biased support or action-dependent losses.

| Claim | Status and evidence | Verdict-changing test |
| --- | --- | --- |
| V8.1–3 | **Disclosed** in the finite model by the lower bounds, schedules, symmetry and full-support products above | Admit a second communication channel, a costly key inferred from history, or a restricted support |
| Numerical law and partitions | **Observed** on 760 world-frame rows, 972 deadline comparisons and three 16-cell family designs. Separate counting algorithms and lookup tables share one specification | Change the channel and independently derive the new policy |
| Copy or untransported rule suffices | **Refuted** by the false-claim trace and held-out setting 11 | Recalibrate using a new physical or synthetic standard |
| Larger architecture uniquely predicts these outputs | **Refuted** by the calibrated Boolean rival and a counter with the second capacity | Try another topology while preserving both inputs |
| Human extension | **UNVERIFIED**. A synthetic partner says nothing about an actual other I's experience, permission or source fidelity | Specify a separately consented, ethically reviewed measurement instrument |

The execution rejects eight mutations covering unpaid access, overspend, readiness, consent, missing channel, mismatched mark, incomplete cells and erased retained calibration. The delayed retry trace also tests that an erasure leaves A without the bit while B's stored calibration remains consequential. Agreement between the implementations helps catch software errors. Shared design assumptions prevent treating this as independent empirical corroboration.
