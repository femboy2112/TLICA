# Reproduction and integration record

[Volume](README.md) · [Claim ledger](LEDGER.md) · [Parent validation](../principia_observatoris/VALIDATION.md)

## State recovered

TLICA main [90d0588](https://github.com/femboy2112/TLICA/commit/90d0588d2f84820b53604bb09db650942dd8732e) incorporated [#32](https://github.com/femboy2112/TLICA/pull/32). Its baseline passed archive validation with 70 tests, 11 canonical observer receipts and two separate fixture replays. The foundation tree is `0765718b8ed2dc5e72ad3b5c662e920a1e92f49f`, including the fallback. Applications are `08991357728657a58150cb0344698c57fe662c96`. No edits to either. [SUCC main](https://github.com/femboy2112/SUCC/blob/4f36fefefd779962d8dd1f76a36e103bd8972408/docs/CUCC.md) supplied the marked-pair and Fellowship contract read-only. A pending branch is not an incorporated result.

The four pre-existing remote heads outside main ancestry at intake were #21's already scoped public port, [#22](https://github.com/femboy2112/TLICA/pull/22) and two deliberately separate branches recorded in [the donor register](../principia_observatoris/DONORS.md). No new content from them is incorporated. The sole open proposal at intake was draft #22 at `3a102cba58e75b5b45f1c122f94ef9e25c9facea`. Its required independent evaluator, fresh cases, matched reference and local behavior, and actual hold and effect receipts remain outstanding. Another run of the disclosed pilot cannot meet this requirement.

## Commands

Run at the repository root with Python 3.12 and its standard library. The replay never refreshes committed results.

```sh
make validate
make check-hemispheres
python3 -IB -m unittest discover -s tests -v
python3 -IB scripts/math_guard.py research/principia_hemisphaeriorum --strict-portable
python3 -IB research/principia_hemisphaeriorum/verify.py --emit bridge
python3 -IB research/principia_hemisphaeriorum/experiments.py --raw --panel branch
python3 -IB scripts/build_wiki.py "$(mktemp -d)"
git diff --exit-code 90d0588 HEAD -- foundation applications
```

The [verifier](verify.py) uses the parent volume's canonical JSON checks, rejects missing or extra receipts and runs each generator in an isolated interpreter. It reopens the complete generated raw export in another pass, checks cell coverage and array sizes and compares the ordered bytes with the stored SHA-256 for each panel. Regenerate raw observations on demand. There is no sampling seed, model call or participant record. Exact arithmetic is used for discrete comparisons. Real-valued dynamics use rounded outputs and explicit tolerances in [the program](dynamics.py). Changes of platform or math library that alter rounded outputs require investigation.

| Program and receipt | What was checked |
| --- | --- |
| [Dynamics](dynamics.py) · [output](receipts/dynamics.json) | Inverse equilibrium, common perturbations of either sign, two first-passage calculations and two lag integration steps. |
| [Imprinting](imprinting.py) · [output](receipts/imprinting.json) | 729 histories, 343 network matrices, 1,525 recruitment cases and 2,744 withdrawal cases. Weak recruitment and strict maintenance mutants disagree on 597 and 1,485 cases respectively. |
| [Societas](societas.py) · [output](receipts/societas.json) | Orthogonal projection against policy tables, binary encoders, crossed service conditions, finite population balance, all 256 one-bit archives for three signs. |
| [Bridge](bridge.py) · [output](receipts/bridge.json) | Direct word enumeration on 150 settings, 450 repetition cases, 539 integer couplings across the bias grid, 144 permutation and gate cases. The minimax proof covers all real couplings. |
| [Reconciliation](reconcile.py) · [output](receipts/reconcile.json) | Binary prescription search on 31 schedules and four contracts, stale version, 65,610 queue deadline checks and three review rates. |
| [Verification](experiments.py) · [output](receipts/experiments.json) | Three networks, each with 64 crossed conditions and 12 policies. All 122,880 individual predictions belong to simulated trajectories. The two withheld network designs are now public regression cases. |

[Seven added controls](../../tests/test_hemisphaeriorum.py) include another nine-person graph, all 16 mask realizations at one role, pay, deadline and task setting, mutation of the scorer's hidden label, and exact checks across the joint stability and performance window. The unaltered paired response under label mutation checks one route for leakage. Neither separate programs nor separate graphs guarantee independent social evidence.

## Presentation and checks

The [archive workflow](../../.github/workflows/validate.yml) runs the complete make target on changes to these notes, code, tests and receipts. The [source guard and compatibility record](../../docs/github-math/MATH_COMPATIBILITY_LEDGER.md) distinguish syntax checks from actual rendered inspection. The [wiki source](../../docs/when-the-checks-meet.md) is mirrored by the standard exporter. No separate publication of the external wiki is required to replay this work.

**Observed on the [review tree](https://github.com/femboy2112/TLICA/commit/26b8f6d0e8dcd43aba2984fd1cef7d56d276e00a).** Local Python 3.12.16 passed 77 tests, 3,216 local links across 551 files, both math gates, both mobile decks, the existing observer replays, all six new receipts and the raw panel comparisons. The source scan of 534 files retained the baseline's 45 warnings and 153 informational messages with zero errors. Direct strict-portable inspection of this dossier found no issues in 12 Markdown files. The dry wiki export produced 56 pages and two navigation files, including the new entry in Home and the sidebar. [Hosted validation passed](https://github.com/femboy2112/TLICA/actions/runs/49336918331). The [render ledger](../../docs/github-math/MATH_COMPATIBILITY_LEDGER.md) records desktop preview checks on all seven mathematical chapters at that commit. For subsequent changes see [PR #33](https://github.com/femboy2112/TLICA/pull/33).
