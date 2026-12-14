# Reproducing the finite results

[Proofs](README.md) · [Verdicts](LEDGER.md) · [Donor heads](DONORS.md) · [GitHub display review](../../docs/github-math/MATH_COMPATIBILITY_LEDGER.md)

## From a clean checkout

Run at repository root. The archive gate uses Python standard library only. The additional JavaScript replay needs Node. Use a new empty output directory for the wiki generator, which replaces Markdown files in its destination.

```sh
make validate
make check-math-portable
make check-github-math-strict
python3 -m unittest discover -s tests -v
make check-observer PYTHON='python3 -O'
node research/principia_observatoris_cucc_2026-12-14/finite_witness.mjs
python3 -I research/principia_observatoris/verify.py --emit replay
python3 scripts/build_wiki.py "$(mktemp -d)"
```

[verify.py](verify.py) runs isolated processes, rejects malformed outputs, compares canonical JSON to the exact [receipt inventory](receipts/) and calls the two self-checking fixtures. Replays never overwrite the committed evidence. The [testbed record](testbed.json) retains cells, clocks, family ablations and rival results. The [pilot](shared_ground/README.md) includes frozen answers, source limitations and regression baselines. A rerun checks the stored answer sheet. It does not obtain another response from a model.

## Execution record · 14 December 2026

- **Baseline main** at `61bcb24ed61765d23dd2595b8df4c8beb4fe0a63` passed validation. The GitHub math guard scanned 472 files with no errors, 45 warnings and 153 informational entries. The portable gate reported zero. Both mobile decks passed. Foundation, fallback and application tree IDs are respectively `0765718b8ed2dc5e72ad3b5c662e920a1e92f49f`, `93431c3caa7707d2640602c0cd6c954fa2c6840b` and `08991357728657a58150cb0344698c57fe662c96`.
- **O-11** on Node 24.24.0 and Python 3.12.16. The [original program](../principia_observatoris_cucc_2026-12-14/finite_witness.mjs), [original receipt](../principia_observatoris_cucc_2026-12-14/receipt.json) and [new audit](receipts/replay.json) agreed by category. [Python](replay.py) enumerates Boolean decoders, checks weighted identities and computes the polynomial derivative from function evaluations. Of 4,096 factorization cases, 1,880 admitted decoders. The frozen-weight mutant failed on 840 of 1,225 derivative cases. The two routes share the mathematical specification. They do not constitute 10,980 different tests.
- **Historical checks** at the tree of [dd51a5f](https://github.com/femboy2112/TLICA/commit/dd51a5f60c2a28d4ce377ee7b1e89004f58b0fc9). All 34 commands in the [execution manifest](legacy_runs.json) returned zero in an exported tree, including ten Semantic Optics demos, both EPIC examples, institutional, salience, geometry and cultural checks, 51 HIGGS tests and ten One Ring tests. The trust witness with `--json` reproduced its [stored results](../trust_kappa_rho_phi_2026-11-12/WITNESS_RESULTS.json) byte for byte. In the manifest, log names identify the run, byte counts combine stdout and stderr and can vary with timing. Each command is relative to its listed directory. A demo exit code is evidence of execution only.
- **Research checkpoint** [f09abf9](https://github.com/femboy2112/TLICA/commit/f09abf9fa90b89eeb2ef3d0a6ba794911f923418) passed [hosted Archive validation](https://github.com/femboy2112/TLICA/actions/runs/49302359267). Local validation covered 2,974 links across 536 files, 519 scanned math files with unchanged warning and information counts, no GitHub errors, no portable findings, 22 calibration and ten TLICA mobile images with no drift, 11 canonical receipts and two separate fixture replays. The wiki export produced 55 pages plus sidebar and footer. The reader example appears in both home and sidebar. The external wiki was not published.
- **Calibration.** The vendored protocol's discovery path initially did not exist. [The discovery entry point](../../tests/test_archive.py) loads the existing scripts' 27 portable, 15 GitHub and 25 repair tests and adds three receipt controls, for 70 passing tests. The archive's documented portable wrapper keeps the intentional fixtures and preserved-file exceptions in force. The live [observer directory](README.md) also passed direct strict-portable inspection. Extra workflow path filters now cover code, receipts and tests. [PR #32](https://github.com/femboy2112/TLICA/pull/32) records the integration checks for subsequent documentation and gate changes.

## What was actually challenged

| Instrument | Observed scope | Negative or simpler rival |
| --- | --- | --- |
| [Carrier](receipts/carrier.json) and [prediction](receipts/veritas.json) | 36,864 suffix comparisons on 4,096 tables, all 4,140 partitions of eight states, orders one through ten, 60 corner deletions | Dropped legality, composed swaps, fresh redraw and marginal-only tests |
| [Integration](receipts/identitas.json) | 2,187 directed graphs, 78,125 forecasts and 256 six-vertex forecasts | A scalar mode average loses a triple contrast. Covariance twins remain possible. |
| [Hidden memory](receipts/caloris.json) | 1,399 checks including deletion, corruption, offset and held-out trajectory controls | Uncalibrated baselines, permanent trace and zero-strength ambiguity |
| [Control](receipts/voluntas.json) and [deadlines](receipts/deadlines.json) | 565 feasible and 587 infeasible packet cases, 4,620 deadline comparisons, 30 replays and nine decoder controls | A clairvoyant schedule may have no adapted realization. Even perfect knowledge fails the initial range test. |
| [Packing](receipts/packing.json) and [coordination](receipts/coordination.json) | 818 encoder comparisons, 98,415 three-by-three partition comparisons, 74 staircase partitions | Rebalanced children at unchanged capacity, absent pairings, conflicting parallel demands and near-threshold failures |
| [Frames](receipts/frames.json) | 65,536 source pairs, with 288 false positives from accepting all individual and pooled tests without one common edit | Pooling destroys source identity |
| [Verification](TESTBED.md) | 760 world-frame rows, 972 deadline comparisons, three complete family designs and eight rejected mutations | The Boolean baseline ties with calibration. A hidden frame convention permits 172 aliases. |
| [Engineering](receipts/minerva.json) and [pilot](shared_ground/README.md) | 37,449 membership traces and 32 answer selections in separate experiments | Duplicate removal can erase prior state. Source-aware retrieval ties on all seven history items. |

The count units differ. These results should never be summed into a single evidence score. None of the runs validates a human mechanism, actual product, clinical outcome, metaphysical position or physical theory.
